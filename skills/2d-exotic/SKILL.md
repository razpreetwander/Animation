---
name: 2d-exotic
description: Makes 2D Exotic hand-drawn illustrated lyric/storytelling reels & widescreen edits in both 9:16 (1080x1920) and 16:9 (1920x1080). Features flat ink-wobble 2D illustrations, pastel/twilight sky gradients, Ken Burns camera zoom & impact shake, 7 animated expressive font styles (chalk, poster, dreamy, marker, sketch, retro, tiles) for Hindi + English, corner-hopping handle watermark, and dim end card. Use when the user asks for 2D Exotic visuals, hand-drawn doodle lyric reels, aesthetic Hindi/Hinglish edits, or /2d-exotic.
---

# 2D Exotic (`2d-exotic`)

Hand-drawn illustrated 2D motion skill for **both vertical `9:16` (`1080×1920`) Shorts/Reels and landscape `16:9` (`1920×1080`) videos** (works seamlessly with either `HyperFrames` Cloud Render + Fish Audio narration OR `.lrc`/`.srt` song lyric clips).

## Core Visual Signature
- **Flat Hand-Drawn 2D Art**: Warm textured gradients, soft dusk glows, organic hand-drawn jitter/wobble ink outlines (`scripts/doodle.py` or procedural multi-layer doodle canvas), film grain, and clean calm upper-middle breathing space (`y 250–650` in 9:16; responsive safe zone in 16:9).
- **Camera Motion & Transitions**: Slow alternating Ken Burns zoom-in / zoom-out per scene, high-energy camera shake (`"shake": true`), and 0.35s cross-dissolve cuts at scene boundaries.
- **7 Distinct Expressive Font Styles** (`style`):
  - `chalk` — cream hand-drawn wobble + slight alternate tilt (sad / introspective)
  - `poster` — uppercase stacked gold + dark stroke + soft shadow (hype / bold)
  - `dreamy` — soft blush glow italic aesthetic (romantic / atmospheric)
  - `marker` — heavy tilted marker wobble + bold stroke (confident / punchy)
  - `sketch` — cream hollow outlined capitals + hand wobble (storytelling / minimal)
  - `retro` — vintage warm cream + coral offset echo shadow (old-school / nostalgic)
  - `tiles` — white block characters inside stacked crimson tile badges (swag / hook)
- **Hindi + English Auto-Fallback**: Automatically blends `NotoSansDevanagari` with kit display fonts (`Poppins`, `Inter Tight`, `Lora`, `PixelifySans`).
- **Watermark & Outro**: Text-only handle (`@HARDTORELATE` or custom `handle`) hopping cleanly across the 4 corners every 5s, closing on a dim atmospheric end card over the final 1.8s.

## Spec Format (`*.2d-exotic.json` / `*.exotic.json`)
Supports **native `aspect`: `"9:16"` or `"16:9"`**:

```json
{
  "out": "demo.mp4",
  "aspect": "9:16",
  "style": "tiles",
  "title": "NIGHT DRIVE",
  "subtitle": "2D EXOTIC SHOWCASE",
  "handle": "@HARDTORELATE",
  "duration": 20,
  "scenes": [
    { "start": 0, "end": 7, "mood": "sunset", "label": "sunset highway", "props": ["car", "palms", "sun"] },
    { "start": 7, "end": 14, "mood": "rain", "label": "late night rain", "shake": true, "props": ["lamp", "rain", "window"] },
    { "start": 14, "end": 20, "mood": "cosmic", "label": "stars above", "props": ["moon", "hills", "fireflies"] }
  ]
}
```
Custom PNG artwork generated via `scripts/doodle.py` can also be linked per scene using `"image": "scene1.png"`, and timed narration/lyrics can be provided via `script.json` + Fish Audio (`reel.json`) or `"lyrics": "song.lrc"` + `"audio": "song.mp3"`.
