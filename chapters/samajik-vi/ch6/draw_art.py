#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 6 (Gaon Ka Prashasan)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('samajik_ch6_hero_bg', '#eff6ff', '#fff7ed', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch6_hero_bg)"/>'
    cards = [
        (135, '1. पुलिस (थानेदार)', 'कानून, शांति व शिकायत जाँच', '#2563eb', '#dbeafe'),
        (360, '2. पटवारी / लेखपाल', 'जमीन नाप (जरीब) व खसरा रिकॉर्ड', '#15803d', '#dcfce7'),
        (585, '3. तहसीलदार', 'निरीक्षण, जाति प्रमाण व जमीन विवाद', '#ea580c', '#ffedd5'),
    ]
    for cx, hd, sub, col, bg in cards:
        b += f'<rect x="{cx - 98}" y="48" width="196" height="128" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b += f'<text x="{cx}" y="94" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b += f'<text x="{cx}" y="132" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    b += '<rect x="190" y="186" width="340" height="28" rx="14" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>'
    b += '<text x="360" y="205" font-size="12" font-weight="700" fill="#6d28d9" text-anchor="middle">हिंदू अधिनियम धारा 2005: बेटा, बेटी व माँ का बराबर हिस्सा</text>'
    save('hero', 720, 230, b, defs)

    save('police_badge', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 22 L92 38 V68 C92 86 60 100 60 100 C60 100 28 86 28 68 V38 Z" fill="#2563eb" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<polygon points="60,40 65,54 80,54 68,62 72,76 60,68 48,76 52,62 40,54 55,54" fill="#facc15"/>', '')
    save('patwari_chain', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="22" y="42" width="76" height="44" rx="6" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<path d="M32 64 h16 M52 64 h16 M72 64 h16" stroke="#b45309" stroke-width="5" stroke-linecap="round"/>', '')
    save('hindu_act_2005', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="26" width="64" height="72" rx="8" fill="#f3e8ff" stroke="#7c3aed" stroke-width="2.5"/>'
         '<text x="60" y="68" font-size="20" font-weight="700" fill="#7c3aed" text-anchor="middle">=</text>', '')


if __name__ == '__main__':
    build()
