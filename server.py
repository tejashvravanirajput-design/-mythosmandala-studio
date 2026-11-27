import os
from typing import Optional
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from openai import OpenAI

app = FastAPI(title="ReelKatha Research API", version="0.1.0")
# For deployment, set FRONTEND_ORIGIN to your GitHub Pages origin (e.g. https://user.github.io).
allowed = os.getenv("FRONTEND_ORIGIN", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed if origin.strip()],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

class ResearchRequest(BaseModel):
    topic: str = Field(min_length=3, max_length=500)
    language: str = "Hindi (Roman / Hinglish)"
    duration: str = "60 seconds"
    watermark: str = "@ReelKatha"

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/research")
def research(req: ResearchRequest):
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY is not configured on the backend.")
    client = OpenAI(api_key=api_key)
    model = os.getenv("OPENAI_MODEL", "gpt-6.2-astra")
    prompt = f"""
You are ReelKatha's research editor and short-form storyteller. Perform live web research before writing.
TOPIC: {req.topic}
LANGUAGE: {req.language}
TARGET LENGTH: {req.duration}
WATERMARK: {req.watermark}

Required work:
1. Search the web. Prefer primary sources: original texts, official archives, scholarly publications, academic institutions, reputable museums, credible journalism for current topics. Do not use social posts or SEO pages as sole evidence.
2. Identify factual claims and evaluate each. Label claims VERIFIED (supported), DISPUTED (sources/traditions differ), TRADITIONAL BELIEF (religious/cultural account), or UNSUPPORTED (no adequate source found). Do not call belief "scientifically proven".
3. For mythology/religion, distinguish textual versions and regional traditions; name the source text/tradition where possible. Never invent verse numbers, quotes, dates, names, or source titles. If source details cannot be verified, say so.
4. Provide a concise RESEARCH & FACT-CHECK REPORT with bullet claims, status, brief reasoning, and sources as clickable URLs. Aim for at least 3 independent/authoritative sources when available. Note uncertainty and what cannot be confirmed.
5. Write a compelling reel script in the requested language and duration, using hook, suspense, reveal and natural ending. Make it accurate; no unsupported claim may be stated as fact. If appropriate, qualify it as "according to [tradition/text]" and include source notes after the script. Do not force sensationalism.
6. Create a separate AI VIDEO PRODUCTION PROMPT with scene-by-scene direction, visual descriptions, character consistency, 9:16, captions, narration timing, emotional voice tags (do not show tags in captions), watermark, and art direction. It must use the researched script and avoid depicting claims as established if they are contested.
7. Include output sections exactly: RESEARCH_REPORT, FACT_CHECK, SCRIPT, SCRIPT_SOURCE_NOTES, VIDEO_PROMPT.
8. Cite URLs inline as markdown links; include sources directly in the report and notes. Keep citations relevant. Do not claim the result is infallible—describe it as a research-assisted fact-check.
"""
    try:
        response = client.responses.create(
            model=model,
            tools=[{"type": "web_search", "search_context_size": "high"}],
            tool_choice="required",
            input=prompt,
        )
        text_out = response.output_text or ""
        if not text_out.strip():
            raise RuntimeError("Model returned an empty response.")
        # Return combined sourced text; frontend places it into separate fields for practical copy.
        # Parsing section headings is intentionally conservative to avoid losing citation text.
        sections = {}
        current = None
        for line in text_out.splitlines():
            heading = line.strip().replace("**", "").replace("#", "").strip().upper()
            known = ["RESEARCH_REPORT", "FACT_CHECK", "SCRIPT", "SCRIPT_SOURCE_NOTES", "VIDEO_PROMPT"]
            if heading in known:
                current = heading
                sections.setdefault(current, [])
            elif current:
                sections[current].append(line)
        report = "\\n".join(sections.get("RESEARCH_REPORT", []) + ["\\nFACT CHECK\\n"] + sections.get("FACT_CHECK", []) + ["\\nSOURCE NOTES\\n"] + sections.get("SCRIPT_SOURCE_NOTES", []))
        script = "\\n".join(sections.get("SCRIPT", []))
        video_prompt = "\\n".join(sections.get("VIDEO_PROMPT", []))
        # If headings were not recognized, keep all response text in report and offer script prompt fallback.
        if not any(sections.values()):
            report = text_out
            script = "Section parsing was not recognized. See the full research report above and retry if needed."
            video_prompt = "Use the fact-checked script above to create a vertical 9:16 reel. Maintain factual nuance, cite source notes, and do not invent visual facts."
        return {"research_report": report.strip(), "script": script.strip(), "video_prompt": video_prompt.strip(), "full_response": text_out}
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Research generation failed: {str(exc)[:300]}")
