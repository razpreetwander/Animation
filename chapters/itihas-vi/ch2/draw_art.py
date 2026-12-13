#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 2 (Aarambhik Manav Ki Khoj Me)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('itihas_ch2_hero_bg', '#ffedd5', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#itihas_ch2_hero_bg)"/>'
    # Cave + fire + stone tools
    b += '<path d="M40 190 Q140 50 240 190 Z" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
    b += '<ellipse cx="140" cy="190" rx="45" ry="38" fill="#1e293b"/>'
    b += '<path d="M270 185 Q290 130 310 185 Q290 160 270 185 Z" fill="#ef4444"/><path d="M280 185 Q290 150 300 185 Z" fill="#facc15"/>'
    b += '<rect x="355" y="42" width="320" height="44" rx="22" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="515" y="69" font-size="13" font-weight="700" fill="#92400e" text-anchor="middle">आखेटक – खाद्य संग्राहक (20 लाख वर्ष पहले)</text>'
    b += '<rect x="355" y="106" width="320" height="44" rx="22" fill="#ffffff" stroke="#15803d" stroke-width="2"/>'
    b += '<text x="515" y="133" font-size="12" font-weight="700" fill="#15803d" text-anchor="middle">भीमबेटका गुफाएँ · कुरनूल राख · मेहरगढ़ · बुर्जहोम</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    ages = [
        (120, 'पुरापाषाण काल', '20,00,000 – 12,000 वर्ष', '#b45309', '#fef3c7'),
        (340, 'मध्यपाषाण काल', '12,000 – 10,000 (पर्यावरण बदलाव)', '#0284c7', '#e0f2fe'),
        (560, 'नवपाषाण काल', '10,000 साल पहले से शुरुआत', '#15803d', '#dcfce7'),
    ]
    for i, (cx, hd, sub, col, bg) in enumerate(ages):
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="114" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="78" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx + 98}" y1="95" x2="{cx + 122}" y2="95" stroke="#64748b" stroke-width="3"/>'
    save('stone_age_timeline', 680, 190, b2, '')

    save('stone_tool', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="60,22 86,58 72,96 48,96 34,58" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>', '')
    save('cave_fire', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 22 C84 52 88 84 60 98 C32 84 36 52 60 22 Z" fill="#ef4444"/>'
         '<path d="M60 46 C72 64 74 84 60 94 C46 84 48 64 60 46 Z" fill="#facc15"/>', '')


if __name__ == '__main__':
    build()
