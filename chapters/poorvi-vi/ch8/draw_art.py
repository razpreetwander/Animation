#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 8 (What a Bird Thought)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch8_bg', '#e0f2fe', '#fefce8', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch8_bg)"/>'
    # Expanding worlds: Egg -> Nest -> Leaf Tree -> Blue Sky
    b += '<ellipse cx="130" cy="148" rx="22" ry="28" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/>'
    b += '<ellipse cx="290" cy="152" rx="34" ry="16" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
    b += '<circle cx="440" cy="126" r="36" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
    b += '<path d="M560 96 Q586 78 600 96 Q614 78 640 96" fill="none" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>'
    for bx, t, col in [(124, '1-2. Blue Shell &amp; Straw Nest', '#b45309'), (360, '3. World of Green Leaves', '#15803d'), (596, '4. Boundless Open Sky', '#0284c7')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    worlds = [
        (95, '1. Pale Blue Shell', 'Round &amp; small world', '#0284c7'),
        (250, '2. Cozy Straw Nest', 'Guarded by mother bird', '#d97706'),
        (405, '3. Leafy Tree World', 'Leaves seem like the whole world', '#15803d'),
        (560, '4. Wide Blue Sky', 'Real world has no walls', '#6d28d9'),
    ]
    for i, (cx, t, sub, col) in enumerate(worlds):
        b2 += f'<rect x="{cx-68}" y="28" width="136" height="130" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="68" font-size="12" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 19:
            b2 += f'<text x="{cx}" y="108" font-size="10" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10" fill="#1e293b" text-anchor="middle">{_l2}</text>'
    save('bird_worlds', 660, 186, b2, '')

    save('pale_shell', 120, 120,
         '<ellipse cx="60" cy="108" rx="30" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="58" rx="26" ry="34" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/>', '')
    save('straw_nest', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M22 60 H98 C94 88 78 96 60 96 C42 96 26 88 22 60 Z" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>', '')
    save('leafy_branch', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="20" y1="76" x2="96" y2="54" stroke="#78350f" stroke-width="5"/>'
         '<circle cx="48" cy="50" r="16" fill="#22c55e"/><circle cx="76" cy="44" r="14" fill="#4ade80"/>', '')
    save('open_sky', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M26 70 Q34 40 60 46 Q84 30 96 54 Q106 66 94 78 H34 Z" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
         '<path d="M46 40 Q56 28 60 40 Q64 28 74 40" fill="none" stroke="#1e293b" stroke-width="3"/>', '')


if __name__ == '__main__':
    build()
