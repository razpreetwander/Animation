#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 16 (Vrikshah Satpurushah Iva)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch16_bg', '#ecfdf5', '#fef3c7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch16_bg)"/>'
    b += '<rect x="115" y="16" width="490" height="32" rx="16" fill="#ffffff" stroke="#15803d" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#166534" text-anchor="middle">वृक्षाः सत्पुरुषाः इव: परोपकार · वृक्षों का महत्व · व्याकरण पुनरावृत्ति</text>'
    cards = [
        (36, 'सत्पुरुष समान वृक्ष', 'स्वयं धूप सहकर छाया देते\nछाया, फल, काष्ठ सब परोपकार', '#15803d', '#dcfce7'),
        (256, 'प्रकृति के परोपकारी', 'नदियाँ · वृक्ष · सज्जन\nपरोपकाराय सतां विभूतयः', '#0284c7', '#e0f2fe'),
        (476, 'सच्चा ज्ञान व धर्म', 'प्रकृति का सम्मान व संरक्षण\nरूपों व सुभाषितों की पुनरावृत्ति', '#d97706', '#fef3c7'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#ecfdf5" stroke="#86efac" stroke-width="2"/>'
    parts = [
        (114, 'वृक्ष (तरु)', 'धूप सहते, दूसरों को छाया व फल देते', '#15803d', '#ffffff'),
        (330, 'नदी व मेघ', 'स्वयं जल न पीकर सबको सींचते', '#0284c7', '#e0f2fe'),
        (546, 'सज्जन (सत्पुरुष)', 'अपना जीवन व धन परोपकार में लगाते', '#d97706', '#fef3c7'),
    ]
    for cx, t, sub, col, bg in parts:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('noble_trees', 660, 186, b2, '')

    save('shade_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="36" fill="#78350f"/>'
         '<circle cx="60" cy="46" r="30" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>', '')
    save('fruit_gift', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="60" r="24" fill="#ef4444" stroke="#991b1b" stroke-width="2.5"/>'
         '<path d="M60 36 Q68 22 76 28 Q70 38 60 36 Z" fill="#16a34a"/>', '')
    save('noble_sun', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="26" fill="#fde047" stroke="#d97706" stroke-width="3"/>', '')
    save('river_gift', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M20 50 Q40 36 60 50 T100 50 M20 72 Q40 58 60 72 T100 72" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
