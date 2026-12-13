#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 11 (Chetak Ki Veerta)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch11_bg', '#fff1f2', '#fef3c7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch11_bg)"/>'
    # Aravalli ridges & wide stream below leaping white horse
    b += '<polygon points="0,230 140,142 290,230" fill="#d97706" opacity="0.45"/>'
    b += '<polygon points="430,230 580,146 720,230" fill="#d97706" opacity="0.45"/>'
    b += '<rect x="270" y="182" width="180" height="48" fill="#38bdf8"/>'
    # Speed lines & leaping steed
    b += '<line x1="160" y1="112" x2="260" y2="112" stroke="#dc2626" stroke-width="3" stroke-dasharray="10 6"/>'
    b += '<line x1="180" y1="128" x2="260" y2="128" stroke="#ea580c" stroke-width="3" stroke-dasharray="10 6"/>'
    b += '<path d="M294 134 L344 92 L404 74 L436 86 L418 112 L462 126 L444 152 L404 128 L338 142 L298 158 Z" fill="#ffffff" stroke="#1e3a8a" stroke-width="2.5" stroke-linejoin="round"/>'
    for bx, t, col in [(155, 'राणा प्रताप की तलवार', '#dc2626'), (360, 'पवन-वेगी चेतक घोड़ा', '#1d4ed8'), (565, 'हल्दीघाटी व नाला पार', '#b45309')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fff1f2" stroke="#fda4af" stroke-width="2"/>'
    traits = [
        (114, 'विद्युत-वेग', 'हवा के समान तीव्र और अचानक प्रहार', '#dc2626', '#ffffff'),
        (330, 'निर्भीक कौशल', 'इशारों पर बिना चाबुक-लगाम मुड़ना', '#2563eb', '#eff6ff'),
        (546, 'स्वामिभक्ति', 'प्रताप की रक्षा में प्राण त्यागना', '#b45309', '#fffbeb'),
    ]
    for cx, t, sub, col, bg in traits:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('chetak_valour', 660, 186, b2, '')

    save('chetak_leap', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M26 78 L48 44 L76 30 L92 38 L82 54 L94 74 L76 82 L64 68 L42 84 Z" fill="#ffffff" stroke="#1e3a8a" stroke-width="2.5"/>', '')
    save('pratap_shield', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M30 26 H90 V58 C90 80 60 96 60 96 C60 96 30 80 30 58 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<circle cx="60" cy="54" r="14" fill="#fbbf24"/>', '')
    save('haldighati_hills', 120, 120,
         '<ellipse cx="60" cy="108" rx="36" ry="5" fill="#00000018"/>'
         '<polygon points="18,92 48,34 78,92" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<polygon points="48,92 78,44 104,92" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>', '')
    save('swift_wind', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M20 44 H76 a10 10 0 1 0 -10 -10 M20 62 H88 a10 10 0 1 1 -10 10 M26 80 H64" fill="none" stroke="#0284c7" stroke-width="4.5" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
