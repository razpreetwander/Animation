#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 4 (Manchitra)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#15803d', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: Stylized Topographic Map with River, Mountains, Compass Rose & Scale
    defs = lg('prithvi_ch4_hero_bg', '#fefce8', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#prithvi_ch4_hero_bg)"/>'
    # Map sheet in center
    b += '<rect x="195" y="28" width="330" height="174" rx="12" fill="#fffbeb" stroke="#b45309" stroke-width="3"/>'
    # Green plain, blue river, brown mountains
    b += '<path d="M210 150 Q280 120 355 152 T510 135 V188 H210 Z" fill="#bbf7d0"/>'
    b += '<path d="M220 95 Q300 72 370 112 T500 96" fill="none" stroke="#2563eb" stroke-width="8" stroke-linecap="round"/>'
    b += '<polygon points="240,95 270,50 300,95" fill="#92400e"/><polygon points="278,95 312,44 346,95" fill="#b45309"/>'
    # Compass rose on left
    b += '<circle cx="96" cy="115" r="46" fill="#ffffff" stroke="#1d4ed8" stroke-width="2.5"/>'
    b += '<polygon points="96,74 104,115 88,115" fill="#dc2626"/><polygon points="96,156 104,115 88,115" fill="#64748b"/>'
    b += '<text x="96" y="64" font-size="13" font-weight="700" fill="#dc2626" text-anchor="middle">उत्तर (N)</text>'
    # Badges
    b += pill(620, 56, '1. दूरी (पैमाना)', 155, '#1d4ed8', '#1d4ed8')
    b += pill(620, 115, '2. दिशा (उत्तर तीर)', 160, '#dc2626', '#dc2626')
    b += pill(620, 174, '3. रूढ़ प्रतीक', 155, '#15803d', '#15803d')
    b += pill(360, 188, 'भौतिक · राजनितिक · थीमैटिक मानचित्र', 260, '#7c2d12', '#d97706')
    save('hero', 720, 230, b, defs)

    # Diagram: Map Types & Standard Color Key
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    items = [
        (95, 'नीला रंग', 'जलाशय (नदी, समुद्र)', '#2563eb', '#dbeafe'),
        (258, 'भूरा रंग', 'पर्वत व पहाड़ियाँ', '#92400e', '#fef3c7'),
        (422, 'पीला रंग', 'पठार भूमि', '#ca8a04', '#fef9c3'),
        (585, 'हरा रंग', 'मैदानी क्षेत्र', '#15803d', '#dcfce7'),
    ]
    for cx, hd, sub, col, bg in items:
        b2 += f'<rect x="{cx - 76}" y="34" width="152" height="148" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        b2 += f'<circle cx="{cx}" cy="76" r="22" fill="{col}"/>'
        b2 += f'<text x="{cx}" y="124" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="152" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('map_color_key', 680, 220, b2, '')

    save('compass_rose', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="36" fill="#ffffff" stroke="#1d4ed8" stroke-width="3"/>'
         '<polygon points="60,24 67,56 53,56" fill="#dc2626"/>'
         '<polygon points="60,88 67,56 53,56" fill="#94a3b8"/>'
         '<text x="60" y="18" font-size="12" font-weight="700" fill="#dc2626" text-anchor="middle">उ</text>', '')
    save('scale_ruler', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="18" y="44" width="84" height="30" rx="5" fill="#fde047" stroke="#b45309" stroke-width="2.5"/>'
         '<path d="M34 44 v12 M50 44 v16 M66 44 v12 M82 44 v16" stroke="#78350f" stroke-width="2.5"/>', '')
    save('sketch_plan', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="26" width="72" height="72" rx="8" fill="#eff6ff" stroke="#2563eb" stroke-width="2.5"/>'
         '<path d="M36 78 C46 54 64 68 82 38" fill="none" stroke="#dc2626" stroke-width="4" stroke-dasharray="6 3"/>', '')


if __name__ == '__main__':
    build()
