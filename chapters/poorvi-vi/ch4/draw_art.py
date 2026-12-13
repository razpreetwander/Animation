#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Poorvi Ch 4 (The Unlikely Best Friends)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('pv_ch4_bg', '#fefce8', '#fdf2f8', 1, 1)
    b = '<rect width="720" height="230" fill="url(#pv_ch4_bg)"/>'
    b += '<rect x="0" y="172" width="720" height="58" fill="#fde68a"/>'
    # Gajaraj elephant left + Buntee dog right + shared bowl
    b += '<rect x="200" y="96" width="94" height="62" rx="26" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
    b += '<rect x="210" y="150" width="18" height="26" fill="#64748b"/><rect x="266" y="150" width="18" height="26" fill="#64748b"/>'
    b += '<path d="M292 118 Q316 122 308 152" fill="none" stroke="#64748b" stroke-width="10" stroke-linecap="round"/>'
    # Buntee dog
    b += '<ellipse cx="448" cy="146" rx="26" ry="14" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b += '<circle cx="426" cy="130" r="11" fill="#d97706"/>'
    for bx, t, col in [(124, 'Gajaraj the Elephant', '#475569'), (360, 'Shared Food &amp; True Bond', '#db2777'), (596, 'Buntee the Strayed Dog', '#b45309')]:
        b += f'<rect x="{bx-104}" y="18" width="208" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="10.0" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#fdf2f8" stroke="#fbcfe8" stroke-width="2"/>'
    arc = [
        (114, '1. Shared Comfort', 'Gajaraj feeds hungry Buntee · play together', '#db2777', '#ffffff'),
        (330, '2. Sad Separation', 'Both refuse to eat when parted', '#dc2626', '#fff1f2'),
        (546, '3. Happy Reunion', 'Farmer &amp; mahout reunite true friends', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(arc):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        _u = __import__('html').unescape(sub)
        if len(_u) <= 26:
            b2 += f'<text x="{cx}" y="108" font-size="10.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        else:
            _w = _u.split(' '); _bi = min(range(1, len(_w)), key=lambda _k: abs(len(' '.join(_w[:_k])) - len(' '.join(_w[_k:]))))
            _l1 = __import__('html').escape(' '.join(_w[:_bi])); _l2 = __import__('html').escape(' '.join(_w[_bi:]))
            b2 += f'<text x="{cx}" y="99" font-size="10.5" fill="#1e293b" text-anchor="middle">{_l1}</text>'
            b2 += f'<text x="{cx}" y="117" font-size="10.5" fill="#1e293b" text-anchor="middle">{_l2}</text>'
        if i < 2:
            b2 += f'<line x1="{cx+94}" y1="93" x2="{cx+122}" y2="93" stroke="#9d174d" stroke-width="3"/>'
    save('friendship_bond', 660, 186, b2, '')

    save('elephant_friend', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="42" width="54" height="42" rx="16" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<path d="M80 56 Q96 62 90 82" fill="none" stroke="#64748b" stroke-width="8" stroke-linecap="round"/>', '')
    save('little_dog', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="68" rx="24" ry="14" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<circle cx="42" cy="48" r="12" fill="#d97706" stroke="#78350f" stroke-width="2"/>', '')
    save('food_bowl', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M24 58 H96 L84 86 H36 Z" fill="#ef4444" stroke="#991b1b" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="56" rx="30" ry="9" fill="#fde047"/>', '')
    save('happy_reunion', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M60 90 c-28 -20 -34 -46 -14 -46 c9 0 14 9 14 9 c0 0 5 -9 14 -9 c20 0 14 26 -14 46Z" fill="#ec4899" stroke="#831843" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
