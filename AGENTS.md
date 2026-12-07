# X SUPREME Animation Studio — Workspace Rules

Maintained by **razpreetwander (X SUPREME)** (`https://github.com/razpreetwander/Animation`).

1. **Always use the workspace animation skills**: Whenever creating any animation video, reel, short, or motion graphic in this repository, ALWAYS read and follow the matching skill under `skills/<name>/SKILL.md` (auto-discovered via `.agents/skills/<name>/SKILL.md`):
   - **Quick Spec-Driven 2D/3D Reels** (JSON spec → `build.py` → HyperFrames → `1080×1920` MP4 + `.sheet.jpg`):
     `graph`, `minimalistic-graphics`, `dan-koe`, `kurzgesagt`, `map-route`, `breakdown`, `low-poly`, `minecraft`.
   - **Full Voiceover + Multi-Shot Explainer Engines** (Playwright + Three.js/Canvas + Kokoro/ElevenLabs/custom VO + Parakeet alignment):
     `stick-figure`, `zach-d-films` (and alias `zach-3d-films`).
2. **Project output location (`reels/`)**: Save every new spec, reel project folder, and rendered `.mp4` / `.sheet.jpg` inside `reels/<project-name>/` — never overwrite the starter templates inside `skills/` directly.
3. **Cloud Rendering via GitHub Actions**:
   - This repository uses `.github/workflows/render.yml` + `scripts/render_reel.py` to render animations on Ubuntu cloud runners (`ubuntu-latest` with headless Chromium, SwiftShader WebGL, ffmpeg, Python 3.12, and optional Kokoro/Parakeet voice models).
   - Use standard filename conventions (`*.graph.json`, `*.minimal.json`, `*.dankoe.json`, `*.kurzgesagt.json`, `*.map-route.json`, `*.breakdown.json`, `*.lowpoly.json`, `*.minecraft.json`) or a `reel.json` manifest inside `reels/<project-name>/` so CI auto-detects the right skill.
   - Pushing changes under `reels/**` to `main` automatically triggers rendering; manual runs (`workflow_dispatch`) also support `mode=stills` / `snap_times`, `voice`, and `commit_outputs=true`.
4. **Extending this Base**:
   - New skills added under `skills/<new-skill>/` should include `SKILL.md` + builder/template, then run `./install.sh --links-only` to refresh `.agents/skills/` links and register the skill in `scripts/render_reel.py` and `.github/workflows/render.yml`.
5. **Security & Secrets**:
   - Never hardcode or commit API keys (`ELEVENLABS_API_KEY`), GitHub tokens (`ghp_...`), or `.env` files into tracked files. Use GitHub Repository Secrets for CI keys.
