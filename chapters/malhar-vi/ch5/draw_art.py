#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 5 (Rahim Ke Dohe)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch5_bg', '#fefce8', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch5_bg)"/>'
    b += '<rect x="0" y="176" width="720" height="54" fill="#86efac"/>'
    # Fruit tree (selfless) & flowing river
    b += '<rect x="148" y="106" width="24" height="72" fill="#78350f"/>'
    b += '<circle cx="160" cy="84" r="46" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
    for fx, fy in ((142, 72), (176, 78), (156, 98)):
        b += f'<circle cx="{fx}" cy="{fy}" r="6" fill="#ef4444"/>'
    b += '<path d="M290 230 Q360 156 440 230 Z" fill="#38bdf8"/>'
    # Broken thread with knot on right
    b += '<path d="M510 120 Q560 94 610 120" fill="none" stroke="#db2777" stroke-width="4" stroke-dasharray="6 4"/>'
    b += '<circle cx="560" cy="108" r="8" fill="#be185d"/>'
    for bx, t, col in [(155, 'तरुवर व सरवर (परोपकार)', '#15803d'), (360, 'प्रेम का धागा व गाँठ', '#db2777'), (565, 'छोटे-बड़े का सम्मान', '#2563eb')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="196" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    cards = [
        (170, 62, 'तरुवर व सरवर', 'वृक्ष फल नहीं खाता, नदी जल नहीं पीती', '#15803d', '#ecfdf5'),
        (490, 62, 'प्रेम का धागा', 'टूटे तो पहले जैसा नहीं; जुड़ने पर गाँठ', '#db2777', '#fdf2f8'),
        (170, 138, 'सुई और तलवार', 'बड़े के आगे छोटे की उपयोगिता मत भुलाओ', '#2563eb', '#eff6ff'),
        (490, 138, 'पानी गये न ऊबरे', 'मोती, मानुष और चून — तीनों का आधार', '#d97706', '#fffbeb'),
    ]
    for cx, cy, t, sub, col, bg in cards:
        b2 += f'<rect x="{cx-144}" y="{cy-28}" width="288" height="58" rx="10" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        b2 += f'<text x="{cx}" y="{cy-6}" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="{cy+16}" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('dohe_symbols', 660, 196, b2, '')

    save('fruit_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="36" fill="#78350f"/>'
         '<circle cx="60" cy="46" r="28" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="48" cy="44" r="5" fill="#dc2626"/><circle cx="72" cy="48" r="5" fill="#dc2626"/>', '')
    save('pearl_thread', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M22 64 Q44 40 60 64 Q76 88 98 64" fill="none" stroke="#db2777" stroke-width="4.5" stroke-linecap="round"/>'
         '<circle cx="60" cy="64" r="10" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>', '')
    save('needle_sword', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="36" y1="88" x2="84" y2="28" stroke="#64748b" stroke-width="5" stroke-linecap="round"/>'
         '<circle cx="80" cy="33" r="4" fill="#ffffff" stroke="#64748b" stroke-width="2"/>', '')
    save('raindrop_water', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<path d="M60 22 C86 58 88 86 60 94 C32 86 34 58 60 22 Z" fill="#0284c7" stroke="#0c4a6e" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
