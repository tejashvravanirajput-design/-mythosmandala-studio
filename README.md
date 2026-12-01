# MythosMandala — Spatial Story Studio + Claude Song Visualizer

This package updates the existing MythosMandala GitHub Pages website. It preserves the Dashboard, Script Studio, Voice Tag Lab, Master Reel, 24 Indian Art Styles, 3 Story Modes, Cartoon Reel, Parallel Universe, Progress checklist and Instagram profile link. It adds/refines the separate Song Visualizer to generate a Claude-ready Song Visualizer Master Prompt.

## GitHub upload
1. Extract this ZIP.
2. Upload `index.html`, `styles.css`, `app.js`, and `README.md` to the root of your existing GitHub Pages repository.
3. Replace the matching files when GitHub asks. Keep unrelated repository files/folders.
4. Commit changes.

## Using Song Visualizer with Claude
1. Open Song Visualizer on the website.
2. Choose Lyrics Mode or Audio Mode. For Audio Mode, select the MP3 for local preview and optionally add lyrics/description.
3. Choose one of the 16 animation styles and optionally keep/edit the visual reference reel link.
4. Generate and copy the Claude Master Prompt.
5. In the same Claude chat, attach the original MP3 and paste the copied prompt.

The GitHub Pages website is static: it can preview the selected audio locally but does not itself transcribe or analyze the audio. The generated prompt tells Claude to analyze the audio attached in that Claude chat, if accessible. No reference-image assets or separate image-generation section are included.
