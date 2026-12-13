#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 16 (National War Memorial)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch16_bg', '#fff7ed', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch16_bg)"/>'
    # Tricolor ribbons + obelisk &amp; Eternal Flame
    b += '<rect x="80" y="182" width="560" height="10" rx="5" fill="#16a34a"/>'
    b += '<rect x="80" y="170" width="560" height="10" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>'
    b += '<rect x="80" y="158" width="560" height="10" rx="5" fill="#ea580c"/>'
    b += '<polygon points="342,158 352,72 368,72 378,158" fill="#cbd5e1" stroke="#334155" stroke-width="2.5"/>'
    b += '<path d="M360 36 C374 52 372 68 360 72 C348 68 346 52 360 36 Z" fill="#f59e0b"/>'
    for bx, t, col in [(124, 'Built in Jan 2019 (New Delhi)', '#ea580c'), (360, 'Amar Chakra &amp; Eternal Flame', '#dc2626'), (596, 'Tribute to Brave Soldiers', '#15803d')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    chakras = [
        (95, 'Amar Chakra', 'Immortal Eternal Flame', '#dc2626'),
        (250, 'Veerta Chakra', 'Bronze murals of bravery', '#ea580c'),
        (405, 'Tyag Chakra', 'Granite walls of names', '#2563eb'),
        (560, 'Rakshak Chakra', 'Dense trees guarding peace', '#15803d'),
    ]
    for cx, t, sub, col in chakras:
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="68" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 19:
            b2 += f'<text x="{cx}" y="108" font-size="10.2" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10.2" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10.2" fill="#1e293b" text-anchor="middle">{_l2}</text>'
    save('four_chakras', 660, 186, b2, '')

    save('eternal_flame', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<rect x="40" y="76" width="40" height="20" rx="4" fill="#64748b"/>'
         '<path d="M60 26 C78 48 76 68 60 76 C44 68 42 48 60 26 Z" fill="#f59e0b" stroke="#ea580c" stroke-width="2"/>', '')
    save('memorial_arch', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="30" y="28" width="60" height="70" fill="#cbd5e1" stroke="#334155" stroke-width="2.5"/>'
         '<rect x="48" y="54" width="24" height="44" rx="12" fill="#f8fafc" stroke="#334155" stroke-width="2"/>', '')
    save('tricolor_wreath', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="none" stroke="#16a34a" stroke-width="10"/>'
         '<circle cx="60" cy="56" r="18" fill="none" stroke="#ea580c" stroke-width="6"/>', '')
    save('brave_soldier', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="15" fill="#fed7aa"/><rect x="42" y="58" width="36" height="40" rx="8" fill="#15803d"/>', '')


if __name__ == '__main__':
    build()
