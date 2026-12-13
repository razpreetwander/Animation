#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 8 (Bharat: Jalwayu, Vanaspati tatha Vanya Prani)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 165, fg: str = '#1e293b', stroke: str = '#0284c7', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: India Monsoon Winds + 4 Seasons + Forests & Wildlife
    defs = lg('prithvi_ch8_hero_bg', '#dbeafe', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#prithvi_ch8_hero_bg)"/>'
    # Cloud + rain
    b += '<ellipse cx="145" cy="70" rx="52" ry="26" fill="#94a3b8"/>'
    b += '<ellipse cx="178" cy="76" rx="40" ry="22" fill="#cbd5e1"/>'
    for rx in (122, 144, 166, 188):
        b += f'<line x1="{rx}" y1="100" x2="{rx-8}" y2="128" stroke="#2563eb" stroke-width="3" stroke-linecap="round"/>'
    # Sun right
    b += '<circle cx="585" cy="64" r="30" fill="#facc15" stroke="#ea580c" stroke-width="2"/>'
    # Forest hills bottom
    b += '<path d="M0 178 Q180 132 360 170 T720 156 V230 H0Z" fill="#22c55e"/>'
    b += pill(360, 46, 'भारत : मानसूनी जलवायु (अरबी: मौसिम)', 260, '#1d4ed8', '#2563eb')
    b += pill(175, 162, 'दक्षिण-पश्चिम मानसून (जून–सितंबर)', 225, '#0369a1', '#0284c7', 11)
    b += pill(545, 162, 'प्राकृतिक वनस्पति व वन्य प्राणी', 215, '#15803d', '#16a34a', 11)
    b += pill(360, 206, 'सर्वाधिक वर्षा: मौसिनराम · सबसे ठंडा: द्रास/कारगिल', 310, '#7c2d12', '#d97706', 11)
    save('hero', 720, 230, b, defs)

    # Diagram 1: 4 Major Seasons of India
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    seasons = [
        (95, '1. शीत ऋतु (सर्दी)', 'दिसंबर से फरवरी', '#0284c7', '#e0f2fe'),
        (258, '2. ग्रीष्म ऋतु (गर्मी)', 'मार्च से मई', '#ea580c', '#fff7ed'),
        (422, '3. वर्षा (मानसून)', 'जून से सितंबर', '#16a34a', '#dcfce7'),
        (585, '4. शरद (लौटता मानसून)', 'अक्टूबर और नवंबर', '#7c3aed', '#faf5ff'),
    ]
    for cx, hd, sub, col, bg in seasons:
        b2 += f'<rect x="{cx - 76}" y="34" width="152" height="148" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<circle cx="{cx}" cy="74" r="20" fill="{col}"/>'
        b2 += f'<text x="{cx}" y="122" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="148" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('four_indian_seasons', 680, 220, b2, '')

    save('winter_snow', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 22 V92 M30 39 L90 75 M90 39 L30 75" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>', '')
    save('summer_sun', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="30" fill="#facc15" stroke="#ea580c" stroke-width="3"/>', '')
    save('monsoon_cloud', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="52" cy="52" rx="26" ry="18" fill="#60a5fa"/><ellipse cx="76" cy="56" rx="20" ry="15" fill="#93c5fd"/>'
         '<path d="M44 74 l-6 18 M62 74 l-6 18 M80 74 l-6 18" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/>', '')
    save('forest_wildlife', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="54" y="66" width="12" height="36" fill="#8d5524"/>'
         '<polygon points="60,20 26,72 94,72" fill="#16a34a" stroke="#14532d" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
