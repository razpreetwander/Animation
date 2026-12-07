# X SUPREME Animation Studio

**Code-First 9:16 Reels, Motion Graphics & Explainer Video Engine — Built by [razpreetwander](https://github.com/razpreetwander) (X SUPREME)**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Cloud Render](https://img.shields.io/badge/Render-GitHub%20Actions-2088FF.svg)](.github/workflows/render.yml)
[![Format](https://img.shields.io/badge/Output-1080x1920%2030fps%20MP4-brightgreen.svg)](#)

> An open-source, extensible code-to-video animation framework built to create studio-grade vertical **Instagram Reels / YouTube Shorts (1080×1920, 30 fps)** without stock footage, manual timeline editing, or paid video-generation APIs.  
> Author specs and scenes anywhere (including **Termux on Android** or AI coding agents like **Antigravity / Claude Code**) and render cleanly on **GitHub Actions Cloud Runners**.

---

## What Types of Videos Can This Make?

**X SUPREME Animation Studio** ships with **11 built-in skills** across two tiers — **8 Quick JSON-Spec Styles** and **2 Full Voiceover Explainer Engines (+1 alias)** — plus a modular base designed so you can keep adding new custom styles.

### A. Quick Spec-Driven Videos (JSON Spec → MP4 + Instagram Safe-Area Sheet)

| Skill | Visual Style | Best For | Output |
|---|---|---|---|
| `/graph` | Minimal animated line graph + live number counter (dark or light) | Follower growth, revenue stats, KPI milestones (`0 → 100K`) | `1080×1920`, ~4s |
| `/minimalistic-graphics` | Pure B&W hairline rising steps, hopping dot, top orbit & swap text | Discipline, habits, self-improvement hooks | `1080×1920`, ~3.8s |
| `/dan-koe` | B&W hairline branching tree splitting at every level with glowing tips | Compounding choices, philosophy, mental models | `1080×1920`, ~4s |
| `/kurzgesagt` | Deep space gradient, twinkling stars, glowing shaded planets & pill tags | Science facts, scale comparisons, space explainers | `1080×1920`, ~4s |
| `/map-route` | Clean 3D white city blocks, river, parks, animated route, pin drop & ETA | Commutes, travel stories, "From A to B" journeys | `1080×1920`, ~4s |
| `/breakdown` | Floating 3D phone exploding layer-by-layer with leader lines & labels | Product teardowns, hardware specs, humorous "what's inside" | `1080×1920`, ~4.2s |
| `/low-poly` | PS1/N64 chunky pixels, vertex wobble, dithering, snow & yellow captions | Emotional true stories, history snippets, retro gaming vibe | `1080×1920`, ~4.8s |
| `/minecraft` | Block-by-block voxel cottage on a terraced grassy hill, procedural 16×16 textures | Building montages, cozy storytelling, voxel visuals | `1080×1920`, ~4s |

> **Customize Any Quick Skill:** Copy a skill's `template.html` into your reel folder (`reels/<name>/my-template.html`) and set `"template": "my-template.html"` in your spec JSON to build brand-new 2D or 3D scenes using the exact same rendering pipeline.

---

### B. Full Multi-Shot Explainer Engines (Script + Voiceover + Word-Synced Captions + SFX)

| Skill | Visual & Audio Engine | Best For | Output |
|---|---|---|---|
| `/stick-figure` | Bright 2D HTML5 Canvas cartoons, thick ink outlines, expressive stick rigs with IK, whip-blur cuts, word-timed Poppins captions, **plus procedural music & SFX synthesized in Python** | Curiosity hooks, history mysteries, psychology explainers (30–45s) | `1080×1920`, 30–45s |
| `/zach-d-films` & `/zach-3d-films` | 3D Three.js cartoon humans & props (`makeHuman`, armor, weapons, sparks), slow-motion impacts, red force-ripple overlay, ACES lighting, DoF, UnrealBloom, grain & bold captions | "Could X stop Y?", physics/anatomy "what if" shorts (10–40s) | `1080×1920`, ~30s |

**Built-in Voice & Caption Sync (100% Free & Offline-Capable):**
- **Free Local TTS:** Kokoro (`kokoro-onnx`) with voices like `am_michael`, `af_heart`, `am_adam`, `bm_george`.
- **Optional Pro Voice:** ElevenLabs (`tts_elevenlabs.py`) via `ELEVENLABS_API_KEY`.
- **Custom Recording:** Drop your own `.wav` / `.mp3` / `.m4a`.
- **Automatic Word Alignment:** NVIDIA Parakeet ASR (`sherpa-onnx`) timestamps every single word so captions and audio cues lock accurately to any voiceover take.

---

## Repository Architecture (Extensible Base)

```text
Animation/
├── .agents/skills/              # Auto-discovered Antigravity skill symlinks -> ../../skills/*
├── .github/workflows/
│   └── render.yml               # Cloud Render Pipeline (push & manual workflow_dispatch)
├── .claude-plugin/              # Plugin manifest metadata (X SUPREME)
├── AGENTS.md                    # Workspace AI rules enforcing skill-driven animation workflow
├── LICENSE                      # MIT License (razpreetwander / X SUPREME + upstream credit)
├── README.md                    # Main documentation
├── install.sh                   # Links skills into .agents/skills/ & ~/.claude/skills/ + setup
├── scripts/
│   └── render_reel.py           # Universal CLI & CI render dispatcher for all 11 skills
├── kit/
│   ├── anim.py                  # Shared HyperFrames builder, snapshotter, safe-area sheet generator
│   ├── words.py                 # Parakeet word-level timestamp extractor
│   ├── setup.sh / setup.ps1     # Dependency + browser + optional --voice installer
│   ├── package.json             # three (0.169.0), playwright (1.49.1), @fontsource/montserrat
│   └── fonts/                   # SIL OFL bundled typography (Inter, Inter Tight, Poppins, etc.)
├── skills/                      # Core skill templates & engines (do not overwrite templates directly)
│   ├── graph/
│   ├── minimalistic-graphics/
│   ├── dan-koe/
│   ├── kurzgesagt/
│   ├── map-route/
│   ├── breakdown/
│   ├── low-poly/
│   ├── minecraft/
│   ├── stick-figure/
│   ├── zach-d-films/
│   └── zach-3d-films/
├── reels/                       # Your video projects live here (specs, custom scenes, outputs)
│   └── README.md
└── docs/
    ├── SKILLS_REFERENCE.md      # Full JSON spec & engine API reference
    ├── GITHUB_ACTIONS_GUIDE.md  # Cloud rendering, caching, secrets & triggers guide
    ├── five-styles.jpg          # Preview of the 5 animation styles
    └── skills.jpg               # Preview of core skills
```

---

## Cloud Rendering with GitHub Actions (Recommended for Termux / Mobile)

Because Android/Termux uses bionic libc (where `hyperframes` native addons `sharp`/`onnxruntime-node`, desktop `playwright` Chromium, and `kokoro-onnx` Python 3.10–3.13 wheels do not run natively), this repository is pre-configured to **author locally and render in the cloud on GitHub Actions** (`ubuntu-latest`):

1. **Create your project inside `reels/<name>/`** (e.g., `reels/growth/followers.graph.json` or a `stick-figure` / `zach-d-films` folder).
2. **Push to `main`** (any push touching `reels/**` triggers `.github/workflows/render.yml` automatically) **or trigger manually** via GitHub Actions `workflow_dispatch`.
3. **Smart Setup & Caching:**
   - Quick skills automatically skip the ~1 GB voice model download.
   - Explainer engines (`stick-figure`, `zach-d-films`) automatically install & cache Kokoro + Parakeet voice models.
   - Software WebGL (`GL=swiftshader`), Chromium OS dependencies, and Ubuntu 24.04 sandbox flags are handled automatically.
4. **Download your rendered `1080×1920` `.mp4` + `.sheet.jpg`** from Workflow Artifacts (or set `commit_outputs: true` in `workflow_dispatch` to commit outputs back to `main`).

See full details in [`docs/GITHUB_ACTIONS_GUIDE.md`](docs/GITHUB_ACTIONS_GUIDE.md).

---

## Local Setup (macOS / Linux / Ubuntu)

If you are running directly on macOS or Linux (`ffmpeg`, `Node.js 22.12+`, `Python 3.9+`):

```bash
git clone https://github.com/razpreetwander/Animation.git
cd Animation
./install.sh            # Quick skills + Playwright Chromium + HyperFrames
./install.sh --voice    # Also installs Python 3.10-3.13 venv + ~1 GB Kokoro/Parakeet voice models
```

Then render any spec or reel via the universal dispatcher:
```bash
python3 scripts/render_reel.py render reels/my-reel/growth.graph.json
python3 scripts/render_reel.py render reels/pirate --voice keep
```

---

## Extending This Base (Built for Future Growth)

This repository is engineered as the **X SUPREME base** so you can continuously add new skills, templates, characters, and workflows:

1. Add a new skill directory: `skills/<my-new-skill>/` containing `SKILL.md`, `build.py`, and `template.html` (importing `kit/anim.py`).
2. Refresh AI agent discovery links: `./install.sh --links-only` (updates `.agents/skills/` and `~/.claude/skills/`).
3. Register the new skill suffix in `scripts/render_reel.py` and `.github/workflows/render.yml`.

Read [`docs/SKILLS_REFERENCE.md`](docs/SKILLS_REFERENCE.md) for exact spec schemas and engine internals.

---

## Credits & License

- **X SUPREME Edition, Architecture, Cloud Render Pipeline & Documentation:** **razpreetwander (X SUPREME)** — [`razpreetwander/Animation`](https://github.com/razpreetwander/Animation)
- **Upstream Animation Skills Base:** [Artem Novitckii](https://novitckii.com) — [`artemnovitckii/claude-animation-skills`](https://github.com/artemnovitckii/claude-animation-skills) (MIT License)
- **Rendering & Media Stack:** [HyperFrames](https://github.com/heygen-com/hyperframes), [Three.js](https://threejs.org), [GSAP](https://gsap.com), [Playwright](https://playwright.dev), [FFmpeg](https://ffmpeg.org), [Kokoro ONNX](https://github.com/thewh1teagle/kokoro-onnx), NVIDIA Parakeet via [sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx), and SIL OFL 1.1 fonts (Inter, Inter Tight, Poppins, JetBrains Mono, Montserrat, Lora).

Released under the [MIT License](LICENSE).
