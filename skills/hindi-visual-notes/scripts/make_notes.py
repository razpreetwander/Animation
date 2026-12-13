#!/usr/bin/env python3
"""chapter.json + art/*.svg  ->  colourful A4 notes PDF (Chromium, so Hindi matras render correctly).
Usage: python make_notes.py chapter.json output.pdf [--preview DIR]"""
import base64, html, io, json, re, sys, subprocess
from pathlib import Path
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageFilter
from pypdf.annotations import Link
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas

SKILL = Path(__file__).resolve().parent.parent
FOOTER = "@AceYourExaam"
COPYRIGHT = "\u00a9 AceYourExaam Copyright Content"
LOGO = SKILL / "assets" / "brand" / "logo_hd.png"
LINKS = [("Instagram", "#c13584", "https://www.instagram.com/aceyourexaam?lqvp=bm5vaHlpNG05aTYx"),
         ("YouTube", "#d60000", "https://m.youtube.com/@aceyourexaam")]
COLORS = {"red":("#b4232c","#fff1f1"), "blue":("#1558b0","#eef5ff"), "green":("#1f7a3a","#eefaf0"),
          "orange":("#b85c00","#fff6e8"), "purple":("#6b3fa0","#f6f0ff")}

def t(s):  # escape; **bold** allowed
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(s, quote=False))

def svg(base, name):
    return (base / name).read_text(encoding="utf-8")

def block(b, base):
    k = b["type"]; fg, bg = COLORS[b.get("color", "blue")]
    style = f'style="--fg:{fg};--bg:{bg}"'
    if k == "heading":
        return f'<h2 {style}>{t(b["text"])}</h2>'
    if k == "text":
        return f'<p>{t(b["text"])}</p>'
    if k == "def":
        return f'<div class="box" {style}><div class="term">{t(b["term"])}</div><p>{t(b["text"])}</p></div>'
    if k == "list":
        return f'<ul {style}>' + "".join(f"<li>{t(i)}</li>" for i in b["items"]) + "</ul>"
    if k == "icons":
        def icon(n):  # chapter ke art/ mein ho to wahi, warna skill library
            f = base / "art" / f"{n}.svg"
            return (f if f.exists() else SKILL / "assets" / "icons" / f"{n}.svg").read_text(encoding="utf-8")
        cells = "".join(f'<div class="ic">{icon(i["icon"])}{t(i["label"])}</div>' for i in b["items"])
        return f'<div class="icons" {style}>{cells}</div>'
    if k == "figure":
        cap = f'<figcaption>{t(b["caption"])}</figcaption>' if b.get("caption") else ""
        return f'<figure {style}><div style="width:{int(b.get("width",100))}%;margin:auto">{svg(base, b["svg"])}</div>{cap}</figure>'
    if k == "cards":
        cells = "".join(f'<div class="card">{svg(base, c["svg"])}<p>{t(c["text"])}</p></div>' for c in b["items"])
        return f'<div class="cards" {style}>{cells}</div>'
    if k == "group":  # keep these together on one page
        return '<div class="group">' + "".join(block(x, base) for x in b["blocks"]) + "</div>"
    if k == "pagebreak":
        return '<div class="pb"></div>'
    sys.exit(f"Unknown block type: {k}")

def font(weight, name):
    data = base64.b64encode((SKILL / "assets" / name).read_bytes()).decode()
    return f"@font-face{{font-family:P;font-weight:{weight};src:url(data:font/ttf;base64,{data})}}"

CSS = """
@page{size:A4;margin:10mm 12mm 22mm}
*{box-sizing:border-box;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font-family:P,sans-serif;font-size:14.5pt;line-height:1.6;color:#1d2330}
p{margin:6px 0}
header{background:linear-gradient(135deg,#14532d,#2f9e55);color:#fff;border-radius:18px;padding:12px 16px 0;text-align:center;overflow:hidden}
header h1{font-size:25pt;margin:0;line-height:1.5}
header .sub{font-size:16pt;font-weight:500;color:#fff3b0}
header svg{display:block;width:100%;height:auto;margin-top:4px}
h2{font-size:17pt;color:#fff;background:var(--fg);border-radius:10px;padding:5px 14px;margin:14px 0 8px;break-after:avoid}
.box{background:var(--bg);border-left:7px solid var(--fg);border-radius:12px;padding:8px 16px;margin:10px 0;break-inside:avoid}
.term{color:var(--fg);font-weight:700;font-size:17pt}
ul{list-style:none;padding:0;margin:8px 0}
li{background:var(--bg);border-radius:10px;padding:5px 14px;margin:6px 0;border-left:5px solid var(--fg);break-inside:avoid}
.icons{display:flex;gap:8px;margin:8px 0;break-inside:avoid}
.ic{flex:1;text-align:center;border:2px solid var(--fg);background:var(--bg);border-radius:14px;padding:6px 2px;font-size:12.5pt;font-weight:500}
.ic svg{display:block;width:100%;height:19mm;margin:0 auto 2px}
figure{margin:10px 0;border:2px solid var(--fg);border-radius:14px;padding:8px;background:#fff;break-inside:avoid}
figure svg{display:block;width:100%;height:auto}
figcaption{text-align:center;font-weight:700;color:var(--fg)}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0}
.card{border:2px solid var(--fg);background:var(--bg);border-radius:14px;padding:8px;text-align:center;break-inside:avoid}
.card svg{display:block;width:100%;height:40mm}
.card p{font-size:13pt;font-weight:500;line-height:1.55}
.group{break-inside:avoid}
.pb{break-after:page}
"""

def add_branding(pdf, has_hero):
    """Har page: bada halka blur logo (watermark), footer, aur tap hone wale Instagram/YouTube buttons."""
    logo = Image.open(LOGO).convert("RGBA"); logo.thumbnail((700, 760))
    logo = logo.filter(ImageFilter.GaussianBlur(1.6))
    logo.putalpha(logo.getchannel("A").point(lambda v: int(v * 0.10)))  # 0.10 = kitna halka
    w = 140*mm; h = w * logo.height / logo.width
    W, H = A4; bw, bh, bx = 30*mm, 7.5*mm, W - 42*mm
    spots = [(bx, 13*mm), (bx, 3.5*mm)]
    writer = PdfWriter(clone_from=str(pdf)); n = len(writer.pages)
    buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=A4); img = ImageReader(logo)
    for num in range(1, n + 1):
        cy = 108*mm if num == 1 and has_hero else H/2  # page 1: hare header ke neeche
        c.drawImage(img, (W-w)/2, cy - h/2, w, h, mask="auto")
        c.setFont("Helvetica-Bold", 11); c.setFillColor(HexColor("#1f7a3a")); c.drawCentredString(W/2, 12*mm, FOOTER)
        c.setFont("Helvetica", 8.5); c.setFillColor(HexColor("#666666")); c.drawCentredString(W/2, 7*mm, f"{COPYRIGHT}   |   {num}")
        for (label, color, _), (x, y) in zip(LINKS, spots):
            c.setFillColor(HexColor(color)); c.roundRect(x, y, bw, bh, bh/2, stroke=0, fill=1)
            c.setFillColor(HexColor("#ffffff")); c.setFont("Helvetica-Bold", 10.5); c.drawCentredString(x + bw/2, y + 2.4*mm, label)
        c.showPage()
    c.save()
    for i, (page, over) in enumerate(zip(writer.pages, PdfReader(buf).pages)):
        page.merge_page(over)
        for (_, _, url), (x, y) in zip(LINKS, spots):
            writer.add_annotation(page_number=i, annotation=Link(rect=(x, y, x+bw, y+bh), url=url, border=[0, 0, 0]))
    writer.compress_identical_objects()
    writer.write(str(pdf))

def main():
    src, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    ch = json.loads(src.read_text(encoding="utf-8")); base = src.parent
    if re.search("[\U0001F000-\U0001FAFF]", json.dumps(ch, ensure_ascii=False)):
        sys.exit("Emoji allowed nahi: SVG icon use karein (assets/icons ya art/)")
    hero = svg(base, ch["hero"]) if ch.get("hero") else ""
    page_html = ('<!doctype html><html lang="hi"><meta charset="utf-8"><style>'
        + font(400, "Poppins-Regular.ttf") + font(500, "Poppins-Medium.ttf") + font(700, "Poppins-Bold.ttf") + CSS
        + f'</style><header><h1>{t(ch["title"])}</h1><div class="sub">{t(ch.get("subtitle",""))}</div>{hero}</header>'
        + "".join(block(b, base) for b in ch["blocks"]) + "</html>")
    out.parent.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        br = p.chromium.launch(); pg = br.new_page()
        pg.set_content(page_html, wait_until="load"); pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(out), format="A4", print_background=True, prefer_css_page_size=True)
        br.close()
    add_branding(out, bool(hero))
    if "--preview" in sys.argv:
        d = Path(sys.argv[sys.argv.index("--preview") + 1]); d.mkdir(parents=True, exist_ok=True)
        subprocess.run(["pdftoppm", "-r", "60", "-png", str(out), str(d / "page")], check=True)
    print("OK:", out)

if __name__ == "__main__":
    main()
