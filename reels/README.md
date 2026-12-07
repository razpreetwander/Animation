# `reels/` — Animation Projects Directory

Place every new video project inside its own subfolder under `reels/<project-name>/`.

## Quick Spec-Driven Videos
Put a spec JSON file with the matching suffix inside `reels/<project-name>/`:

| Skill | Filename Pattern | Example |
|---|---|---|
| `graph` | `*.graph.json` | `reels/followers-growth/followers.graph.json` |
| `minimalistic-graphics` | `*.minimal.json` or `*.minimalistic-graphics.json` | `reels/daily-habits/habits.minimal.json` |
| `dan-koe` | `*.dankoe.json` or `*.dan-koe.json` | `reels/compounding/choices.dankoe.json` |
| `kurzgesagt` | `*.kurzgesagt.json` | `reels/planets-fit/planets.kurzgesagt.json` |
| `map-route` | `*.map-route.json` or `*.map.json` | `reels/gym-run/route.map-route.json` |
| `breakdown` | `*.breakdown.json` | `reels/phone-teardown/phone.breakdown.json` |
| `low-poly` | `*.lowpoly.json` or `*.low-poly.json` | `reels/station-dog/hachiko.lowpoly.json` |
| `minecraft` | `*.minecraft.json` | `reels/tiny-cottage/cottage.minecraft.json` |

Alternatively, include a `reel.json` manifest:
```json
{
  "skill": "graph",
  "spec": "my-data.json"
}
```

## Full Explainer Engine Projects
- **`stick-figure`**: Copy `skills/stick-figure/engine/template/` into `reels/<project-name>/`, edit `script.json`, `web/shots.js`, and `audio.py`.
- **`zach-d-films` / `zach-3d-films`**: Copy `skills/zach-d-films/engine/` into `reels/<project-name>/`, add `script.json`, edit `src/shots.js` / `src/props.js`.

When pushed to `main` under `reels/**`, GitHub Actions (`.github/workflows/render.yml`) automatically detects the skill, renders the `1080×1920` `.mp4` + `.sheet.jpg`, and uploads downloadable build artifacts.
