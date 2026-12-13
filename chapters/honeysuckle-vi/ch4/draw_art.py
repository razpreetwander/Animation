#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for Honeysuckle VI Ch 4 (Kalpana Chawla)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'hs_ch4_'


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


def star_pts(cx: float, cy: float, r: float) -> str:
    return (
        f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fef08a" opacity="0.85"/>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hs_ch4_hero_sky', '#0f172a', '#1e3a8a')
        + rgrad('hs_ch4_hero_earth', '#38bdf8', '#1d4ed8')
        + lgrad('hs_ch4_hero_flame', '#fde047', '#ea580c')
    )
    b = '<rect width="720" height="230" fill="url(#hs_ch4_hero_sky)"/>'
    for sx, sy, sr in ((48, 56, 2), (112, 82, 1.8), (190, 44, 2.2), (298, 72, 1.5), (420, 52, 2.2), (518, 86, 1.8), (610, 48, 2), (682, 92, 2.4), (78, 128, 1.6), (654, 146, 1.8)):
        b += star_pts(sx, sy, sr)

    # Curved Earth glow at bottom
    b += '<path d="M-40 230 Q360 142 760 230 Z" fill="url(#hs_ch4_hero_earth)" stroke="#7dd3fc" stroke-width="3"/>'
    b += '<path d="M120 206 Q165 186 218 196 Q204 214 150 220 Z" fill="#22c55e" opacity="0.82"/>'
    b += '<path d="M476 196 Q532 184 584 202 Q552 220 492 216 Z" fill="#22c55e" opacity="0.82"/>'
    # Orbit arc
    b += '<path d="M90 198 Q360 54 635 162" stroke="#38bdf8" stroke-width="2" stroke-dasharray="6 5" fill="none" opacity="0.7"/>'

    # Space Shuttle ascending center-right
    b += '<g transform="translate(362 118) rotate(-26)">'
    # Rocket exhaust
    b += '<path d="M-42 6 Q-78 14 -92 0 Q-78 -14 -42 -6 Z" fill="url(#hs_ch4_hero_flame)"/>'
    # Boosters + orange tank
    b += '<rect x="-36" y="-14" width="64" height="28" rx="14" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>'
    # Orbiter wings + fuselage
    b += '<polygon points="-32,-26 12,-8 -32,-2" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>'
    b += '<polygon points="-32,26 12,8 -32,2" fill="#e2e8f0" stroke="#475569" stroke-width="2"/>'
    b += '<path d="M-36 -10 H24 Q48 0 24 10 H-36 Z" fill="#ffffff" stroke="#334155" stroke-width="2"/>'
    b += '<rect x="12" y="-5" width="12" height="10" rx="3" fill="#0f172a"/>'
    b += '</g>'

    # Left: Karnal Graduation Cap & Book
    b += '<polygon points="104,132 142,114 180,132 142,150" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>'
    b += '<rect x="122" y="138" width="40" height="18" rx="4" fill="#334155" stroke="#94a3b8" stroke-width="1.5"/>'
    b += '<line x1="172" y1="134" x2="172" y2="156" stroke="#facc15" stroke-width="3"/>'

    # Right: Astronaut helmet
    b += '<circle cx="590" cy="134" r="28" fill="#f8fafc" stroke="#64748b" stroke-width="3"/>'
    b += '<ellipse cx="592" cy="134" rx="18" ry="15" fill="#fbbf24" stroke="#92400e" stroke-width="2"/>'
    b += '<path d="M582 126 q6 -4 14 0" stroke="#ffffffaa" stroke-width="2.5" fill="none" stroke-linecap="round"/>'

    badges = [
        (106, 26, 'Karnal to U.S.A.', 152, '#1558b0', '#eef5ff'),
        (274, 26, 'NASA Astronaut', 148, '#6b3fa0', '#f6f0ff'),
        (444, 26, '15d 16h 34m Flight', 162, '#b85c00', '#fff6e8'),
        (614, 26, 'Courage & Dreams', 156, '#1f7a3a', '#eefaf0'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += pill(bx, by, lbl, bw, st, st, bg, 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. space_mission.svg
    defs1 = lgrad('hs_ch4_sm_bg', '#f5f3ff', '#ede9fe')
    b1 = '<rect x="6" y="6" width="668" height="208" rx="14" fill="url(#hs_ch4_sm_bg)" stroke="#c4b5fd" stroke-width="2"/>'
    cards = [
        (114, '1994: Selected', 'Chosen by NASA as', 'First Indian-American', '#6b3fa0', '#ffffff'),
        (340, 'Inaugural Mission', '15 days, 16 hours,', '34 minutes in Space', '#1558b0', '#eef5ff'),
        (566, 'Global Crew', 'Japanese & Ukrainian', 'Astronauts (~$56M)', '#1f7a3a', '#eefaf0'),
    ]
    for cx, head, l1, l2, col, bg in cards:
        b1 += f'<rect x="{cx-96}" y="30" width="192" height="122" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b1 += f'<text x="{cx}" y="66" font-size="16" font-weight="700" fill="{col}" text-anchor="middle">{esc(head)}</text>'
        b1 += f'<text x="{cx}" y="98" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">{esc(l1)}</text>'
        b1 += f'<text x="{cx}" y="122" font-size="13" font-weight="500" fill="#1e293b" text-anchor="middle">{esc(l2)}</text>'
    for ax in (214, 440):
        b1 += f'<path d="M{ax} 91 H{ax+22}" stroke="#6b3fa0" stroke-width="3.5" stroke-linecap="round"/>'
        b1 += f'<polygon points="{ax+26},91 {ax+17},85 {ax+17},97" fill="#6b3fa0"/>'
    b1 += pill(340, 184, 'From Research Scientist & Qualified Pilot to Space Shuttle', 470, '#6b3fa0', '#6b3fa0', '#ffffff', 12.5)
    save('space_mission', 680, 220, b1, defs1)

    # 2. astronaut_skills.svg
    defs2 = lgrad('hs_ch4_as_bg', '#fff7ed', '#ffedd5')
    b2 = '<rect x="6" y="6" width="648" height="198" rx="14" fill="url(#hs_ch4_as_bg)" stroke="#fdba74" stroke-width="2"/>'
    # Center hub
    b2 += '<circle cx="330" cy="105" r="56" fill="#ffffff" stroke="#b85c00" stroke-width="3"/>'
    b2 += '<text x="330" y="99" font-size="15" font-weight="700" fill="#b85c00" text-anchor="middle">Astronaut</text>'
    b2 += '<text x="330" y="121" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">True Hero</text>'
    # Surrounding discipline pills
    b2 += leader(274, 92, 146, 56, '#1f7a3a') + pill(132, 56, 'Biology', 138, '#1f7a3a', '#1f7a3a', '#ffffff', 13)
    b2 += leader(274, 118, 146, 152, '#1558b0') + pill(132, 152, 'Astrophysics', 156, '#1558b0', '#1558b0', '#ffffff', 13)
    b2 += leader(386, 92, 514, 56, '#6b3fa0') + pill(524, 56, 'Aeronautical Engg.', 178, '#6b3fa0', '#6b3fa0', '#ffffff', 13)
    b2 += leader(386, 118, 514, 152, '#b4232c') + pill(524, 152, 'Courage & Dedication', 184, '#b4232c', '#b4232c', '#ffffff', 13)
    save('astronaut_skills', 660, 210, b2, defs2)


def build_icons() -> None:
    # 1. school
    save('school', 120, 120,
         shadow() + '<rect x="24" y="46" width="72" height="54" rx="4" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
         '<polygon points="18,48 60,22 102,48" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<rect x="50" y="68" width="20" height="32" fill="#92400e"/>'
         '<circle cx="60" cy="37" r="6" fill="#fef08a" stroke="#7f1d1d" stroke-width="1.5"/>')

    # 2. degree
    save('degree', 120, 120,
         shadow() + '<polygon points="16,46 60,26 104,46 60,66" fill="url(#hs_ch4_ic_dg)" stroke="#0f172a" stroke-width="2.5"/>'
         '<path d="M34 56 V76 Q60 88 86 76 V56" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>'
         '<line x1="94" y1="50" x2="94" y2="82" stroke="#facc15" stroke-width="4" stroke-linecap="round"/>'
         '<circle cx="94" cy="84" r="5" fill="#facc15"/>',
         lgrad('hs_ch4_ic_dg', '#334155', '#0f172a'))

    # 3. pilot
    save('pilot', 120, 120,
         shadow() + '<path d="M18 66 L54 54 L62 24 L74 24 L72 52 L100 48 L104 58 L72 68 L74 90 L60 90 L54 68 L22 76 Z" fill="url(#hs_ch4_ic_pl)" stroke="#1e3a8a" stroke-width="2.5"/>',
         lgrad('hs_ch4_ic_pl', '#93c5fd', '#2563eb'))

    # 4. astronaut
    save('astronaut', 120, 120,
         shadow() + '<circle cx="60" cy="56" r="34" fill="#f8fafc" stroke="#475569" stroke-width="3"/>'
         '<ellipse cx="60" cy="56" rx="22" ry="18" fill="url(#hs_ch4_ic_as)" stroke="#92400e" stroke-width="2.5"/>'
         '<path d="M46 46 q8 -5 18 0" stroke="#ffffffcc" stroke-width="3" fill="none" stroke-linecap="round"/>'
         '<rect x="34" y="88" width="52" height="14" rx="6" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>',
         rgrad('hs_ch4_ic_as', '#fde047', '#ea580c'))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
