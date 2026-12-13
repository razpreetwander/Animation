#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 1: A House, A Home."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp1_'


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{P}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{P}{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 0, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    pw = w if w > 0 else max(86, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.2" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def person(cx: float, cy: float, shirt: str, skin: str = '#f6c39b',
           hair: str = '#3b2414', scale: float = 1.0, dress: bool = False) -> str:
    s = scale
    g = f'<g transform="translate({cx},{cy}) scale({s})">'
    if dress:
        g += f'<path d="M-13 14 L13 14 L17 44 L-17 44 Z" fill="{shirt}" stroke="#1e293b" stroke-width="2"/>'
    else:
        g += f'<rect x="-12" y="13" width="24" height="28" rx="7" fill="{shirt}" stroke="#1e293b" stroke-width="2"/>'
    g += (
        f'<circle cx="0" cy="-2" r="12" fill="{skin}" stroke="#1e293b" stroke-width="2"/>'
        f'<path d="M-12 -4 Q-10 -17 0 -17 Q10 -17 12 -4 Q5 -10 0 -9 Q-5 -10 -12 -4 Z" fill="{hair}"/>'
        f'<circle cx="-4" cy="-2" r="1.5" fill="#1e293b"/><circle cx="4" cy="-2" r="1.5" fill="#1e293b"/>'
        f'<path d="M-4 3 Q0 7 4 3" fill="none" stroke="#1e293b" stroke-width="1.6" stroke-linecap="round"/>'
    )
    g += '</g>'
    return g


def build_hero() -> None:
    defs = (
        lgrad('hero_sky_l', '#dbeafe', '#93c5fd')
        + lgrad('hero_sky_r', '#fff1f2', '#fecdd3')
        + lgrad('hero_roof', '#dc2626', '#991b1b')
        + lgrad('hero_wall', '#fef3c7', '#fde68a')
        + rgrad('hero_glow', '#fff9db', '#ffe06600')
    )
    b = f'<rect x="0" y="0" width="360" height="230" fill="url(#{P}hero_sky_l)"/>'
    b += f'<rect x="360" y="0" width="360" height="230" fill="url(#{P}hero_sky_r)"/>'
    b += '<line x1="360" y1="12" x2="360" y2="218" stroke="#ffffff" stroke-width="3" stroke-dasharray="6 4"/>'

    # Ground lawns
    b += '<path d="M0 176 Q180 162 360 176 V230 H0 Z" fill="#40c057"/>'
    b += '<path d="M360 176 Q540 164 720 176 V230 H360 Z" fill="#fbcfe8"/>'

    # Left: Brick & Stone House
    b += '<circle cx="62" cy="48" r="22" fill="#ffd43b"/>'
    b += '<path d="M120 34 q14 -12 28 0 q12 -8 22 4 q-6 12 -50 8 z" fill="#ffffff" opacity="0.88"/>'
    # Chimney + smoke puffs
    b += '<rect x="228" y="42" width="24" height="44" rx="3" fill="#9a3412" stroke="#451a03" stroke-width="2"/>'
    b += '<circle cx="240" cy="29" r="7" fill="#e2e8f0" opacity="0.8"/><circle cx="251" cy="19" r="9" fill="#f1f5f9" opacity="0.7"/>'
    # House body + roof + eaves
    b += f'<rect x="108" y="96" width="160" height="92" rx="4" fill="url(#{P}hero_wall)" stroke="#92400e" stroke-width="2.5"/>'
    # Brick texture lines
    for ry in (114, 134, 154):
        b += f'<line x1="112" y1="{ry}" x2="264" y2="{ry}" stroke="#d97706" stroke-width="1.2" opacity="0.45"/>'
    b += f'<polygon points="92,98 188,42 284,98" fill="url(#{P}hero_roof)" stroke="#7f1d1d" stroke-width="2.5"/>'
    # Door + windows + tile steps
    b += '<rect x="171" y="132" width="34" height="56" rx="4" fill="#7c2d12" stroke="#451a03" stroke-width="2"/>'
    b += '<circle cx="198" cy="160" r="2.8" fill="#fbbf24"/>'
    for wx in (122, 224):
        b += f'<rect x="{wx}" y="118" width="32" height="32" rx="4" fill="#bae6fd" stroke="#78350f" stroke-width="2.2"/>'
        b += f'<line x1="{wx+16}" y1="118" x2="{wx+16}" y2="150" stroke="#78350f" stroke-width="1.8"/>'
        b += f'<line x1="{wx}" y1="134" x2="{wx+32}" y2="134" stroke="#78350f" stroke-width="1.8"/>'
    b += '<rect x="156" y="186" width="64" height="12" rx="3" fill="#cbd5e1" stroke="#64748b" stroke-width="1.5"/>'
    b += pill(188, 212, 'A HOUSE : Brick & Stone', 190, '#b85c00', '#b85c00', '#fff7ed', 12)

    # Right: Warm Loving Home with Family & Heart
    b += f'<circle cx="540" cy="116" r="95" fill="url(#{P}hero_glow)"/>'
    b += '<path d="M412 104 L540 44 L668 104 V188 H412 Z" fill="#fff1f2" stroke="#be123c" stroke-width="2.5" opacity="0.92"/>'
    b += '<path d="M540 62 C532 50 515 53 515 67 C515 80 540 94 540 94 C540 94 565 80 565 67 C565 53 548 50 540 62 Z" fill="#e11d48"/>'
    # Family of 4 holding hands inside
    b += person(472, 134, '#2563eb', '#f6c39b', '#1e293b', 0.92)
    b += person(516, 138, '#ec4899', '#f6c39b', '#451a03', 0.88, dress=True)
    b += person(562, 146, '#16a34a', '#f6c39b', '#1e293b', 0.72)
    b += person(602, 148, '#f59e0b', '#f6c39b', '#451a03', 0.70, dress=True)
    b += '<path d="M484 152 Q495 160 504 152 M528 156 Q540 163 552 156 M572 162 Q583 168 594 162" stroke="#e11d48" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    b += pill(540, 212, 'A HOME : Love & Family', 190, '#b4232c', '#b4232c', '#fff0f3', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # House vs Home Comparison Diagram
    defs = (
        lgrad('hvh_l', '#fff7ed', '#ffedd5')
        + lgrad('hvh_r', '#fff1f2', '#ffe4e6')
        + lgrad('hvh_roof', '#ea580c', '#9a3412')
    )
    b = f'<rect x="8" y="8" width="306" height="214" rx="14" fill="url(#{P}hvh_l)" stroke="#ea580c" stroke-width="2.2"/>'
    b += f'<rect x="326" y="8" width="306" height="214" rx="14" fill="url(#{P}hvh_r)" stroke="#e11d48" stroke-width="2.2"/>'

    # Left: House structure + leader lines
    b += pill(161, 32, 'A HOUSE (Physical)', 170, '#9a3412', '#ea580c', '#ffffff', 13)
    b += '<rect x="115" y="106" width="94" height="72" rx="4" fill="#fde68a" stroke="#92400e" stroke-width="2.2"/>'
    b += f'<polygon points="103,108 162,72 221,108" fill="url(#{P}hvh_roof)" stroke="#7c2d12" stroke-width="2"/>'
    b += '<rect x="184" y="66" width="14" height="28" fill="#7c2d12"/>'
    b += '<rect x="148" y="138" width="24" height="40" rx="3" fill="#78350f"/>'
    b += '<rect x="122" y="120" width="20" height="20" rx="3" fill="#bae6fd" stroke="#78350f" stroke-width="1.6"/>'
    b += '<rect x="180" y="120" width="20" height="20" rx="3" fill="#bae6fd" stroke="#78350f" stroke-width="1.6"/>'
    b += '<rect x="82" y="178" width="160" height="10" rx="4" fill="#86efac" stroke="#16a34a" stroke-width="1.5"/>'

    b += leader(191, 70, 250, 66, '#9a3412')
    b += pill(258, 66, 'Chimney', 84, '#9a3412', '#ea580c', '#ffffff', 11)
    b += leader(115, 114, 62, 86, '#9a3412')
    b += pill(62, 86, 'Eaves & Roof', 98, '#9a3412', '#ea580c', '#ffffff', 11)
    b += leader(122, 130, 56, 138, '#9a3412')
    b += pill(56, 138, 'Windows', 82, '#9a3412', '#ea580c', '#ffffff', 11)
    b += leader(206, 152, 260, 138, '#9a3412')
    b += pill(260, 138, 'Stucco Walls', 96, '#9a3412', '#ea580c', '#ffffff', 11)
    b += leader(160, 174, 245, 198, '#15803d')
    b += pill(245, 200, 'Tile Floor & Yard', 120, '#15803d', '#16a34a', '#ffffff', 11)

    # Right: Home emotional core
    b += pill(479, 32, 'A HOME (Emotional)', 170, '#9f1239', '#e11d48', '#ffffff', 13)
    b += '<path d="M479 74 C462 52 426 60 426 88 C426 116 479 144 479 144 C479 144 532 116 532 88 C532 60 496 52 479 74 Z" fill="#fda4af" stroke="#e11d48" stroke-width="2.5"/>'
    b += '<text x="479" y="102" font-size="13" font-weight="700" fill="#881337" text-anchor="middle">FAMILY</text>'
    b += pill(392, 166, 'Love & Care', 102, '#9f1239', '#e11d48', '#ffffff', 11)
    b += pill(566, 166, 'Kindness', 96, '#9f1239', '#e11d48', '#ffffff', 11)
    b += pill(479, 200, 'Unselfish Sharing in Actions', 214, '#6b3fa0', '#6b3fa0', '#ffffff', 11)
    b += leader(446, 128, 392, 153, '#e11d48')
    b += leader(512, 128, 566, 153, '#e11d48')
    b += leader(479, 144, 479, 187, '#6b3fa0')
    save('house_vs_home', 640, 230, b, defs)


def build_icons() -> None:
    # 1. brick_stone
    save('brick_stone', 120, 120,
         shadow() + '<rect x="22" y="58" width="44" height="22" rx="4" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<rect x="52" y="38" width="44" height="22" rx="4" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<path d="M36 90 Q46 70 72 74 Q94 78 90 94 Q62 98 36 90 Z" fill="#94a3b8" stroke="#475569" stroke-width="2.5"/>')

    # 2. hard_wood
    save('hard_wood', 120, 120,
         shadow() + '<path d="M22 46 L86 34 L98 54 L34 68 Z" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M22 46 L34 68 L34 86 L22 64 Z" fill="#92400e" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M34 68 L98 54 L98 72 L34 86 Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="28" cy="66" rx="5" ry="9" fill="#fde68a" stroke="#78350f" stroke-width="1.5"/>')

    # 3. window
    save('window', 120, 120,
         shadow() + '<rect x="24" y="24" width="72" height="72" rx="6" fill="#78350f" stroke="#451a03" stroke-width="3"/>'
         '<rect x="32" y="32" width="56" height="56" rx="3" fill="#bae6fd"/>'
         '<circle cx="72" cy="46" r="8" fill="#fde047"/>'
         '<path d="M32 76 Q52 62 88 74 V88 H32 Z" fill="#4ade80"/>'
         '<line x1="60" y1="32" x2="60" y2="88" stroke="#78350f" stroke-width="4"/>'
         '<line x1="32" y1="60" x2="88" y2="60" stroke="#78350f" stroke-width="4"/>')

    # 4. chimney_roof
    save('chimney_roof', 120, 120,
         shadow() + '<rect x="70" y="24" width="18" height="36" rx="2" fill="#9a3412" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="80" cy="14" r="5" fill="#cbd5e1"/>'
         '<polygon points="16,74 60,38 104,74" fill="#dc2626" stroke="#7f1d1d" stroke-width="3"/>'
         '<rect x="28" y="74" width="64" height="22" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>')

    # 5. tile_floor
    save('tile_floor', 120, 120,
         shadow() + '<polygon points="16,78 60,54 104,78 60,100" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         '<polygon points="38,66 60,54 82,66 60,78" fill="#fb923c" stroke="#9a3412" stroke-width="1.8"/>'
         '<polygon points="16,78 38,66 60,78 38,90" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>'
         '<polygon points="60,78 82,66 104,78 82,90" fill="#fdba74" stroke="#9a3412" stroke-width="1.8"/>')

    # 6. door
    save('door', 120, 120,
         shadow() + '<rect x="34" y="20" width="52" height="78" rx="4" fill="#92400e" stroke="#451a03" stroke-width="3"/>'
         '<rect x="42" y="28" width="36" height="26" rx="2" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
         '<rect x="42" y="60" width="36" height="28" rx="2" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
         '<circle cx="76" cy="58" r="4" fill="#fbbf24" stroke="#78350f" stroke-width="1.5"/>')

    # 7. family
    save('family', 120, 120,
         shadow() + person(34, 58, '#2563eb', '#f6c39b', '#1e293b', 0.72)
         + person(86, 58, '#ec4899', '#f6c39b', '#451a03', 0.70, True)
         + person(60, 68, '#16a34a', '#f6c39b', '#1e293b', 0.56))

    # 8. love_care
    save('love_care', 120, 120,
         shadow() + f'<path d="M60 40 C48 22 24 28 24 50 C24 72 60 94 60 94 C60 94 96 72 96 50 C96 28 72 22 60 40 Z" '
         f'fill="url(#{P}lg_lc)" stroke="#9f1239" stroke-width="3"/>',
         lgrad('lg_lc', '#fb7185', '#e11d48'))

    # 9. sharing
    save('sharing', 120, 120,
         shadow() + '<rect x="26" y="48" width="34" height="36" rx="5" fill="#fb923c" stroke="#9a3412" stroke-width="2.5"/>'
         '<rect x="60" y="48" width="34" height="36" rx="5" fill="#4ade80" stroke="#166534" stroke-width="2.5"/>'
         '<path d="M40 34 Q60 18 80 34" fill="none" stroke="#2563eb" stroke-width="3.5" stroke-linecap="round"/>'
         '<polygon points="82,36 74,38 79,28" fill="#2563eb"/>')

    # 10. kindness
    save('kindness', 120, 120,
         shadow() + '<path d="M22 72 Q42 54 60 66 Q78 54 98 72 Q76 92 60 88 Q44 92 22 72 Z" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
         '<path d="M60 32 C53 22 39 26 39 38 C39 50 60 62 60 62 C60 62 81 50 81 38 C81 26 67 22 60 32 Z" fill="#f43f5e" stroke="#9f1239" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
