#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 2: The Kite."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp2_'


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


def pill(x: float, y: float, text: str, w: float = 0, fg: str = '#1d2330',
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 12) -> str:
    pw = w if w > 0 else max(86, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#1558b0') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.2" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def kite_shape(cx: float, cy: float, angle: float = -22, scale: float = 1.0,
               c1: str = '#ef4444', c2: str = '#facc15', c3: str = '#22c55e', c4: str = '#3b82f6') -> str:
    s = scale
    g = f'<g transform="translate({cx},{cy}) rotate({angle}) scale({s})">'
    # Tail
    g += '<path d="M0 44 Q-16 64 4 82 Q20 98 -4 114" fill="none" stroke="#f97316" stroke-width="3" stroke-linecap="round"/>'
    for bx, by, bc in ((-6, 62, '#facc15'), (6, 86, '#ef4444'), (1, 106, '#3b82f6')):
        g += f'<polygon points="{bx-7},{by-4} {bx+7},{by+4} {bx+7},{by-4} {bx-7},{by+4}" fill="{bc}" stroke="#1e293b" stroke-width="1"/>'
    # 4 diamond quadrants
    g += f'<polygon points="0,-42 -32,0 0,0" fill="{c1}" stroke="#1e293b" stroke-width="2"/>'
    g += f'<polygon points="0,-42 32,0 0,0" fill="{c2}" stroke="#1e293b" stroke-width="2"/>'
    g += f'<polygon points="0,44 -32,0 0,0" fill="{c3}" stroke="#1e293b" stroke-width="2"/>'
    g += f'<polygon points="0,44 32,0 0,0" fill="{c4}" stroke="#1e293b" stroke-width="2"/>'
    g += '<line x1="0" y1="-42" x2="0" y2="44" stroke="#1e293b" stroke-width="2"/>'
    g += '<line x1="-32" y1="0" x2="32" y2="0" stroke="#1e293b" stroke-width="2"/>'
    g += '</g>'
    return g


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#bae6fd', '#38bdf8')
        + lgrad('hero_hill', '#4ade80', '#15803d')
    )
    b = f'<rect width="720" height="230" fill="url(#{P}hero_sky)"/>'
    # Sun + soft clouds
    b += '<circle cx="88" cy="52" r="28" fill="#fde047"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += f'<line x1="{88+math.cos(a)*34:.0f}" y1="{52+math.sin(a)*34:.0f}" x2="{88+math.cos(a)*44:.0f}" y2="{52+math.sin(a)*44:.0f}" stroke="#fef08a" stroke-width="3" stroke-linecap="round"/>'
    for cx, cy in ((220, 46), (410, 38), (610, 56)):
        b += f'<path d="M{cx-32} {cy} q14 -18 32 -4 q16 -14 30 4 q14 2 8 14 h-70 q-10 -8 0 -14 Z" fill="#ffffff" opacity="0.88"/>'
    # Sweeping wind swirls
    b += '<path d="M120 115 Q200 88 290 112 T440 94" fill="none" stroke="#ffffff" stroke-width="3" stroke-dasharray="10 6" opacity="0.75"/>'
    b += '<path d="M360 140 Q460 112 560 132" fill="none" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="8 6" opacity="0.7"/>'
    # Hill
    b += f'<path d="M0 184 Q240 142 520 182 T720 166 V230 H0 Z" fill="url(#{P}hero_hill)"/>'
    # Kite soaring + string down to child
    b += '<path d="M510 92 Q360 120 205 158" fill="none" stroke="#fef9c3" stroke-width="2.2" stroke-dasharray="5 3"/>'
    b += kite_shape(526, 76, angle=-26, scale=1.02)
    # Child holding wooden spool on hill
    b += '<circle cx="182" cy="146" r="13" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<path d="M170 142 Q182 128 195 142 Q183 137 170 142 Z" fill="#1e293b"/>'
    b += '<rect x="171" y="159" width="22" height="32" rx="6" fill="#2563eb" stroke="#1e293b" stroke-width="2"/>'
    b += '<line x1="186" y1="166" x2="205" y2="158" stroke="#f6c39b" stroke-width="5" stroke-linecap="round"/>'
    b += '<rect x="200" y="151" width="12" height="14" rx="3" fill="#d97706" stroke="#78350f" stroke-width="1.8"/>'
    # Floating badges
    b += pill(325, 198, 'Dips & Dives in the Wind', 190, '#1558b0', '#1558b0', '#eff6ff', 12)
    b += pill(580, 198, 'Like a Ship with One Sail', 196, '#15803d', '#16a34a', '#f0fdf4', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Kite vs Ship Simile
    defs1 = lgrad('sim_sky', '#eff6ff', '#dbeafe') + lgrad('sim_sea', '#e0f2fe', '#bae6fd')
    b1 = f'<rect x="8" y="8" width="286" height="199" rx="14" fill="url(#{P}sim_sky)" stroke="#2563eb" stroke-width="2.2"/>'
    b1 += f'<rect x="346" y="8" width="286" height="199" rx="14" fill="url(#{P}sim_sea)" stroke="#0284c7" stroke-width="2.2"/>'
    # Bridge badge
    b1 += '<line x1="294" y1="108" x2="346" y2="108" stroke="#6b3fa0" stroke-width="3" stroke-dasharray="4 3"/>'
    b1 += pill(320, 108, 'LIKE', 64, '#6b3fa0', '#6b3fa0', '#f5f3ff', 13)

    # Left: Kite
    b1 += '<path d="M40 120 Q110 70 185 110" fill="none" stroke="#60a5fa" stroke-width="2.5" stroke-dasharray="6 4"/>'
    b1 += kite_shape(140, 86, angle=-20, scale=0.82)
    b1 += leader(110, 72, 72, 42, '#1558b0')
    b1 += pill(76, 40, 'Dips & Dives', 112, '#1558b0', '#1558b0', '#ffffff', 11)
    b1 += leader(168, 134, 210, 168, '#1558b0')
    b1 += pill(206, 174, 'Wiggling Tail', 118, '#1558b0', '#1558b0', '#ffffff', 11)
    b1 += pill(82, 174, 'Lifted by Wind', 120, '#b85c00', '#ea580c', '#fff7ed', 11)

    # Right: Ship with one sail
    b1 += '<path d="M360 142 Q395 128 430 142 T500 142 T570 142 T620 142" fill="none" stroke="#0284c7" stroke-width="3.5"/>'
    b1 += '<path d="M442 134 L536 134 L520 154 L458 154 Z" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
    b1 += '<line x1="488" y1="60" x2="488" y2="134" stroke="#451a03" stroke-width="3"/>'
    b1 += '<path d="M490 64 Q544 90 526 128 L490 128 Z" fill="#ffffff" stroke="#0284c7" stroke-width="2.2"/>'
    b1 += leader(516, 86, 566, 48, '#0284c7')
    b1 += pill(556, 40, 'Ship with One Sail', 138, '#0369a1', '#0284c7', '#ffffff', 11)
    b1 += leader(500, 146, 558, 172, '#0284c7')
    b1 += pill(556, 174, 'Ocean Waves', 116, '#0369a1', '#0284c7', '#ffffff', 11)
    b1 += pill(418, 174, 'Wind Slows = Rest', 134, '#6b3fa0', '#6b3fa0', '#f5f3ff', 11)
    save('kite_ship_simile', 640, 215, b1, defs1)

    # 2. Kite Lifecycle (Fresh Wind -> Loose String -> Tangled in Tree)
    b2 = '<rect x="8" y="8" width="624" height="179" rx="14" fill="#fffaf0" stroke="#fdba74" stroke-width="2.2"/>'
    stages = [
        (110, '#f0fdf4', '#16a34a', '1. Fresh Wind Soaring'),
        (320, '#eff6ff', '#2563eb', '2. Loose String Wind-Up'),
        (530, '#fef2f2', '#dc2626', '3. Tangled in a Tree'),
    ]
    for sx, bg, col, lbl in stages:
        b2 += f'<rect x="{sx-92}" y="20" width="184" height="155" rx="12" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        b2 += pill(sx, 156, lbl, 166, col, col, '#ffffff', 11)
    # Arrows between stages
    b2 += '<path d="M204 88 h20" stroke="#64748b" stroke-width="3"/><polygon points="226,88 218,83 218,93" fill="#64748b"/>'
    b2 += '<path d="M414 88 h20" stroke="#64748b" stroke-width="3"/><polygon points="436,88 428,83 428,93" fill="#64748b"/>'
    # Stage 1 art
    b2 += kite_shape(114, 72, angle=-18, scale=0.68)
    # Stage 2 art (spool + winding)
    b2 += '<rect x="295" y="70" width="50" height="32" rx="6" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    for wy in (76, 82, 88, 94):
        b2 += f'<line x1="298" y1="{wy}" x2="342" y2="{wy}" stroke="#fef3c7" stroke-width="2"/>'
    b2 += '<path d="M320 70 Q342 42 365 54" fill="none" stroke="#2563eb" stroke-width="2" stroke-dasharray="4 3"/>'
    # Stage 3 art (tree + torn dull kite)
    b2 += '<rect x="522" y="84" width="16" height="52" fill="#78350f"/>'
    b2 += '<circle cx="530" cy="70" r="30" fill="#15803d"/><circle cx="506" cy="80" r="20" fill="#16a34a"/><circle cx="554" cy="78" r="20" fill="#22c55e"/>'
    b2 += '<polygon points="535,44 518,68 538,88 552,64" fill="#9ca3af" stroke="#475569" stroke-width="2"/>'
    b2 += '<path d="M524 58 l16 14 M538 56 l-14 16" stroke="#dc2626" stroke-width="2"/>'
    save('kite_lifecycle', 640, 195, b2, '')


def build_icons() -> None:
    # 1. new_kite
    save('new_kite', 120, 120, shadow() + kite_shape(60, 48, angle=-15, scale=0.82))

    # 2. wind
    save('wind', 120, 120,
         shadow() + '<path d="M18 46 H74 A12 12 0 1 0 64 28" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M18 64 H92 A12 12 0 1 1 82 82" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M26 82 H62" fill="none" stroke="#0ea5e9" stroke-width="5" stroke-linecap="round"/>')

    # 3. spool_string
    save('spool_string', 120, 120,
         shadow() + '<rect x="34" y="26" width="52" height="10" rx="4" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
         '<rect x="34" y="82" width="52" height="10" rx="4" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
         '<rect x="42" y="36" width="36" height="46" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
         + ''.join(f'<line x1="43" y1="{42+i*7}" x2="77" y2="{42+i*7}" stroke="#f59e0b" stroke-width="2.5"/>' for i in range(6))
         + '<path d="M78 58 Q98 48 96 28" fill="none" stroke="#64748b" stroke-width="2.5"/>')

    # 4. sail_ship
    save('sail_ship', 120, 120,
         shadow() + '<path d="M20 76 H100 L88 94 H32 Z" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<line x1="56" y1="22" x2="56" y2="76" stroke="#451a03" stroke-width="3.5"/>'
         '<path d="M58 24 Q94 46 84 72 H58 Z" fill="#ffffff" stroke="#1558b0" stroke-width="2.5"/>'
         '<path d="M18 96 Q38 88 58 96 T98 96" fill="none" stroke="#0284c7" stroke-width="3"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
