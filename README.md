# ReelKatha Studio — Research-backed upgrade

This version adds a research-first web fact-check workflow, script generation, and video prompt generation.

## Safety and accuracy notes
- Research is AI-assisted, not a guarantee of truth. Review sources and contested claims yourself before publishing.
- The API key is stored only on the backend in environment variables. Never put keys in frontend JavaScript or commit `.env`.
- This uses OpenAI Responses API web search. Web search citations are included in the model output where available.

## Run locally
1. Python 3.10+ recommended.
2. Copy `.env.example` to `.env` and add your API key. (Do not commit `.env`.)
3. Install dependencies:
   `pip install -r requirements.txt`
4. Load environment variables (e.g. with `python -m pip install python-dotenv` and add `from dotenv import load_dotenv; load_dotenv()` at the top of `server.py`, or set environment variables in your shell/terminal).
5. Run backend:
   `uvicorn server:app --reload --port 8000`
6. Open `index.html` in browser. Research section backend URL defaults to `http://localhost:8000`.

## Deploy
The static front-end can be hosted on GitHub Pages. The API backend must be deployed separately to a Python host (e.g. Render, Railway, Fly.io, or another provider), with `OPENAI_API_KEY` configured as a secret environment variable and `FRONTEND_ORIGIN` set to your GitHub Pages origin. Then replace the backend URL in the front-end field with your deployed API URL.

## Endpoints
- `GET /health` — backend status
- `POST /research` — web research, fact-check report, script and video prompt

## Important
Do not use API keys in browser-side code. If using GitHub Pages, remember it only hosts the static website; it cannot run this Python backend.
