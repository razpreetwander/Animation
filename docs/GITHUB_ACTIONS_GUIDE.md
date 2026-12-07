# GitHub Actions Cloud Render Guide — X SUPREME

Maintained by **razpreetwander (X SUPREME)**.

This repository includes a dedicated cloud rendering workflow ([`.github/workflows/render.yml`](../.github/workflows/render.yml)) powered by [`scripts/render_reel.py`](../scripts/render_reel.py). It lets you author specs, scripts, and scenes cleanly from **Termux (Android)** or any lightweight editor, while **Ubuntu x64 GitHub Actions runners** handle Chromium, WebGL (`GL=swiftshader`), HyperFrames, Playwright, Kokoro TTS, Parakeet word alignment, and `ffmpeg` encoding.

---

## 1. Two Ways to Trigger Renders

### A. Automatic Render on Push (`reels/**`)
Whenever you push changes inside `reels/` to `main`:
1. The workflow finds changed files under `reels/` (ignoring `.mp4`, `.sheet.jpg`, `.png`, `.jpg`, `.md`, `.wav`, `.m4a`).
2. `scripts/render_reel.py check-voice` checks whether any target uses `stick-figure` or `zach-d-films` / `zach-3d-films`.
   - **Quick skills** skip the ~1 GB voice download and run `bash kit/setup.sh` (cached after first run).
   - **Full explainer engines** automatically run `bash kit/setup.sh --voice` and cache `kit/.venv` + `kit/models`.
3. Rendered `.mp4`, `.sheet.jpg`, and stills are uploaded as a downloadable **Workflow Artifact** (`x-supreme-renders-<run_number>`, retained 14 days).

### B. Manual Trigger (`workflow_dispatch`)
Trigger from GitHub Actions UI or GitHub REST API / CLI with custom inputs:

| Input | Default | Description |
|---|---|---|
| `target` | `__smoke_test__` | Path to spec JSON or reel folder (e.g. `reels/my-graph/growth.graph.json` or `reels/pirate`), or `__smoke_test__` |
| `skill` | `auto` | Override skill detection (`auto`, `graph`, `minimalistic-graphics`, `dan-koe`, `kurzgesagt`, `map-route`, `breakdown`, `low-poly`, `minecraft`, `stick-figure`, `zach-d-films`, `zach-3d-films`) |
| `mode` | `video` | `video` (full `1080×1920` MP4 + `.sheet.jpg`) or `stills` (fast PNG frame preview) |
| `snap_times` | `""` | Comma-separated timestamps in seconds for `stills` / `--snap` (e.g. `1.5,3.2`) |
| `voice` | `keep` | Voice source for explainer engines (`keep`, `kokoro`, `elevenlabs`) |
| `voice_setup` | `auto` | `auto` detects engine needs; force `'true'` or `'false'` if desired |
| `include_3d_smoke` | `true` | When `target=__smoke_test__`, test both 2D (`graph`) and 3D WebGL (`breakdown`) |
| `commit_outputs` | `false` | If `true`, commits rendered `.mp4` and `.sheet.jpg` back to `main` with `[skip ci]` so `git pull` brings videos to your device |

---

## 2. Optional Secrets (ElevenLabs Voice)
Local Kokoro TTS + Parakeet word alignment are **100% free and need no API keys**.
If you want to use ElevenLabs TTS inside `stick-figure` or `zach-d-films`:
1. Open your GitHub repository **Settings → Secrets and variables → Actions**.
2. Add a repository secret named `ELEVENLABS_API_KEY`.
3. Trigger the workflow with `voice: elevenlabs` (or set `"voice": "elevenlabs"` in `reel.json`).

---

## 3. Caching & Ubuntu 24.04 Reliability Notes
- **Dependencies Cache:** `kit/node_modules`, `kit/vendor`, and `~/.cache/ms-playwright` are cached automatically via `actions/cache@v4`.
- **Voice Models Cache:** `kit/.venv` and `kit/models` (~1 GB Kokoro + Parakeet models) are cached separately and only restored when needed.
- **Headless WebGL & Sandbox:** The runner sets `GL=swiftshader` for software WebGL, installs Playwright Chromium OS shared libraries (`npx playwright install-deps chromium`), and handles Ubuntu 24.04 AppArmor unprivileged userns checks cleanly.

---

## 4. Universal CLI Usage (`scripts/render_reel.py`)
You can also invoke the dispatcher locally on macOS/Linux/Ubuntu:
```bash
# Quick skill full render
python3 scripts/render_reel.py render reels/my-graph/growth.graph.json

# Quick skill PNG snapshot check
python3 scripts/render_reel.py render reels/my-graph/growth.graph.json --mode stills --snap 2.5

# Stick-figure explainer end-to-end
python3 scripts/render_reel.py render reels/pirate --voice kokoro

# Zach-D-Films 3D explainer stills
python3 scripts/render_reel.py render reels/armour --mode stills --snap 1.5,6.8,14.0

# CI smoke test (2D + 3D WebGL)
python3 scripts/render_reel.py smoke --out-dir build-artifacts/smoke --include-3d
```
