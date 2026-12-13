#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 6 (Prithvi Ke Pramukh Sthalroop)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 155, fg: str = '#1e293b', stroke: str = '#15803d', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: Mountain -> Plateau -> Plain Relief Cross Section
    defs = lg('prithvi_ch6_hero_sky', '#dbeafe', '#f0fdf4') + lg('prithvi_ch6_hero_mt', '#92400e', '#78350f')
    b = '<rect width="720" height="230" fill="url(#prithvi_ch6_hero_sky)"/>'
    # Mountain on left
    b += '<polygon points="20,196 125,44 235,196" fill="url(#prithvi_ch6_hero_mt)" stroke="#451a03" stroke-width="2.5"/>'
    b += '<polygon points="94,88 125,44 156,88 140,80 125,92 110,80" fill="#ffffff"/>'  # snow cap
    # Plateau in middle (flat table-top)
    b += '<polygon points="225,196 270,112 435,112 475,196" fill="#eab308" stroke="#854d0e" stroke-width="2.5"/>'
    # Plain with river on right
    b += '<rect x="465" y="168" width="255" height="62" fill="#22c55e"/>'
    b += '<rect x="0" y="196" width="720" height="34" fill="#16a34a"/>'
    b += '<path d="M520 168 Q575 186 555 210 T610 230" fill="none" stroke="#3b82f6" stroke-width="10" stroke-linecap="round"/>'
    b += pill(125, 28, '1. पर्वत (शंक्वाकार शिखर)', 170, '#78350f', '#92400e')
    b += pill(355, 86, '2. पठार (मेज समान समतल)', 175, '#854d0e', '#ca8a04')
    b += pill(585, 134, '3. मैदान (&lt;=200m समतल)', 175, '#15803d', '#16a34a')
    b += pill(360, 212, 'आंतरिक व बाह्य (अपरदन + निक्षेपण) प्रक्रियाएँ', 295, '#1d4ed8', '#2563eb', 11)
    save('hero', 720, 230, b, defs)

    # Diagram 1: 3 Types of Mountains
    b2 = '<rect x="8" y="8" width="664" height="194" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    mts = [
        (120, '1. वलित पर्वत', 'हिमालय, आल्प्स, अरावली (सबसे पुरानी)', '#b45309', '#fff7ed'),
        (340, '2. भ्रंशोत्थ पर्वत', 'राईन घाटी व वॉसजेस (यूरोप)', '#1d4ed8', '#eff6ff'),
        (560, '3. ज्वालामुखी पर्वत', 'माउंट किलिमंजारो व फ्यूजियामा', '#dc2626', '#fef2f2'),
    ]
    for cx, hd, sub, col, bg in mts:
        b2 += f'<rect x="{cx - 98}" y="28" width="196" height="154" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<polygon points="{cx-44},118 {cx},66 {cx+44},118" fill="{col}" opacity="0.28"/>'
        b2 += f'<text x="{cx}" y="54" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="150" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('mountain_types', 680, 210, b2, '')

    save('fold_mountain', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="18,92 50,34 82,92" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
         '<polygon points="48,92 78,42 104,92" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
         '<polygon points="41,50 50,34 59,50" fill="#ffffff"/>', '')
    save('volcano_mt', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="20,96 48,46 72,46 100,96" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
         '<path d="M52 46 Q60 22 72 30 Q62 12 46 28 Z" fill="#ef4444"/>', '')
    save('plateau_table', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="16,92 32,48 88,48 104,92" fill="#eab308" stroke="#854d0e" stroke-width="2.5"/>', '')
    save('river_plain', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="18" y="60" width="84" height="36" rx="6" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
         '<path d="M30 60 Q70 76 50 96" fill="none" stroke="#3b82f6" stroke-width="8" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
