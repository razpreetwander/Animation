# X SUPREME Animation Studio — Workspace Rules

Maintained by **razpreetwander (X SUPREME)** (`https://github.com/razpreetwander/Animation`).

1. **Always use the workspace animation skills**: Whenever creating any animation video, reel, short, or motion graphic in this repository, ALWAYS read and follow the matching skill under `skills/<name>/SKILL.md` (auto-discovered via `.agents/skills/<name>/SKILL.md`):
   - **Quick Spec-Driven 2D/3D Animations** (JSON spec → `build.py` → HyperFrames → `9:16` `1080×1920` or `16:9` `1920×1080` MP4 + `.sheet.jpg`):
     `graph`, `minimalistic-graphics`, `dan-koe`, `kurzgesagt`, `map-route`, `breakdown`, `low-poly`, `minecraft`, `2d-exotic`.
   - **Full Voiceover + Multi-Shot Explainer Engines** (Playwright/Remotion + Three.js/Canvas + Edge/Fish/Kokoro/ElevenLabs/custom VO + alignment):
     `stick-figure`, `zach-d-films` (and alias `zach-3d-films`), `animated-shorts-kit`.
2. **Scene-by-Scene Visual Direction & Output Aspect (`9:16` & `16:9`)**:
   - Design custom **scene-by-scene color palettes, lighting, props, and character acting** matching every beat of the script's mood and story progression — never use generic uniform colors across scenes.
   - Support both **`9:16` (`1080×1920`)** vertical Reels/Shorts and **`16:9` (`1920×1080`)** landscape videos via `"aspect": "9:16"` or `"aspect": "16:9"` in spec JSON / `reel.json` (or `--aspect` / `workflow_dispatch` `aspect` input).
3. **Project output location (`reels/`)**: Save every new spec, reel project folder, and rendered `.mp4` / `.sheet.jpg` inside `reels/<project-name>/` — never overwrite the starter templates inside `skills/` directly.
4. **Cloud Rendering via GitHub Actions & Direct Download Delivery**:
   - Always run heavy rendering on GitHub Actions (`ubuntu-latest` with headless Chromium, SwiftShader WebGL, ffmpeg, Python 3.12, and optional voice models) via `.github/workflows/render.yml` + `scripts/render_reel.py` — never render heavy jobs or install `pkg` builds in Termux.
   - Use standard filename conventions (`*.graph.json`, `*.minimal.json`, `*.dankoe.json`, `*.kurzgesagt.json`, `*.map-route.json`, `*.breakdown.json`, `*.lowpoly.json`, `*.minecraft.json`, `*.2d-exotic.json`, `*.exotic.json`) or a `reel.json` manifest inside `reels/<project-name>/` so CI auto-detects the right skill and `aspect`.
   - Pushing changes under `reels/**` to `main` automatically triggers rendering; manual runs (`workflow_dispatch`) also support `aspect` (`auto`/`9:16`/`16:9`), `mode=stills` / `snap_times`, `voice`, and `commit_outputs=true`.
   - Once CI finishes, inspect the lightweight contact sheet / status if needed and share **direct GitHub Actions artifact download links + Run URL** with the user instead of slowly downloading large `.mp4` files inside Termux unless explicitly requested.
5. **Extending this Base**:
   - New skills added under `skills/<new-skill>/` should include `SKILL.md` + builder/template, then run `./install.sh --links-only` to refresh `.agents/skills/` links and register the skill in `scripts/render_reel.py` and `.github/workflows/render.yml`.
6. **Security & Secrets**:
   - Never hardcode or commit API keys (`ELEVENLABS_API_KEY`), GitHub tokens (`ghp_...`), or `.env` files into tracked files. Use GitHub Repository Secrets for CI keys.
