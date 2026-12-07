# Skills & Engines Technical Reference — X SUPREME

Complete specification for every skill in **X SUPREME Animation Studio** (`razpreetwander/Animation`).

Every video targets **9:16 vertical format (`1080×1920`, `30 fps`, H.264 `yuv420p`)**.
All quick skills also generate a 6-panel `.sheet.jpg` contact sheet with the **Instagram safe zone** (`x: 100..980`, `y: 220..1500`) outlined in red via [`kit/anim.py`](../kit/anim.py).

---

## Part 1 — Quick Spec-Driven Skills (HyperFrames + GSAP / Three.js)

Every quick skill supports optional `"hold"` (extra seconds at the end), `"out"` (custom `.mp4` path), and `"template"` (relative path to a customized `template.html` placed next to the spec).

### 1. `/graph` — Minimal Animated Line Graph (`4.0s` + `hold`)
- **Renderer:** 2D HTML/GSAP (`three=False`)
- **Filename:** `*.graph.json`
- **Defaults & Fields:**
  ```json
  {
    "label": "Followers",
    "values": [1.2, 2.1, 3.4, 5, 9, 24, 51, 78, 100],
    "labels": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep"],
    "final": 100000,
    "prefix": "",
    "suffix": "",
    "decimals": 0,
    "dark": false
  }
  ```
- **Notes:** `values` needs `>= 2` non-negative numbers with `max > 0`. `final` scales the live counter smoothly to match the final value.

### 2. `/minimalistic-graphics` — Climbing Steps & Orbit (`~3.8s` + `hold`)
- **Renderer:** 2D SVG/Canvas + GSAP (`three=False`)
- **Filename:** `*.minimal.json` / `*.minimalistic-graphics.json`
- **Defaults & Fields:**
  ```json
  {
    "lines": ["every step feels small.", "until you look back."],
    "steps": 5,
    "light": false
  }
  ```
- **Notes:** `steps` must be `3..7`. `lines` takes 1 or 2 short lowercase lines (kept under ~30 characters). `light: true` flips to black lines on white.

### 3. `/dan-koe` — Branching Hairline Tree (`~4.0s` + `hold`)
- **Renderer:** 2D Canvas + GSAP (`three=False`)
- **Filename:** `*.dankoe.json` / `*.dan-koe.json`
- **Defaults & Fields:**
  ```json
  {
    "lines": ["one choice.", "then the next."],
    "depth": 9,
    "seed": 5,
    "light": false
  }
  ```
- **Notes:** `depth` (`6..10`) controls branching levels (`2^(depth-1)` tips). `seed` alters tree geometry deterministically.

### 4. `/kurzgesagt` — Flat-Vector Space & Scale (`4.0s` + `hold`)
- **Renderer:** 2D Flat-Vector + GSAP (`three=False`)
- **Filename:** `*.kurzgesagt.json`
- **Defaults & Fields:**
  ```json
  {
    "lines": [
      "Could every planet fit",
      "between Earth and the Moon?",
      "At its farthest, yes."
    ],
    "tag": "They all fit"
  }
  ```
- **Notes:** Built-in template stacks all seven planets to scale between Earth and the Moon (`406,700 km`). Copy `skills/kurzgesagt/template.html` and set `"template": "my-scene.html"` for custom space/science scale comparisons.

### 5. `/map-route` — 3D City Route & Pin Drop (`4.0s` + `hold`)
- **Renderer:** 3D Three.js WebGL (`three=True`)
- **Filename:** `*.map-route.json` / `*.map.json`
- **Defaults & Fields:**
  ```json
  {
    "destination": "Iron Yard Gym",
    "minutes": 9,
    "distance": 2.8,
    "unit": "km",
    "places": ["North Quay", "Botanic Gardens", "Market Hall", "Elm Park", "The Canal"],
    "accent": "#2f7cf6",
    "seed": 7
  }
  ```
- **Notes:** `destination`, `minutes`, and `distance` are required. `accent` must be 6-digit hex (`#RRGGBB`). Copy `template.html` to customize `WP` waypoints.

### 6. `/breakdown` — 3D Exploded Device Teardown (`4.2s` + `hold`)
- **Renderer:** 3D Three.js WebGL (`three=True`)
- **Filename:** `*.breakdown.json`
- **Defaults & Fields:**
  ```json
  {
    "title": "Phone",
    "subtitle": "Exploded view",
    "labels": [
      ["Cover glass", "toughened · 0.6 mm"],
      ["OLED display", "6.3 in · 120 Hz"],
      ["Titanium frame", "grade 5 · 7.8 mm"],
      ["Logic board", "3 nm chip · 8 GB"],
      ["Battery", "3,582 mAh"],
      ["Back glass", "matte · magnet ring"]
    ],
    "time": "9:41",
    "date": "Saturday 1 November",
    "accent": "#F08A5D"
  }
  ```
- **Notes:** `labels` takes exactly 6 `[name, note]` pairs top-to-bottom (`["", ""]` hides a row). Copy `template.html` to modify `PW`/`PL`/`PR`/`slab`/`ORDER`/`ANCHORS` for tablets, laptops, or custom hardware.

### 7. `/low-poly` — PS1 / N64 Retro 3D Story (`4.8s` + `hold`)
- **Renderer:** 3D Three.js WebGL (`three=True`, rendered `360×640` and scaled `3×` nearest-neighbour)
- **Filename:** `*.lowpoly.json` / `*.low-poly.json`
- **Defaults & Fields:**
  ```json
  {
    "lines": ["he waited every day", "for almost 10 years"],
    "sign": "SHIBUYA",
    "prev": "EBISU",
    "next": "HARAJUKU",
    "snow": true
  }
  ```
- **Notes:** `sign` (`<=20` chars), `prev`/`next` (`<=9` chars) support `[A-Za-z0-9 .-]` for the pixel station sign. Copy `template.html` for new low-poly scenes.

### 8. `/minecraft` — Block-by-Block Voxel Build (`4.0s` + `hold`)
- **Renderer:** 3D Three.js WebGL (`three=True`, procedural `16×16` canvas textures)
- **Filename:** `*.minecraft.json`
- **Defaults & Fields:**
  ```json
  {
    "lines": ["block by block", "home."]
  }
  ```
- **Notes:** Keep line 1 under ~17 characters and line 2 under ~9 characters. Copy `template.html` to replace the block drop list for towers, portals, castles, or boats.

---

## Part 2 — Full Voiceover + Multi-Shot Explainer Engines

### 9. `/stick-figure` — 2D Cartoon Stick-Figure Explainer (`30–45s`)
- **Engine Folder:** `skills/stick-figure/engine/` (starter template: `engine/template/` — 37s pirate eye-patch reel)
- **Key Files in a Project (`reels/<name>/`):**
  - `script.json` — List of voiceover sentences.
  - `captions.json` — Optional text replacements for on-screen captions (e.g., `{"twenty five": "25"}`).
  - `web/shots.js` — `SHOTS.push({start, end, tr, draw(ctx, lt, t)})` shot list (`tr`: `'whip'` or `'cut'`).
  - `web/chars.js`, `web/env.js`, `web/lib.js`, `web/main.js` — Stick rig (`drawStick`), faces, arm IK, environments, whip blur, grain, captions.
  - `audio.py` — Synthesized SFX (`whoosh`, `thud`, `clang`, `pluck`, `chime`, `sparkle_sfx`, `pop`, `boing`, `riser`, `waves`, `heartbeat`) + background underscore synced via `audio/warp.json`.
- **Voice & Alignment:**
  - Free local voice: Kokoro (`tts_kokoro.py`, e.g. `am_michael`, `af_heart`, `am_adam`, `bm_george`)
  - Optional API voice: ElevenLabs (`tts_elevenlabs.py`, requires `ELEVENLABS_API_KEY`)
  - Custom voiceover: Drop any `.wav`/`.mp3`/`.m4a` and pass it to `make.sh`
  - Word timings: NVIDIA Parakeet via `sherpa-onnx` (`align.py` / `kit/words.py`)

### 10. `/zach-d-films` & 11. `/zach-3d-films` — 3D Cartoon "What If" Explainer (`~30s`)
- **Engine Folder:** `skills/zach-d-films/engine/` (worked example: 29.5s ancient armour vs bullet/arrow short)
- **Key Files in a Project (`reels/<name>/`):**
  - `script.json` — Voiceover sentences (`~70–90` words for `30s`).
  - `src/shots.js` — `CAPTIONS`, `FADES`, `DURATION`, and `SHOTS` (`{start, end, build({makeStage}) -> {scene, camera, update(t)}}`).
  - `src/human.js` — `makeHuman(outfit)` (`'vest'`, `'chainmail'`, `'plate'`, `'knight'`, `'archer'`), `setPose`, `setMouth`, `lerpPose`, `standArmor`.
  - `src/props.js` — `pistol`, `gunArm`, `bullet`, `sword`, `shield`, `mace`, `arrow`, `bow`, `stand`, `glowSprite`, `sparks`, `streak`, `rippleOverlay`.
  - `src/anim.js` — Keyframes `kf`, easings, `cam(fov)`, `place`, `shake`, `ikArm`.
  - `src/main.js` — ACES Filmic lighting, sky dome, PMREM reflections, Bokeh DoF, UnrealBloom, vignette + grain, `window.renderAt(t)`.
  - `captions.py` — Generates `CAPTIONS` and `DURATION` from `audio/vo.words.json`.

---

## Part 3 — Adding Your Own Custom Skills to X SUPREME

To add a brand-new style (e.g., `cyberpunk-hud`, `whiteboard`, `neon-stats`):
1. Create `skills/<new-skill>/SKILL.md`, `build.py`, and `template.html` (reading `const SPEC = __SPEC__` and using `kit/anim.py`).
2. Run `./install.sh --links-only` so `.agents/skills/<new-skill>` is auto-discovered.
3. Add the suffix mapping in [`scripts/render_reel.py`](../scripts/render_reel.py) and choice in [`.github/workflows/render.yml`](../.github/workflows/render.yml).
