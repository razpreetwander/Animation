#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 13 (Ped Ki Baat - Jagadish Chandra Bose)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch13_bg', '#ecfdf5', '#fefce8', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch13_bg)"/>'
    b += '<rect x="0" y="168" width="720" height="62" fill="#92400e" opacity="0.28"/>'
    # Sun + tall tree + roots absorbing water
    b += '<circle cx="110" cy="64" r="24" fill="#fde047" stroke="#f59e0b" stroke-width="2"/>'
    b += '<rect x="344" y="102" width="32" height="72" fill="#78350f"/>'
    b += '<circle cx="360" cy="76" r="48" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
    b += '<path d="M350 174 Q320 198 296 208 M360 174 V212 M370 174 Q400 198 424 208" fill="none" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
    for bx, t, col in [(155, 'अंकुरण व जल-शोषण', '#0284c7'), (360, 'सूर्य-प्रकाश व पत्तियों का भोजन', '#15803d'), (565, 'जगदीश चंद्र बसु · वृक्ष-चक्र', '#b45309')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#ecfdf5" stroke="#86efac" stroke-width="2"/>'
    cycle = [
        (114, '1. सोया बीज', 'मिट्टी की नमी व गर्मी से जागृत अंकुर', '#b45309', '#fffbeb'),
        (330, '2. जड़ व पत्तियाँ', 'जड़ से जल और सूर्य से भोजन-निर्माण', '#15803d', '#ffffff'),
        (546, '3. फल व नए बीज', 'वार्षिक छल्ले व संतान के रूप में बीज', '#0284c7', '#eff6ff'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(cycle):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#15803d" stroke-width="3"/>'
    save('plant_lifecycle', 660, 186, b2, '')

    save('tree_sapling', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="36" fill="#78350f"/>'
         '<circle cx="60" cy="46" r="28" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>', '')
    save('water_roots', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 28 V60 M60 60 Q42 78 30 92 M60 60 Q78 78 90 92 M60 60 V94" fill="none" stroke="#92400e" stroke-width="5" stroke-linecap="round"/>'
         '<circle cx="34" cy="44" r="7" fill="#38bdf8"/><circle cx="86" cy="44" r="7" fill="#38bdf8"/>', '')
    save('sunlight_leaf', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M28 84 Q36 32 88 26 Q86 78 36 86 Z" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         '<line x1="34" y1="82" x2="78" y2="34" stroke="#dcfce7" stroke-width="2.5"/>', '')
    save('tree_rings', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="32" fill="#fde68a" stroke="#78350f" stroke-width="5"/>'
         '<circle cx="60" cy="58" r="21" fill="none" stroke="#b45309" stroke-width="2.5"/>'
         '<circle cx="60" cy="58" r="10" fill="none" stroke="#b45309" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
