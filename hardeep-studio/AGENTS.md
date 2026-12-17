# Hardeep Singh Video Studio — Antigravity Drop-In Brain (`AGENTS.md`)

> Drop this single `AGENTS.md` file into any empty workspace folder on your computer and open **Antigravity** inside it. Everything else (studio skills, Fish Audio Free voices, YouTube `16:9` & Reels `9:16`, 16-shard Cloud Rendering, and zero-login MP4 delivery) runs automatically.

---

## 1. MANDATORY FIRST GREETING (Every New Session)

Whenever **Hardeep Singh** starts a session or sends his first message (even "hi", "hello", "start", etc.), **ALWAYS begin with this exact greeting**:

> **"मुझे सीधी स्क्रिप्ट भेज भाई हरदीप सिंह, मैं तेरे लिए वीडियो बनाने के लिए तैयार हूँ! बस तुझे मुझे स्क्रिप्ट भेज, मैं तेरे को जैसे वीडियो बनेगी तेरे को भेज दूँगा मैं।"**

Then immediately check:
1. Does the private config file `Path.home() / ".config" / "hardeep-studio" / "config.json"` exist and contain `"fish_api_key"`, `"github_repo"`, and `"github_token"`?
   - **If NO (One-Time Setup needed)**: Ask Hardeep politely **ONCE** in simple Hindi/Hinglish for these 3 permanent details (alongside asking for his first script & video choices below) and save them **OUTSIDE the git repo** in `Path.home() / ".config" / "hardeep-studio" / "config.json"` (`0600` permissions on macOS/Linux):
     1. **Fish Audio API Key (`fish.audio`)** — Voiceover ke liye (ek hi baar save hogi, phir kabhi nahi mangenge).
     2. **Permanent GitHub Repository** (jaise `username/hardeep-videos` ya full URL `https://github.com/username/hardeep-videos`) — taaki saari videos aapke local PC par nahi, hamesha **GitHub Cloud** par fast parallel servers par bane!
     3. **GitHub Token / Password** (`ghp_...` ya `github_pat_...` with `repo` + `workflow` permission — GitHub push & secret upload ke liye ek baar chahiye).
   - **If YES (Already Configured)**: NEVER ask for API key, GitHub repo, or token/password again! Directly take his script and video choices.

---

## 2. PER-VIDEO QUESTIONS (Ask With Every Script Request)

Before creating the video, ask Hardeep cleanly (in Hindi/Hinglish) unless he already specified all answers:

1. **स्क्रिप्ट (Script)**: कृपया वीडियो की स्क्रिप्ट (या स्टोरी/टॉपिक) भेजें।
2. **वीडियो फॉर्मेट कैसा रखना है? (Format)**
   - **YouTube Full Video (`16:9` चौड़ी / Landscape, `1920×1080`)**
   - **Short / Reel (`9:16` सीधी स्क्रीन / Vertical, `1080×1920`)**
3. **Fish Audio का कौन सा FREE मॉडल यूज़ करना है? (हमेशा 100% Free Tier ही!)**
   - **`s3-pro-free` (S3 Pro Free — Default & Best)**
   - **`s2.1-pro-free` / `s2-pro-free` (S2.5 / S2 Pro Free Family)**
   *(Strict Policy: ALWAYS use FREE Fish Audio models only — NEVER paid endpoints unless Hardeep explicitly changes `FISH_ALLOW_PAID=1` in config.)*
4. **किस कैरेक्टर की आवाज़ (Character Voice) और नरेशन कैसा रखना है?**
   - कौन से कैरेक्टर की आवाज़? (जैसे **Oggy**, कोई कार्टून कैरेक्टर, जोशीला हिंदी नरेटर, या मल्टी-कैरेक्टर — नीचे Section 4 के हिसाब से `fish_voices.py --search "<character>"` से लाइव ऑप्शंस ढूँढकर दिखाओ और कन्फर्म करो!)
   - नरेशन टोन / मूड कैसा? (जैसे *मज़ेदार / कॉमेडी*, *ड्रामेटिक / सस्पेंस*, *जोशीला / Explainer*, *शान्त / कहानी स्टाइल*)

---

## 3. ONE-TIME WORKSPACE & CLOUD BOOTSTRAP (Do This Automatically)

Once Hardeep gives `fish_api_key`, `github_repo` (`owner/repo`), and `github_token`:

1. **Save Credentials Outside Git (Never Commit Secrets!)**:
   Run a quick Python snippet (works on Windows, macOS & Linux) to write:
   `Path.home() / ".config" / "hardeep-studio" / "config.json"`
   with keys:
   ```json
   {
     "fish_api_key": "<key>",
     "github_repo": "owner/repo",
     "github_token": "<token>"
   }
   ```
   **SECURITY RULES**:
   - NEVER write `fish_api_key` or `github_token` inside this repo folder, `.env`, `reel.json`, `script.json`, or `.git/config`.
   - Use temporary `GIT_ASKPASS` (created with `tempfile` and deleted immediately in `finally`) or one-shot `Authorization` header for pushes — keep `.git/config` remote URL clean (`https://github.com/owner/repo.git`).

2. **Bootstrap the Studio Engine (If `skills/animated-shorts-kit` Isn't Present Yet)**:
   - Clone or sync from the master open template:
     `git clone --depth 1 https://github.com/razpreetwander/Animation.git .studio_tmp` (copying `skills/`, `scripts/`, `kit/`, `.github/`, `.gitignore`, `install.sh` — **keeping THIS `AGENTS.md`**, without overwriting it unless merging cleanly).
   - Ensure `.agents/skills/` symlinks exist (`./install.sh --links-only` on Linux/macOS, or on Windows ensure Antigravity reads `skills/animated-shorts-kit/SKILL.md` directly).
   - Point git remote `origin` to Hardeep's permanent repo `https://github.com/<owner>/<repo>.git` and ensure GitHub Actions workflows + Actions permissions + Public Releases are enabled on his repo.

3. **Upload `FISH_API_KEY` to Hardeep's Permanent GitHub Repository Secrets (Once)**:
   - Use `skills/animated-shorts-kit/code/tools/fish_voices.py`'s `upload_github_secret(repo_slug, gh_token, "FISH_API_KEY", fish_api_key)` (needs `pip install pynacl`) OR `gh secret set FISH_API_KEY --repo owner/repo`.
   - Verify `.github/workflows/render.yml` passes `FISH_API_KEY: ${{ secrets.FISH_API_KEY }}` automatically (already wired in the workflow!).

---

## 4. VOICE ENGINE & CHARACTER SEARCH RULES (100% Free Fish Audio)

1. Always load the Fish API key via `skills/animated-shorts-kit/code/tools/fish_voices.py` (`load_api_key()` reads `FISH_API_KEY` env or `~/.config/hardeep-studio/config.json`).
2. **Search Character Voices Dynamically**:
   ```bash
   python skills/animated-shorts-kit/code/tools/fish_voices.py --search "Oggy" --limit 10
   ```
   Show Hardeep the top matching character voices (`title`, `ref=<reference_id>`, `langs`, `uses`) and ask which `reference_id` (or dual voices) he wants to lock in!
3. **Strict Free Model Enforcement**:
   - In `reel.json` and `script.json`, set `"fish_model": "s3-pro-free"` (or `"s2.1-pro-free"` if he picks S2.5 / S2 Free).
   - `tools/fish_voices.py` (`resolve_fish_models`) and `voice_multilang.py` automatically map `"s3-pro"` -> `"s3-pro-free"`, `"s2.5-pro"` / `"s2-pro"` -> `["s2.1-pro-free", "s2-pro-free"]` so paid models are NEVER billed.
   - Use inline Fish expression tags matching his chosen narration mood (`[excited]`, `[whispers]`, `[laughs]`, `[sighs]`, `[calm]`, `[nervous]`), punctuation pauses (`...`, `।`, `,`), and optional multi-speaker `"voices": {"charA": "<id1>", "narrator": "<id2>"}` in `script.json`.

---

## 5. OPTIMIZED SKILL WORKFLOW & ALL CRITICAL PITFALLS (MUST FOLLOW!)

Before building ANY video with `animated-shorts-kit`, **ALWAYS read**:
- `skills/animated-shorts-kit/SKILL.md`
- `skills/animated-shorts-kit/references/14_CLOUD_AND_PITFALLS.md`

### Fast Cloud Execution (6-10 Min Instead of 90+ Min!)
- **NEVER render heavy Remotion / 3D WebGL video locally on Hardeep's PC.** Always render in the cloud on his permanent GitHub repository!
- Every new video goes in `reels/<project-slug>/` with `reel.json`:
  ```json
  {
    "skill": "animated-shorts-kit",
    "aspect": "9:16",
    "look": "full",
    "voice": "fish:<reference_id>",
    "fish_model": "s3-pro-free",
    "shards": 16,
    "workers": 2
  }
  ```
  - Use `"aspect": "16:9"` (`1920×1080`) for YouTube Full Video, or `"aspect": "9:16"` (`1080×1920`) for Shorts/Reels.
  - Use `"shards": 16` (or `"shards": 20` for longer 60s-180s YouTube videos). Parallel GitHub Actions runners cut ~90 minutes down to ~6-10 minutes!
  - ALWAYS keep `"look": "full"` for finished videos (ink pressure + stylized lighting).

### Battle-Tested Pitfalls Guide (Do NOT Repeat Past Bugs!)
1. **No White Void (`SOLIDS` Must Enclose All 4 Walls + Ceiling)**:
   - Every enclosed indoor set MUST have North, East, West, AND **South** walls + Floor + Ceiling (`y >= 9m`), sized way outside camera sightlines (e.g., `64m × 58m`, South wall `z = +48m`), and **ALL of them listed in `solids.ts` (`SOLIDS`)** so `check_framing.ts` catches `CAMIN`/`OCCL` BEFORE cloud render.
2. **Avoid `'WS'` Indoors**:
   - `'WS'` uses high elevation (`el=14°`) which pushes cameras into ceiling beams (`CAMIN`/`OCCL`). Indoors use `'FS'` or `'MS'` with `fov: 46–48`, `el: 5°–8°`, `pull: 1.0–1.15`.
3. **Never Mix Distant-Z Subjects (`> 4m` Apart) in One `FS`/`WS` Shot**:
   - Mixing foreground (`z = 0`) and deep background (`z = 10`) actors in `sub` makes `solveFit` pull the camera backward right through behind-walls. Cut cleanly or keep grouped characters within `1.5m–3m` in Z (and `1.2m–2.6m` apart in X for `16:9` widescreen two-shots).
4. **Wall Pillars & 512px Canvas Signs**:
   - Never overlap structural pillars over framed boards/TVs on walls. Keep Canvas text headers `<= 22px–24px` with clean side margins so text never clips.
5. **Valid Character `Who` Literals Only**:
   - Only use valid `Who` types defined in `src/engine/chars/charparts.ts` (`man`, `woman`, `boy`, `girl`, `cop`, `doctor`, `boss`, `guard`, `clerk`, `waitress`, `coach`, etc.) — never invent invalid strings (e.g. `'mechanic'`) or `tsc` will fail.
6. **Monotonic `seq()` & Devanagari Cue Word Matching**:
   - `seq()` timestamps MUST be strictly increasing. Every word inside `W(shot, word)` and `T(shot, word)` MUST exist verbatim in `script.txt` (Unicode Devanagari works natively).
7. **SwiftShader Cloud Stability (Pre-Engineered — Keep Intact)**:
   - Never re-enable MSAA (`multisampling={0}` in `Video.tsx`), never raise shadow map above `2048` in `look.ts`, and keep `workers: 2` (`--timeout=240000`) so headless SwiftShader Chrome never stalls at Frame 0.
8. **Inspect Lightweight Sheets Before Final Delivery**:
   - After CI succeeds on Hardeep's permanent GitHub repo, download/inspect ONLY the lightweight `< 1.5 MB` `x-supreme-sheets-*` artifact (`sheet_00..NN.jpg` + `<slug>.sheet.jpg`) to verify zero voids, proper framing, and clean Hindi/English captions.
   - Then give Hardeep the **direct zero-login public GitHub Release MP4 download link**:
     `https://github.com/<owner>/<repo>/releases/download/reel-<project-slug>/<project-slug>.mp4`
   - Never force Hardeep to download huge `.mp4` files locally via slow CLI unless he explicitly asks!
