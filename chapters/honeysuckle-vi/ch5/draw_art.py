#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for Honeysuckle VI Ch 5 (A Different Kind of School)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'hs_ch5_'


def esc(text: str) -> str:
    return escape(text, {'"': '&quot;', "'": '&apos;'})


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    assert gid.startswith(PREFIX), f'ID must start with {PREFIX}: {gid}'
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    assert gid.startswith(PREFIX), f'ID must start with {PREFIX}: {gid}'
    return (
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".78">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 36) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def flower(cx: float, cy: float, col: str = '#f43f5e') -> str:
    petals = ''.join(
        f'<circle cx="{cx + math.cos(k*math.pi/2.5)*6:.1f}" cy="{cy + math.sin(k*math.pi/2.5)*6:.1f}" r="4.5" fill="{col}"/>'
        for k in range(5)
    )
    return f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+16}" stroke="#15803d" stroke-width="2.2"/>{petals}<circle cx="{cx}" cy="{cy}" r="3.5" fill="#fde047"/>'


def build_hero() -> None:
    defs = (
        lgrad('hs_ch5_hero_sky', '#dcfce7', '#e0f2fe')
        + lgrad('hs_ch5_hero_wall', '#fef3c7', '#fde68a')
    )
    b = '<rect width="720" height="230" fill="url(#hs_ch5_hero_sky)"/>'
    b += '<circle cx="82" cy="48" r="24" fill="#fde047"/>'
    # Lawn + garden path
    b += '<path d="M0 164 Q240 138 480 162 T720 150 V230 H0Z" fill="#86efac"/>'
    b += '<path d="M0 186 Q280 172 720 184 V230 H0Z" fill="#4ade80"/>'

    # School building left-center
    b += '<rect x="72" y="88" width="176" height="92" rx="6" fill="url(#hs_ch5_hero_wall)" stroke="#b45309" stroke-width="2.5"/>'
    b += '<polygon points="62,90 160,46 258,90" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
    b += '<rect x="142" y="132" width="36" height="48" fill="#78350f"/>'
    for wx in (92, 198):
        b += f'<rect x="{wx}" y="108" width="30" height="28" rx="4" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>'
    b += '<text x="160" y="78" font-size="11" font-weight="700" fill="#ffffff" text-anchor="middle">SCHOOL</text>'

    # Center: Boy gently guiding blindfolded girl through flowers
    # Boy
    b += '<circle cx="348" cy="118" r="13" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b += '<rect x="336" y="132" width="24" height="36" rx="7" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b += '<line x1="342" y1="168" x2="342" y2="188" stroke="#1e293b" stroke-width="4.5" stroke-linecap="round"/>'
    b += '<line x1="354" y1="168" x2="354" y2="188" stroke="#1e293b" stroke-width="4.5" stroke-linecap="round"/>'
    # Girl with white eye bandage
    b += '<circle cx="404" cy="118" r="13" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b += '<rect x="391" y="112" width="26" height="8" rx="3" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>'
    b += '<path d="M390 132 h28 l6 38 h-40 Z" fill="#ec4899" stroke="#9d174d" stroke-width="2"/>'
    b += '<line x1="360" y1="144" x2="392" y2="144" stroke="#fed7aa" stroke-width="4.5" stroke-linecap="round"/>'

    # Right: Miss Beam + flowers
    b += '<circle cx="536" cy="110" r="15" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b += '<path d="M521 104 q15 -14 30 0" fill="#92400e"/>'
    b += '<path d="M518 126 h36 l8 52 h-52 Z" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    # Crutch beside friend on far right
    b += '<line x1="628" y1="126" x2="628" y2="186" stroke="#78350f" stroke-width="4.5" stroke-linecap="round"/>'
    b += '<line x1="620" y1="126" x2="636" y2="126" stroke="#78350f" stroke-width="4.5" stroke-linecap="round"/>'

    for fx, fy, fc in ((290, 178, '#f43f5e'), (464, 180, '#f59e0b'), (596, 178, '#a855f7'), (664, 180, '#ec4899')):
        b += flower(fx, fy, fc)

    badges = [
        (114, 26, "Miss Beam's School", 162, '#b4232c', '#fff1f1'),
        (308, 26, 'Kindness & Care', 152, '#1558b0', '#eef5ff'),
        (482, 26, 'Role-Play Days', 148, '#b85c00', '#fff6e8'),
        (638, 26, 'Helping Others', 132, '#1f7a3a', '#eefaf0'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += pill(bx, by, lbl, bw, st, st, bg, 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. school_garden.svg
    defs1 = lgrad('hs_ch5_sg_bg', '#f0fdf4', '#dcfce7')
    b1 = '<rect x="6" y="6" width="648" height="208" rx="14" fill="url(#hs_ch5_sg_bg)" stroke="#86efac" stroke-width="2"/>'
    b1 += '<rect x="16" y="156" width="628" height="44" rx="8" fill="#86efac"/>'
    # Boy + bandaged girl walking in garden
    b1 += '<circle cx="152" cy="86" r="16" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<rect x="138" y="104" width="28" height="42" rx="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b1 += '<circle cx="218" cy="86" r="16" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<rect x="202" y="79" width="32" height="10" rx="3" fill="#ffffff" stroke="#475569" stroke-width="1.8"/>'
    b1 += '<path d="M202 104 h32 l8 44 h-48 Z" fill="#ec4899" stroke="#9d174d" stroke-width="2"/>'
    b1 += '<line x1="166" y1="118" x2="202" y2="118" stroke="#fed7aa" stroke-width="5" stroke-linecap="round"/>'
    for fx, fc in ((78, '#f43f5e'), (278, '#a855f7'), (342, '#f59e0b')):
        b1 += flower(fx, 152, fc)
    b1 += leader(232, 84, 464, 62, '#1f7a3a')
    b1 += pill(474, 62, 'Bandage Over Eyes (Blind Day)', 244, '#1f7a3a', '#1f7a3a', '#ffffff', 13)
    b1 += leader(184, 118, 464, 118, '#1558b0')
    b1 += pill(474, 118, 'Little Boy Guiding Gently', 210, '#1558b0', '#1558b0', '#ffffff', 13)
    b1 += pill(474, 174, 'Thoughtfulness & Kindness First', 248, '#6b3fa0', '#6b3fa0', '#ffffff', 13)
    save('school_garden', 660, 220, b1, defs1)

    # 2. empathy_cycle.svg
    defs2 = lgrad('hs_ch5_ec_bg', '#faf5ff', '#f3e8ff')
    b2 = '<rect x="6" y="6" width="668" height="198" rx="14" fill="url(#hs_ch5_ec_bg)" stroke="#d8b4fe" stroke-width="2"/>'
    steps = [
        (114, '1. Experience', 'Spend 1 day pretending', '#b85c00', '#fff6e8'),
        (340, '2. Appreciate Help', 'Feel grateful to helpers', '#6b3fa0', '#ffffff'),
        (566, '3. Become Considerate', 'Help others with kindness', '#1f7a3a', '#eefaf0'),
    ]
    for sx, t1, t2, col, bg in steps:
        b2 += f'<rect x="{sx-94}" y="42" width="188" height="106" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b2 += f'<text x="{sx}" y="82" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{esc(t1)}</text>'
        b2 += f'<text x="{sx}" y="114" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">{esc(t2)}</text>'
    for ax in (212, 438):
        b2 += f'<path d="M{ax} 95 H{ax+24}" stroke="#6b3fa0" stroke-width="3.5" stroke-linecap="round"/>'
        b2 += f'<polygon points="{ax+28},95 {ax+19},89 {ax+19},101" fill="#6b3fa0"/>'
    b2 += pill(340, 178, 'Teaching Not Just Thinking, But Thoughtfulness', 370, '#6b3fa0', '#6b3fa0', '#ffffff', 13)
    save('empathy_cycle', 680, 210, b2, defs2)


def build_icons() -> None:
    # 1. blind_day
    save('blind_day', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#fed7aa" stroke="#9a3412" stroke-width="3"/>'
         '<rect x="24" y="46" width="72" height="20" rx="6" fill="#ffffff" stroke="#475569" stroke-width="2.5"/>'
         '<path d="M48 76 q12 8 24 0" stroke="#9a3412" stroke-width="2.5" fill="none"/>')

    # 2. lame_day
    save('lame_day', 120, 120,
         shadow() + '<path d="M44 24 H76 M60 24 V98 M46 42 H74 M52 98 H68" stroke="#78350f" stroke-width="7" fill="none" stroke-linecap="round"/>'
         '<rect x="42" y="20" width="36" height="10" rx="5" fill="#d97706" stroke="#78350f" stroke-width="2"/>')

    # 3. deaf_day
    save('deaf_day', 120, 120,
         shadow() + '<path d="M52 30 C32 30 30 68 48 82 C54 88 56 96 66 96 C78 96 80 82 72 74 C66 68 78 60 76 46 C74 34 64 30 52 30 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="3"/>'
         '<path d="M52 46 C44 50 44 64 54 68" stroke="#9a3412" stroke-width="2.5" fill="none"/>'
         '<line x1="28" y1="26" x2="92" y2="92" stroke="#dc2626" stroke-width="5" stroke-linecap="round"/>')

    # 4. injured_day
    save('injured_day', 120, 120,
         shadow() + '<rect x="30" y="34" width="60" height="52" rx="10" fill="#ffffff" stroke="#dc2626" stroke-width="3"/>'
         '<rect x="52" y="44" width="16" height="32" rx="3" fill="#dc2626"/>'
         '<rect x="44" y="52" width="32" height="16" rx="3" fill="#dc2626"/>')

    # 5. mute_day
    save('mute_day', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#fed7aa" stroke="#9a3412" stroke-width="3"/>'
         '<circle cx="48" cy="48" r="3.5" fill="#1e293b"/><circle cx="72" cy="48" r="3.5" fill="#1e293b"/>'
         '<rect x="42" y="68" width="36" height="8" rx="4" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
         '<line x1="56" y1="66" x2="64" y2="78" stroke="#dc2626" stroke-width="3" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
