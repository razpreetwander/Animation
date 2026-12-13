# AceYourExaam Visual Notes Studio (`notes` branch)

Maintained by **razpreetwander** for illustrated Hindi/English Class 6–12 study notes on `https://github.com/razpreetwander/Animation` (`notes` branch).

## Core Rules
1. **Follow `skills/hindi-visual-notes/SKILL.md` strictly**:
   - **Never alter even a single character of the source text** (preserve original headings, punctuation like `|` or `:-`, numbering, and spellings). List any source spelling typos separately for the user after generation.
   - **Never copy-paste extracted PDF text on legacy Hindi fonts (Kruti Dev / Mangal)** — always read pre-rendered **`.png`/`.jpg` page images** (NEVER pass raw `.pdf` files directly to `view_file`, because legacy Kruti Dev PDFs can trigger `400 INVALID_MEDIA`; render crisp page images on GitHub Actions using `.github/workflows/source_previews.yml` first!).
   - **Zero emojis** in `chapter.json` (use crisp SVG artwork in `art/` or `skills/hindi-visual-notes/assets/icons/`).
   - Every definition needs an adjacent illustration (`icons`, `figure`, `cards`, `hero.svg`). Every SVG must include `viewBox`, `font-family="P"`, and unique gradient IDs per file.
   - Preserve `@AceYourExaam` branding (`logo_hd.png`, footer, copyright, clickable Instagram/YouTube buttons).
2. **Project Structure**:
   - `sources/6th BOOK_NOTES/`: Raw plain source chapter PDFs.
   - `chapters/<book>/<chapter>/`: Authored `chapter.json` + custom `art/*.svg` generator scripts.
   - `scripts/build_notes.py`: Universal builder that compiles PDFs, generates contact-sheet PNG grids (`.sheet.jpg`), and packages book `.zip` bundles inside `outputs/`.
3. **Cloud Execution via GitHub Actions**:
   - Heavy Chromium (`playwright`) + `poppler` (`pdftoppm`) PDF rendering runs in GitHub Actions (`.github/workflows/notes.yml`), uploading direct downloadable `.pdf`, `.sheet.jpg`, and `.zip` artifacts.
