#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 6 (Meri Maa - Ram Prasad Bismil)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch6_bg', '#fff7ed', '#fef2f2', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch6_bg)"/>'
    # Open book + freedom lamp + tricolor accent bands
    b += '<rect x="110" y="180" width="500" height="10" rx="5" fill="#16a34a"/>'
    b += '<rect x="110" y="168" width="500" height="10" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>'
    b += '<rect x="110" y="156" width="500" height="10" rx="5" fill="#ea580c"/>'
    b += '<rect x="270" y="74" width="180" height="70" rx="8" fill="#ffffff" stroke="#b45309" stroke-width="2.5"/>'
    b += '<line x1="360" y1="74" x2="360" y2="144" stroke="#b45309" stroke-width="2"/>'
    b += '<path d="M180 124 C180 100 205 90 198 70 C212 84 218 106 200 124 Z" fill="#f59e0b"/>'
    for bx, t, col in [(155, 'शाहजहाँपुर व शिक्षा की नींव', '#ea580c'), (360, 'रामप्रसाद बिस्मिल की माँ', '#dc2626'), (565, 'सत्य, साहस व देशभक्ति', '#15803d')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fff7ed" stroke="#fdba74" stroke-width="2"/>'
    steps = [
        (114, '1. शिक्षा व अनुशासन', '11 वर्ष उम्र में विवाह के बाद अक्षर-ज्ञान', '#ea580c', '#ffffff'),
        (330, '2. चरित्र निर्माण', 'बुरी संगत से बचाया व सत्य सिखाया', '#2563eb', '#eff6ff'),
        (546, '3. देशभक्ति का बल', 'फांसी के मार्ग पर भी अडिग आशीर्वाद', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(steps):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#9a3412" stroke-width="3"/>'
    save('mother_guidance', 660, 186, b2, '')

    save('freedom_pen', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="36,84 48,40 82,24 72,62" fill="#f59e0b" stroke="#92400e" stroke-width="2.5"/>'
         '<line x1="36" y1="84" x2="26" y2="96" stroke="#1e293b" stroke-width="4" stroke-linecap="round"/>', '')
    save('prison_lamp', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<rect x="42" y="76" width="36" height="18" rx="6" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<path d="M60 32 C74 52 72 68 60 76 C48 68 46 52 60 32 Z" fill="#fde047" stroke="#ea580c" stroke-width="2"/>', '')
    save('mother_blessing', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#fed7aa"/><path d="M36 98 l6 -44 h36 l6 44Z" fill="#ec4899" stroke="#831843" stroke-width="2"/>', '')
    save('courage_heart', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<polygon points="60,22 92,38 86,78 60,96 34,78 28,38" fill="#ea580c" stroke="#9a3412" stroke-width="2.5"/>'
         '<circle cx="60" cy="56" r="12" fill="#ffffff"/>', '')


if __name__ == '__main__':
    build()
