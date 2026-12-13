#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 4: Beauty."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp4_'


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
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    pw = w if w > 0 else max(86, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fef3c7', '#60a5fa', 1, 0)
        + lgrad('hero_night', '#1e3a8a', '#312e81', 1, 1)
    )
    b = f'<rect width="480" height="230" fill="url(#{P}hero_sky)"/>'
    b += f'<rect x="480" y="0" width="240" height="230" fill="url(#{P}hero_night)"/>'
    b += '<path d="M460 0 Q500 115 460 230 H485 V0 Z" fill="#1e3a8a" opacity="0.25"/>'
    # Sun + rays
    b += '<circle cx="96" cy="64" r="32" fill="#facc15"/>'
    for k in range(10):
        a = k * math.pi / 5
        b += f'<line x1="{96+math.cos(a)*38:.0f}" y1="{64+math.sin(a)*38:.0f}" x2="{96+math.cos(a)*48:.0f}" y2="{64+math.sin(a)*48:.0f}" stroke="#fb923c" stroke-width="3" stroke-linecap="round"/>'
    # Green hills + cornfield stalks
    b += '<path d="M0 162 Q160 120 340 162 T480 156 V230 H0 Z" fill="#4ade80"/>'
    b += '<path d="M0 184 Q140 160 320 186 T480 176 V230 H0 Z" fill="#16a34a"/>'
    # Trees on hill
    for tx in (184, 224):
        b += f'<rect x="{tx-4}" y="128" width="8" height="32" fill="#78350f"/>'
        b += f'<circle cx="{tx}" cy="116" r="20" fill="#15803d"/>'
    # Corn stalks
    for cx in (284, 314, 344, 374):
        b += f'<line x1="{cx}" y1="140" x2="{cx}" y2="188" stroke="#15803d" stroke-width="3"/>'
        b += f'<ellipse cx="{cx}" cy="148" rx="6" ry="13" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>'
    # Flying birds
    for bx, by in ((256, 54), (294, 42), (332, 62)):
        b += f'<path d="M{bx-12} {by} Q{bx-5} {by-10} {bx} {by} Q{bx+5} {by-10} {bx+12} {by}" fill="none" stroke="#1e293b" stroke-width="2.5" stroke-linecap="round"/>'
    # Night side: moon, rain, music note
    b += '<circle cx="640" cy="54" r="22" fill="#fef08a"/><circle cx="650" cy="48" r="20" fill="#1e3a8a"/>'
    for rx, ry in ((526, 78), (546, 100), (566, 74), (586, 108), (536, 134), (576, 140)):
        b += f'<line x1="{rx}" y1="{ry}" x2="{rx-6}" y2="{ry+16}" stroke="#bae6fd" stroke-width="2.5" stroke-linecap="round"/>'
    b += '<path d="M620 144 V108 L646 102 V138" fill="none" stroke="#f9a8d4" stroke-width="3.5"/>'
    b += '<circle cx="614" cy="146" r="7" fill="#f9a8d4"/><circle cx="640" cy="140" r="7" fill="#f9a8d4"/>'
    b += '<path d="M480 176 Q600 156 720 176 V230 H480 Z" fill="#0f172a" opacity="0.65"/>'

    b += pill(146, 206, 'Seen in Sunlight', 146, '#b85c00', '#ea580c', '#fff7ed', 12)
    b += pill(366, 206, 'Felt Within Us', 138, '#6b3fa0', '#7e22ce', '#faf5ff', 12)
    b += pill(600, 206, 'Heard in Night', 142, '#1558b0', '#2563eb', '#eff6ff', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # Three Dimensions of Beauty
    b = '<rect x="8" y="8" width="644" height="204" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    cols = [
        (114, '#fff7ed', '#ea580c', '1. BEAUTY IS SEEN', ['Sun & Trees', 'Chirping Birds', 'Corn & Harvest Dance']),
        (330, '#eff6ff', '#2563eb', '2. BEAUTY IS HEARD', ['Quiet of Night', 'Wind & Gentle Rain', 'Heartfelt Song']),
        (546, '#faf5ff', '#7e22ce', '3. BEAUTY IS FELT', ['Noble Actions', 'Cheerful Thoughts', 'Dreams & Work']),
    ]
    for cx, bg, col, hdr, items in cols:
        b += f'<rect x="{cx-94}" y="22" width="188" height="176" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += pill(cx, 44, hdr, 166, '#ffffff', col, col, 12)
        for i, item in enumerate(items):
            b += pill(cx, 92 + i * 40, item, 162, '#1e293b', col, '#ffffff', 11)
    save('three_beauties', 660, 220, b, '')


def build_icons() -> None:
    # 1. sun
    sun_rays = ''.join(
        f'<line x1="{60+math.cos(k*math.pi/4)*28:.1f}" y1="{58+math.sin(k*math.pi/4)*28:.1f}" '
        f'x2="{60+math.cos(k*math.pi/4)*40:.1f}" y2="{58+math.sin(k*math.pi/4)*40:.1f}" '
        f'stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>' for k in range(8)
    )
    save('sun', 120, 120, shadow() + '<circle cx="60" cy="58" r="22" fill="#facc15" stroke="#d97706" stroke-width="2.5"/>' + sun_rays)

    # 2. trees
    save('trees', 120, 120,
         shadow() + '<rect x="53" y="64" width="14" height="34" rx="2" fill="#78350f"/>'
         '<circle cx="60" cy="48" r="26" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="42" cy="56" r="16" fill="#16a34a" stroke="#15803d" stroke-width="2"/>'
         '<circle cx="78" cy="56" r="16" fill="#16a34a" stroke="#15803d" stroke-width="2"/>')

    # 3. birds
    save('birds', 120, 120,
         shadow() + '<ellipse cx="56" cy="64" rx="22" ry="15" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<circle cx="74" cy="52" r="11" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<polygon points="84,50 96,54 84,58" fill="#f97316"/>'
         '<circle cx="77" cy="50" r="2.2" fill="#0f172a"/>'
         '<path d="M40 58 Q50 38 64 56" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>')

    # 4. corn
    save('corn', 120, 120,
         shadow() + '<ellipse cx="60" cy="54" rx="14" ry="28" fill="#facc15" stroke="#ca8a04" stroke-width="2.5"/>'
         '<path d="M44 58 Q36 86 60 92 Q48 76 48 56 Z" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
         '<path d="M76 58 Q84 86 60 92 Q72 76 72 56 Z" fill="#16a34a" stroke="#15803d" stroke-width="2"/>')

    # 5. harvest_dance
    save('harvest_dance', 120, 120,
         shadow() + '<circle cx="60" cy="30" r="10" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
         '<path d="M36 46 Q60 36 84 46" fill="none" stroke="#f6c39b" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M48 44 L72 44 L80 76 L40 76 Z" fill="#ec4899" stroke="#9d174d" stroke-width="2"/>'
         '<path d="M52 76 L44 96 M68 76 L78 96" stroke="#1e293b" stroke-width="4" stroke-linecap="round"/>')

    # 6. night
    save('night', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#1e3a8a" stroke="#0f172a" stroke-width="2.5"/>'
         '<circle cx="56" cy="56" r="17" fill="#fde047"/><circle cx="65" cy="50" r="15" fill="#1e3a8a"/>'
         '<circle cx="78" cy="40" r="2.6" fill="#fff"/><circle cx="40" cy="76" r="2.4" fill="#fff"/>')

    # 7. wind
    save('wind', 120, 120,
         shadow() + '<path d="M18 46 H74 A12 12 0 1 0 64 28" fill="none" stroke="#2563eb" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M18 66 H92 A12 12 0 1 1 82 84" fill="none" stroke="#60a5fa" stroke-width="5" stroke-linecap="round"/>')

    # 8. rain
    save('rain', 120, 120,
         shadow() + '<path d="M28 54 q12 -20 30 -8 q16 -14 28 4 q10 8 -4 18 h-52 q-10 -8 -2 -14 Z" fill="#94a3b8" stroke="#475569" stroke-width="2.5"/>'
         '<path d="M40 76 l-6 14 M58 76 l-6 14 M76 76 l-6 14" stroke="#0284c7" stroke-width="4" stroke-linecap="round"/>')

    # 9. song
    save('song', 120, 120,
         shadow() + '<path d="M48 78 V32 L84 24 V70" fill="none" stroke="#6b3fa0" stroke-width="5" stroke-linecap="round"/>'
         '<ellipse cx="40" cy="80" rx="12" ry="9" fill="#9333ea" stroke="#581c87" stroke-width="2"/>'
         '<ellipse cx="76" cy="72" rx="12" ry="9" fill="#9333ea" stroke="#581c87" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
