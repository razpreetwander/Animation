#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Honeysuckle Ch 9 (Desert Animals)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#d97706', size: int = 12) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # hero: Golden Desert Dunes, Sun, Cactus & Camel Silhouette
    defs = lg('hs_ch9_hero_sky', '#fff3bf', '#ffd8a8') + lg('hs_ch9_hero_dune', '#f59f00', '#d97706')
    b = '<rect width="720" height="230" fill="url(#hs_ch9_hero_sky)"/>'
    b += '<circle cx="600" cy="58" r="34" fill="#fab005"/>'
    b += '<path d="M0 165 Q180 110 380 158 T720 138 V230 H0Z" fill="#ffd8a8"/>'
    b += '<path d="M0 185 Q220 150 480 185 T720 172 V230 H0Z" fill="url(#hs_ch9_hero_dune)"/>'
    # Cactus on left
    b += '<rect x="112" y="96" width="22" height="86" rx="11" fill="#2f9e44" stroke="#1b4332" stroke-width="2"/>'
    b += '<path d="M112 135 h-16 a8 8 0 0 1 -8 -8 v-18" fill="none" stroke="#2f9e44" stroke-width="12" stroke-linecap="round"/>'
    b += '<path d="M134 122 h16 a8 8 0 0 0 8 -8 v-16" fill="none" stroke="#2f9e44" stroke-width="12" stroke-linecap="round"/>'
    # Bactrian-style camel silhouette center
    b += '<path d="M295 154 c0 -24 22 -36 38 -20 c16 -24 38 -14 48 4 c12 0 22 -24 26 -38 c4 -10 16 -10 18 -2 c2 6 -6 10 -10 14 c-2 18 -8 38 -22 44 v26 h-12 v-22 h-48 v22 h-12 v-22 h-18 z" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
    b += pill(136, 48, 'Darkling Beetle · Gerbil', 176, '#b45309', '#d97706', 12)
    b += pill(360, 40, 'Desert Survival Adaptations', 210, '#c92a2a', '#c92a2a', 12)
    b += pill(555, 134, '10 Months Without Water', 190, '#1864ab', '#1864ab', 12)
    save('hero', 720, 230, b, defs)

    # Diagram: Desert Adaptations
    b2 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    cards = [
        (170, 68, 'Gerbils', 'Stay cool in underground burrows', '#d97706', '#fff7ed'),
        (510, 68, 'Darkling Beetles', 'Catch mist drops on raised legs', '#1d4ed8', '#eff6ff'),
        (170, 168, 'Mongooses', 'Hunt in groups &amp; dodge snakes', '#15803d', '#f0fdf4'),
        (510, 168, 'Camels (1 &amp; 2 Humps)', 'Fat humps + 30 gal in 10 mins', '#b91c1c', '#fef2f2'),
    ]
    for cx, cy, ttl, sub, col, bg in cards:
        b2 += f'<rect x="{cx - 144}" y="{cy - 36}" width="288" height="72" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        b2 += f'<text x="{cx}" y="{cy - 6}" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{ttl}</text>'
        b2 += f'<text x="{cx}" y="{cy + 18}" font-size="12.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('desert_adaptations', 680, 240, b2, '')

    # Icons
    save('gerbil_burrow', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M18 82 q42 -24 84 0z" fill="#e9c46a" stroke="#b07a00" stroke-width="2"/>'
         '<ellipse cx="60" cy="84" rx="18" ry="12" fill="#495057"/>'
         '<circle cx="60" cy="60" r="14" fill="#d9a066" stroke="#8d5524" stroke-width="2"/>'
         '<circle cx="54" cy="48" r="5" fill="#d9a066"/><circle cx="66" cy="48" r="5" fill="#d9a066"/>', '')
    save('beetle_dew', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="64" rx="22" ry="28" fill="#343a40" stroke="#1e293b" stroke-width="2.5"/>'
         '<path d="M40 50 l-14 -14 M80 50 l14 -14 M38 68 l-14 -6 M82 68 l14 -6" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>'
         '<circle cx="24" cy="30" r="5" fill="#4dabf7"/><circle cx="96" cy="30" r="5" fill="#4dabf7"/>', '')
    save('rattlesnake', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M28 84 c14 -24 50 -24 60 0 c6 12 -46 16 -52 0 c-6 -14 34 -34 42 -48" fill="none" stroke="#2f9e44" stroke-width="10" stroke-linecap="round"/>'
         '<circle cx="80" cy="34" r="9" fill="#40c057" stroke="#1b4332" stroke-width="2"/>', '')
    save('mongoose', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="62" cy="70" rx="28" ry="14" fill="#c98a4b" stroke="#7c4a1d" stroke-width="2"/>'
         '<path d="M22 68 q16 -12 22 4" fill="none" stroke="#c98a4b" stroke-width="8" stroke-linecap="round"/>'
         '<circle cx="88" cy="54" r="12" fill="#c98a4b" stroke="#7c4a1d" stroke-width="2"/>', '')
    save('camel_hump', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M26 78 c4 -26 24 -36 34 -18 c10 -18 28 -10 30 16 v22 h-10 v-18 h-44 v18 h-10z" fill="#e67700" stroke="#92400e" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
