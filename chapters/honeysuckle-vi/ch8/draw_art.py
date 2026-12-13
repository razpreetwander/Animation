#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Honeysuckle Ch 8 (A Game of Chance)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 12) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # hero: Eid Fair & Lucky Shop Trick
    defs = lg('hs_ch8_hero_sky', '#fff0f6', '#fff9db') + lg('hs_ch8_hero_tent', '#ff6b6b', '#c92a2a')
    b = '<rect width="720" height="230" fill="url(#hs_ch8_hero_sky)"/>'
    b += '<rect x="0" y="182" width="720" height="48" fill="#ffe8cc"/>'
    # Ferris wheel on left
    b += '<circle cx="118" cy="108" r="56" fill="none" stroke="#339af0" stroke-width="4"/>'
    b += '<circle cx="118" cy="108" r="10" fill="#1864ab"/>'
    b += '<line x1="88" y1="184" x2="118" y2="108" stroke="#495057" stroke-width="4"/><line x1="148" y1="184" x2="118" y2="108" stroke="#495057" stroke-width="4"/>'
    # Lucky Shop Stall center-right
    b += '<polygon points="280,82 540,82 515,44 305,44" fill="url(#hs_ch8_hero_tent)" stroke="#a61e1e" stroke-width="2.5"/>'
    b += '<rect x="295" y="82" width="230" height="100" fill="#fff3bf" stroke="#b07a00" stroke-width="2.5"/>'
    b += '<rect x="295" y="138" width="230" height="44" fill="#d9a066" stroke="#8d5524" stroke-width="2"/>'
    b += pill(410, 62, 'THE LUCKY SHOP (50 PAISE)', 210, '#c92a2a', '#c92a2a', 12)
    b += pill(120, 32, 'Festive Eid Fair', 136, '#1864ab', '#1864ab', 12)
    b += pill(625, 118, 'Hidden Trick', 124, '#7048e8', '#7048e8', 12)
    save('hero', 720, 230, b, defs)

    # Diagram: How the Lucky Shop Trick Worked
    b2 = '<rect x="8" y="8" width="664" height="190" rx="14" fill="#fef2f2" stroke="#fca5a5" stroke-width="2"/>'
    boxes = [
        (120, 'Accomplices Win', 'Old man &amp; boy in cahoots', '#b45309', '#fff7ed'),
        (340, 'Rasheed Tempted', 'Plays repeatedly &amp; loses all', '#dc2626', '#fee2e2'),
        (560, 'Uncle\'s Lesson', 'Stay cautious of cunning tricks', '#15803d', '#dcfce7'),
    ]
    for i, (bx, hd, sub, col, bg) in enumerate(boxes):
        b2 += f'<rect x="{bx - 96}" y="42" width="192" height="122" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{bx}" y="78" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{bx}" y="116" font-size="12.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{bx + 98}" y1="103" x2="{bx + 122}" y2="103" stroke="#64748b" stroke-width="3"/>'
    save('lucky_shop_trick', 680, 206, b2, '')

    save('fair_stall', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="22,44 98,44 88,24 32,24" fill="#ff6b6b" stroke="#c92a2a" stroke-width="2"/>'
         '<rect x="28" y="44" width="64" height="60" fill="#fff9db" stroke="#8d5524" stroke-width="2.5"/>'
         '<rect x="28" y="76" width="64" height="28" fill="#d9a066"/>', '')
    save('clock_prize', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="34" fill="#fff9db" stroke="#d97706" stroke-width="4"/>'
         '<line x1="60" y1="58" x2="60" y2="36" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>'
         '<line x1="60" y1="58" x2="78" y2="58" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>', '')
    save('coins_lost', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="46" cy="70" r="18" fill="#ffd43b" stroke="#b07a00" stroke-width="2.5"/>'
         '<circle cx="72" cy="52" r="18" fill="#fcc419" stroke="#b07a00" stroke-width="2.5"/>', '')
    save('umbrella_gift', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M22 62 a38 38 0 0 1 76 0z" fill="#339af0" stroke="#1864ab" stroke-width="2.5"/>'
         '<path d="M60 62 v34 a7 7 0 0 0 14 0" fill="none" stroke="#8d5524" stroke-width="4" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
