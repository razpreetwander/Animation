#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 3 (Pahli Boond)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch3_sky', '#e0f2fe', '#bbf7d0', 0, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch3_sky)"/>'
    b += '<path d="M0 172 Q360 150 720 172 V230 H0 Z" fill="#4ade80"/>'
    # Rain clouds & raindrops
    b += '<path d="M120 90 Q148 52 190 66 Q226 42 260 72 Q292 76 276 102 H126 Z" fill="#64748b" stroke="#334155" stroke-width="2.2"/>'
    b += '<path d="M440 84 Q468 48 510 62 Q546 40 580 68 Q610 72 596 98 H446 Z" fill="#475569" stroke="#1e293b" stroke-width="2.2"/>'
    for rx in (160, 210, 250, 480, 520, 560):
        b += f'<path d="M{rx} 114 Q{rx-7} 130 {rx} 136 Q{rx+7} 130 {rx} 114 Z" fill="#0284c7"/>'
    # Hero sprouts
    for sx in (220, 360, 500):
        b += f'<line x1="{sx}" y1="176" x2="{sx}" y2="146" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
        b += f'<ellipse cx="{sx-10}" cy="150" rx="10" ry="5" fill="#22c55e" transform="rotate(-25 {sx-10} 150)"/>'
        b += f'<ellipse cx="{sx+10}" cy="150" rx="10" ry="5" fill="#22c55e" transform="rotate(25 {sx+10} 150)"/>'
    for bx, t, col in [(160, 'प्यासी धरती का इंतजार', '#b45309'), (360, 'पावस की पहली बूँद', '#0284c7'), (560, 'हरियाली व नया जीवन', '#15803d')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="12" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    stages = [
        (114, '1. सूखी धरती', 'गर्मी से तपती मिट्टी और बीज', '#d97706', '#fffbeb'),
        (330, '2. पहली बूँद', 'काले बादल व बिजली की चमक', '#0284c7', '#ffffff'),
        (546, '3. नवजीवन व हर्ष', 'अंकुर, हरियाली और सोंधी सुगंध', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(stages):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="11.2" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#0369a1" stroke-width="3"/>'
    save('rain_renewal', 660, 186, b2, '')

    save('first_raindrop', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<path d="M60 22 C86 58 88 86 60 94 C32 86 34 58 60 22 Z" fill="#38bdf8" stroke="#0284c7" stroke-width="2.5"/>'
         '<ellipse cx="50" cy="64" rx="4" ry="10" fill="#ffffffaa" transform="rotate(-12 50 64)"/>', '')
    save('dark_cloud', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M24 68 Q34 38 60 44 Q84 30 96 54 Q108 66 94 78 H32 Q18 78 24 68 Z" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<polygon points="62,64 52,82 64,82 54,98 74,76 62,76" fill="#facc15"/>', '')
    save('green_sprout', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M36 92 Q60 80 84 92 Z" fill="#92400e"/>'
         '<line x1="60" y1="86" x2="60" y2="42" stroke="#15803d" stroke-width="4"/>'
         '<ellipse cx="44" cy="48" rx="16" ry="8" fill="#22c55e" transform="rotate(-30 44 48)"/>'
         '<ellipse cx="76" cy="48" rx="16" ry="8" fill="#4ade80" transform="rotate(30 76 48)"/>', '')
    save('earth_smile', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="32" fill="#38bdf8" stroke="#0284c7" stroke-width="2.5"/>'
         '<path d="M40 44 q18 -10 34 6 q-8 22 -28 24 Z" fill="#22c55e"/>'
         '<path d="M50 64 q10 8 20 0" stroke="#0f172a" stroke-width="2.5" fill="none"/>', '')


if __name__ == '__main__':
    build()
