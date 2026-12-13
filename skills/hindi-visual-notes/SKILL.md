---
name: hindi-visual-notes
description: Plain Hindi/Hinglish/English notes PDF ko AceYourExaam ke photo wale A4 notes banata hai, text same rakh kar. Use for "sundar notes", "photo wale notes", "bulk notes".
---

# AceYourExaam Visual Notes

**Sabse zaroori niyam: source ka text ek akshar bhi nahi badalna.**

## Zaroorat
Code execution on. Python: playwright (Chromium), pypdf, reportlab, Pillow. Command: `pdftoppm` (poppler). Poppins font, logo aur icons `assets/` mein hain.

`SKILL_DIR` = is file wala folder. Skill folder mein kuch likhna nahi; saara kaam `work/` mein, final PDF outputs folder mein.

## Steps (har PDF ke liye)
1. `mkdir -p work/<chapter>/art; pdftoppm -r 110 -png input.pdf work/<chapter>/src`, phir **har page image dekhein**. PDF ka text extract/copy mat karein: purane Hindi fonts (Mangal, Kruti Dev) mein matra toot jati hain.
2. `work/<chapter>/chapter.json` banayein. Pattern: `SKILL_DIR/examples/ch1/chapter.json` (content wahan se copy nahi karna). Spelling, `|`, numbering, headings sab source jaisa. Source mein galti dikhe to theek nahi karni, aakhir mein list deni hai.
3. Pictures `work/<chapter>/art/` mein banayein, `hero.svg` samet (viewBox `0 0 720 230`, chapter ke topic ka scene).
4. `python SKILL_DIR/scripts/make_notes.py work/<chapter>/chapter.json <outputs>/<name>_notes.pdf --preview work/<chapter>/preview`
5. **Har preview page dekh kar jaanch:** source ki har line maujood; labels sahi jagah; kuch kata/overlap nahi; logo, footer, buttons dikh rahe; aakhri page par sirf ek-do box bach jaye to figure `width` kam karke dobara render.
6. Sirf PDF share karein, saath mein source ki spelling galtiyon ki list.

## chapter.json
Top level: `title`, `subtitle`, `hero` (`art/hero.svg`), `blocks`. Color: red, blue, green, orange, purple.

| type | fields | kab |
|---|---|---|
| `heading` | text, color | section title |
| `def` | term, text, color | paribhasha |
| `text` | text | saada para |
| `list` | items, color | points |
| `icons` | items: [{icon, label}], color | udaharan (ek row mein max 6) |
| `figure` | svg, width (%), caption, color | diagram |
| `cards` | items: [{svg, text}], color | 2-column picture + line |
| `group` | blocks | ek hi page par rakhna ho |
| `pagebreak` | | naya page |

`**bold**` text ke andar chal sakta hai.

## Picture rules
- **Emoji kabhi nahi** (script rok deta hai).
- Har definition ke paas picture; diagram scientifically sahi.
- Diagrams (paudhe ke bhaag, ankuran, process, body parts) khud detailed SVG banayein: gradients, natural shapes, dashed leader lines, pill labels. Style: `examples/ch1/draw_art.py`.
- Chhoti cheezein: `icons` block, `icon` = `assets/icons/` ki file ka naam (cow, milk, salt, lion, ...; `ls` karke dekhein). Na mile to `art/<naam>.svg` banayein (viewBox `0 0 120 120`, gradient, outline, shadow; style `scripts/draw_icons.py`).
- SVG mein `viewBox` zaroor, text par `font-family="P"`, gradient `id` har file mein alag (file ka naam prefix).
- Picture ke naye labels sahi spelling mein. Internet images, cartoon characters ya doosre brands ke logo nahi.

## Branding (script khud lagata hai, hatana ya badalna nahi)
- Bada halka blur logo har page par (`assets/brand/logo_hd.png`); page 1 par header ke neeche, baaki par beech mein.
- Footer: `@AceYourExaam` + "© AceYourExaam Copyright Content" + page number. Saal nahi likhna.
- Neeche-daayein tap hone wale Instagram aur YouTube buttons.
- User bole tabhi badlein: `scripts/make_notes.py` mein `FOOTER`, `COPYRIGHT`, `LINKS`.

## Bulk mode
Ek-ek chapter par steps 1–5 poore karein, har chapter ka alag folder, 3–5 files ka batch. Aakhir mein saare PDFs aur har file ki spelling list ek saath dein. Koi page padha na jaye to andaza mat lagayein, user ko batayein.
