#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for Honeysuckle VI Ch 3 (Taro's Reward)."""
from pathlib import Path
from xml.sax.saxutils import escape
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'hs_ch3_'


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


def pine(x: float, y: float, s: float = 1.0) -> str:
    return (
        f'<g transform="translate({x} {y}) scale({s})">'
        f'<rect x="-5" y="-18" width="10" height="22" fill="#78350f"/>'
        f'<polygon points="0,-74 -26,-34 26,-34" fill="#15803d"/>'
        f'<polygon points="0,-56 -32,-16 32,-16" fill="#166534"/>'
        f'</g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hs_ch3_hero_sky', '#e0f2fe', '#fef3c7')
        + lgrad('hs_ch3_hero_rock', '#94a3b8', '#475569')
        + lgrad('hs_ch3_hero_sake', '#fef08a', '#f59e0b')
        + lgrad('hs_ch3_hero_pool', '#bae6fd', '#38bdf8')
    )
    b = '<rect width="720" height="230" fill="url(#hs_ch3_hero_sky)"/>'
    b += '<circle cx="88" cy="48" r="24" fill="#fde047"/>'
    # Mountain hills
    b += '<path d="M0 165 Q160 112 320 156 T720 138 V230 H0Z" fill="#86efac"/>'
    b += '<path d="M0 185 Q240 160 490 186 T720 174 V230 H0Z" fill="#4ade80"/>'

    # Left: Hillside wooden hut + chopped logs + axe
    b += '<rect x="52" y="132" width="84" height="58" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>'
    b += '<polygon points="40,134 94,96 148,134" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
    b += '<rect x="82" y="152" width="22" height="38" fill="#78350f"/>'
    for lx, ly in ((152, 184), (168, 184), (160, 174)):
        b += f'<circle cx="{lx}" cy="{ly}" r="8" fill="#d97706" stroke="#78350f" stroke-width="1.8"/>'

    # Center: Rocky Cliff & Magic Sake Waterfall
    b += '<path d="M295 190 L315 80 Q365 66 420 82 L442 190 Z" fill="url(#hs_ch3_hero_rock)" stroke="#334155" stroke-width="2.5"/>'
    b += '<path d="M350 78 Q368 128 358 188 H388 Q396 128 380 78 Z" fill="url(#hs_ch3_hero_sake)"/>'
    b += '<ellipse cx="373" cy="192" rx="68" ry="16" fill="url(#hs_ch3_hero_pool)" stroke="#0284c7" stroke-width="2"/>'
    b += pine(264, 186, 1.0) + pine(468, 184, 0.95)

    # Pitcher beside waterfall
    b += '<ellipse cx="428" cy="184" rx="16" ry="20" fill="#ea580c" stroke="#7c2d12" stroke-width="2.5"/>'
    b += '<rect x="420" y="158" width="16" height="8" rx="3" fill="#c2410c"/>'
    b += '<ellipse cx="428" cy="158" rx="10" ry="3.5" fill="#fef08a" stroke="#7c2d12" stroke-width="1.5"/>'

    # Right: Emperor's Twenty Gold Pieces + Fountain badge
    for gx, gy in ((554, 178), (576, 180), (565, 162), (596, 178)):
        b += f'<circle cx="{gx}" cy="{gy}" r="13" fill="#facc15" stroke="#a16207" stroke-width="2"/>'
        b += f'<circle cx="{gx}" cy="{gy}" r="7" fill="none" stroke="#a16207" stroke-width="1.4"/>'
    # Fountain icon
    b += '<rect x="632" y="168" width="56" height="22" rx="6" fill="#bae6fd" stroke="#0369a1" stroke-width="2"/>'
    b += '<path d="M660 168 V126 M660 126 Q644 134 640 164 M660 126 Q676 134 680 164" stroke="#0ea5e9" stroke-width="3.5" fill="none" stroke-linecap="round"/>'

    badges = [
        (104, 26, 'Lumberjack Taro', 152, '#b85c00', '#fff6e8'),
        (274, 26, 'Magic Waterfall', 150, '#1558b0', '#eef5ff'),
        (444, 26, 'Sake vs Water', 140, '#b4232c', '#fff1f1'),
        (616, 26, "Emperor's Reward", 160, '#1f7a3a', '#eefaf0'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += pill(bx, by, lbl, bw, st, st, bg, 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. sake_waterfall.svg
    defs1 = lgrad('hs_ch3_sw_bg', '#eff6ff', '#dbeafe') + lgrad('hs_ch3_sw_sake', '#fef08a', '#f59e0b')
    b1 = '<rect x="6" y="6" width="648" height="208" rx="14" fill="url(#hs_ch3_sw_bg)" stroke="#93c5fd" stroke-width="2"/>'
    b1 += '<line x1="330" y1="22" x2="330" y2="198" stroke="#93c5fd" stroke-width="2" stroke-dasharray="5 4"/>'
    # Left panel: Waterfall + Pitcher
    b1 += '<path d="M52 190 L78 72 Q125 60 164 74 L190 190 Z" fill="#64748b" stroke="#334155" stroke-width="2.2"/>'
    b1 += '<path d="M108 72 Q122 128 112 186 H142 Q148 128 134 72 Z" fill="url(#hs_ch3_sw_sake)"/>'
    b1 += '<ellipse cx="222" cy="164" rx="22" ry="26" fill="#ea580c" stroke="#7c2d12" stroke-width="2.5"/>'
    b1 += '<ellipse cx="222" cy="138" rx="13" ry="4.5" fill="#fef08a" stroke="#7c2d12" stroke-width="2"/>'
    b1 += leader(134, 118, 224, 52, '#b85c00')
    b1 += pill(212, 46, 'Waterfall Yielded Warm Sake', 214, '#b85c00', '#b85c00', '#ffffff', 12)
    b1 += leader(236, 158, 250, 108, '#1558b0')
    b1 += pill(246, 104, 'Pitcher Filled', 122, '#1558b0', '#1558b0', '#ffffff', 12)

    # Right panel: Father warmed & dancing
    b1 += '<circle cx="445" cy="96" r="18" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'
    b1 += '<path d="M427 92 q18 -14 36 0" fill="#cbd5e1"/>'
    b1 += '<rect x="428" y="116" width="34" height="44" rx="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
    b1 += '<path d="M428 126 L402 108 M462 126 L488 106" stroke="#1e3a8a" stroke-width="5" stroke-linecap="round"/>'
    # Cup in hand
    b1 += '<rect x="484" y="92" width="16" height="16" rx="3" fill="#fef08a" stroke="#b45309" stroke-width="2"/>'
    b1 += leader(492, 92, 558, 66, '#1f7a3a')
    b1 += pill(556, 60, 'One Sip Stopped Shivering', 194, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    b1 += pill(536, 166, 'Father Danced with Joy', 180, '#6b3fa0', '#6b3fa0', '#ffffff', 12)
    save('sake_waterfall', 660, 220, b1, defs1)

    # 2. sake_vs_water.svg
    defs2 = lgrad('hs_ch3_sv_bg', '#fef2f2', '#fff1f2')
    b2 = '<rect x="6" y="6" width="668" height="198" rx="14" fill="url(#hs_ch3_sv_bg)" stroke="#fca5a5" stroke-width="2"/>'
    # Left Card: Taro -> Delicious Sake
    b2 += '<rect x="28" y="28" width="290" height="154" rx="14" fill="#fffbeb" stroke="#d97706" stroke-width="2.5"/>'
    b2 += '<text x="173" y="60" font-size="16" font-weight="700" fill="#b85c00" text-anchor="middle">For Taro (Dutiful Son)</text>'
    b2 += '<ellipse cx="173" cy="112" rx="32" ry="28" fill="#fef08a" stroke="#d97706" stroke-width="2.5"/>'
    b2 += '<text x="173" y="117" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">SAKE</text>'
    b2 += pill(173, 160, 'Reward for Respect & Care', 216, '#1f7a3a', '#1f7a3a', '#ffffff', 12)

    # Right Card: Villagers -> Cold Water
    b2 += '<rect x="362" y="28" width="290" height="154" rx="14" fill="#eff6ff" stroke="#1558b0" stroke-width="2.5"/>'
    b2 += '<text x="507" y="60" font-size="16" font-weight="700" fill="#1558b0" text-anchor="middle">For Greedy Villagers</text>'
    b2 += '<path d="M507 82 C522 104 526 126 507 136 C488 126 492 104 507 82 Z" fill="#60a5fa" stroke="#1d4ed8" stroke-width="2.5"/>'
    b2 += pill(507, 160, 'Only Cold Water', 164, '#b4232c', '#b4232c', '#ffffff', 12)
    save('sake_vs_water', 680, 210, b2, defs2)


def build_icons() -> None:
    # 1. axe
    save('axe', 120, 120,
         shadow() + '<rect x="54" y="24" width="12" height="78" rx="5" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<path d="M40 28 H84 L92 52 L54 52 Z" fill="url(#hs_ch3_ic_ax)" stroke="#334155" stroke-width="2.5"/>',
         lgrad('hs_ch3_ic_ax', '#e2e8f0', '#64748b'))

    # 2. hut
    save('hut', 120, 120,
         shadow() + '<rect x="28" y="54" width="64" height="44" rx="4" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>'
         '<polygon points="18,56 60,22 102,56" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="50" y="68" width="20" height="30" fill="#78350f"/>')

    # 3. cup
    save('cup', 120, 120,
         shadow() + '<path d="M34 42 H86 L78 92 Q60 98 42 92 Z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
         '<ellipse cx="60" cy="42" rx="26" ry="7" fill="#fef08a" stroke="#b45309" stroke-width="2.5"/>'
         '<path d="M48 28 q4 -8 0 -14 M62 28 q4 -8 0 -14 M74 28 q4 -8 0 -14" stroke="#f59e0b" stroke-width="2.5" fill="none" stroke-linecap="round"/>')

    # 4. forest
    save('forest', 120, 120,
         shadow() + pine(40, 98, 0.85) + pine(80, 98, 0.85) + pine(60, 102, 1.05))

    # 5. pitcher
    save('pitcher', 120, 120,
         shadow() + '<ellipse cx="60" cy="70" rx="28" ry="30" fill="url(#hs_ch3_ic_pt)" stroke="#7c2d12" stroke-width="3"/>'
         '<rect x="46" y="26" width="28" height="14" rx="4" fill="#c2410c" stroke="#7c2d12" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="26" rx="16" ry="5" fill="#fef08a" stroke="#7c2d12" stroke-width="2"/>',
         rgrad('hs_ch3_ic_pt', '#fb923c', '#c2410c'))

    # 6. gold_coins
    save('gold_coins', 120, 120,
         shadow() + '<circle cx="44" cy="72" r="20" fill="#facc15" stroke="#a16207" stroke-width="3"/>'
         '<circle cx="76" cy="72" r="20" fill="#fbbf24" stroke="#a16207" stroke-width="3"/>'
         '<circle cx="60" cy="48" r="20" fill="#fde047" stroke="#a16207" stroke-width="3"/>'
         '<text x="60" y="54" font-size="14" font-weight="700" fill="#854d0e" text-anchor="middle">20</text>')

    # 7. fountain
    save('fountain', 120, 120,
         shadow() + '<rect x="20" y="76" width="80" height="22" rx="8" fill="#bae6fd" stroke="#0369a1" stroke-width="3"/>'
         '<rect x="52" y="48" width="16" height="28" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
         '<path d="M60 48 V26 M60 26 Q34 34 30 74 M60 26 Q86 34 90 74" stroke="#0ea5e9" stroke-width="4" fill="none" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
