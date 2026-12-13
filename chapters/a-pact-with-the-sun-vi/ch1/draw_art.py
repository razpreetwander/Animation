#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 1: A Tale of Two Birds."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch1_'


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
        f'<linearGradient id="{PREFIX}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{PREFIX}{gid}" cx=".35" cy=".3" r=".8">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def draw_bird(cx: float, cy: float, scale: float = 1.0, body_col: str = '#3b82f6',
              wing_col: str = '#1d4ed8', flip: bool = False, angry: bool = False) -> str:
    sx = -scale if flip else scale
    brow = (
        f'<line x1="6" y1="-10" x2="14" y2="-7" stroke="#1e293b" stroke-width="2.2" stroke-linecap="round"/>'
        if angry else
        f'<path d="M7 -10 q4 -3 7 0" stroke="#1e293b" stroke-width="1.6" fill="none"/>'
    )
    beak_open = (
        '<polygon points="18,-4 28,-8 22,-1" fill="#f59e0b" stroke="#92400e" stroke-width="1.2"/>'
        '<polygon points="18,-2 26,3 19,2" fill="#d97706" stroke="#92400e" stroke-width="1.2"/>'
        if angry else
        '<polygon points="18,-4 27,-1 18,3" fill="#f59e0b" stroke="#92400e" stroke-width="1.2"/>'
    )
    return (
        f'<g transform="translate({cx},{cy}) scale({sx},{scale})">'
        '<path d="M-16 4 L-28 -4 L-24 6 L-30 12 L-14 10Z" fill="' + wing_col + '" stroke="#1e293b" stroke-width="1.5"/>'
        '<ellipse cx="0" cy="4" rx="16" ry="12" fill="' + body_col + '" stroke="#1e293b" stroke-width="1.8"/>'
        '<circle cx="11" cy="-4" r="9" fill="' + body_col + '" stroke="#1e293b" stroke-width="1.8"/>'
        '<path d="M-6 2 Q4 -4 8 6 Q-2 12 -6 2Z" fill="' + wing_col + '" stroke="#1e293b" stroke-width="1.4"/>'
        + beak_open +
        '<circle cx="13" cy="-5" r="2.2" fill="#ffffff"/><circle cx="13.5" cy="-5" r="1.2" fill="#111827"/>'
        + brow +
        '<path d="M-2 15 v7 m0 0 l-4 2 m4 -2 l4 2 M5 15 v7 m0 0 l-4 2 m4 -2 l4 2" stroke="#92400e" stroke-width="1.8" fill="none"/>'
        '</g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#cbd5e1', '#fef9c3', 1, 0)
        + lgrad('hero_hill_l', '#475569', '#334155')
        + lgrad('hero_hill_r', '#86efac', '#22c55e')
        + lgrad('hero_cave', '#3f3f46', '#18181b')
        + lgrad('hero_hut', '#fde68a', '#d97706')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    # Left stormy clouds + right peaceful sun
    b += '<circle cx="645" cy="52" r="26" fill="#fde047" stroke="#f59e0b" stroke-width="2"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += f'<line x1="{645+math.cos(a)*32:.0f}" y1="{52+math.sin(a)*32:.0f}" x2="{645+math.cos(a)*42:.0f}" y2="{52+math.sin(a)*42:.0f}" stroke="#facc15" stroke-width="2.5" stroke-linecap="round"/>'
    b += '<path d="M40 58 Q60 32 95 42 Q125 22 155 44 Q180 46 175 68 H40Z" fill="#64748b" stroke="#334155" stroke-width="2"/>'
    b += '<polygon points="105,68 92,94 106,94 96,120 124,88 109,88" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>'

    # Rolling hills split (dark cave side vs lush green ashram side)
    b += f'<path d="M0 156 Q170 126 360 156 V230 H0Z" fill="url(#{PREFIX}hero_hill_l)"/>'
    b += f'<path d="M350 156 Q540 124 720 148 V230 H350Z" fill="url(#{PREFIX}hero_hill_r)"/>'

    # Left: Robbers' rocky cave & tree with mean bird
    b += '<path d="M45 215 Q60 112 135 112 Q205 112 220 215Z" fill="#71717a" stroke="#27272a" stroke-width="2.5"/>'
    b += f'<path d="M88 215 Q100 148 135 148 Q170 148 180 215Z" fill="url(#{PREFIX}hero_cave)"/>'
    b += '<path d="M238 210 V110" stroke="#5c3d1e" stroke-width="10" stroke-linecap="round"/>'
    b += '<circle cx="238" cy="100" r="34" fill="#4d7c0f" stroke="#365314" stroke-width="2"/>'
    b += draw_bird(250, 82, 0.9, '#ef4444', '#991b1b', flip=False, angry=True)

    # Center tall forest tree with nest (origin)
    b += '<path d="M356 218 V92" stroke="#6b4423" stroke-width="14" stroke-linecap="round"/>'
    b += '<circle cx="356" cy="78" r="44" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
    b += '<ellipse cx="356" cy="82" rx="22" ry="9" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
    b += '<circle cx="348" cy="76" r="5" fill="#93c5fd"/><circle cx="364" cy="76" r="5" fill="#93c5fd"/>'

    # Right: Rishi's peaceful ashram hut & kind bird
    b += f'<rect x="520" y="142" width="96" height="68" rx="4" fill="url(#{PREFIX}hero_hut)" stroke="#78350f" stroke-width="2.5"/>'
    b += '<polygon points="508,144 568,100 628,144" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
    b += '<rect x="556" y="168" width="24" height="42" rx="3" fill="#78350f"/>'
    # Tree + gentle bird
    b += '<path d="M475 212 V112" stroke="#5c3d1e" stroke-width="10" stroke-linecap="round"/>'
    b += '<circle cx="475" cy="96" r="34" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
    b += draw_bird(462, 82, 0.9, '#3b82f6', '#1d4ed8', flip=True, angry=False)

    # Top badges
    b += pill(145, 28, 'Robbers Cave', 130, '#b4232c', '#b4232c', '#fff1f1', 13)
    b += pill(360, 28, 'Two Baby Birds', 142, '#1558b0', '#1558b0', '#eef5ff', 13)
    b += pill(575, 28, 'Rishi Ashram', 132, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Storm separation (figure)
    d1 = lgrad('storm_bg', '#e2e8f0', '#cbd5e1') + lgrad('storm_ground', '#86efac', '#22c55e')
    b1 = f'<rect x="6" y="6" width="628" height="208" rx="14" fill="url(#{PREFIX}storm_bg)" stroke="#64748b" stroke-width="2"/>'
    b1 += f'<path d="M8 170 Q320 152 632 170 V212 H8Z" fill="url(#{PREFIX}storm_ground)"/>'
    # Storm clouds & lightning
    b1 += '<path d="M190 48 Q220 22 260 32 Q295 15 335 34 Q375 22 405 46 Q425 60 390 68 H200Z" fill="#475569" stroke="#1e293b" stroke-width="2"/>'
    b1 += '<polygon points="295,68 278,100 296,100 282,132 318,92 300,92" fill="#facc15" stroke="#ca8a04" stroke-width="1.8"/>'
    # Falling tree in center
    b1 += '<g transform="rotate(34 320 170)">'
    b1 += '<rect x="312" y="75" width="16" height="98" rx="4" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
    b1 += '<circle cx="320" cy="65" r="36" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
    b1 += '<ellipse cx="320" cy="70" rx="18" ry="8" fill="#92400e"/>'
    b1 += '</g>'
    # Wind arcs blowing birds left and right
    b1 += '<path d="M270 105 Q190 88 125 125" stroke="#1d4ed8" stroke-width="3" stroke-dasharray="6 4" fill="none"/>'
    b1 += '<path d="M365 105 Q450 88 518 125" stroke="#15803d" stroke-width="3" stroke-dasharray="6 4" fill="none"/>'
    b1 += draw_bird(115, 132, 0.95, '#60a5fa', '#2563eb', flip=True, angry=False)
    b1 += draw_bird(525, 132, 0.95, '#60a5fa', '#2563eb', flip=False, angry=False)
    b1 += leader(295, 92, 145, 36, '#1558b0')
    b1 += pill(135, 36, 'Storm & Falling Tree', 176, '#1558b0', '#1558b0', '#ffffff', 12)
    b1 += pill(115, 186, 'Bird 1 -> Cave Side', 164, '#b4232c', '#b4232c', '#fff1f1', 12)
    b1 += pill(525, 186, 'Bird 2 -> Ashram Side', 176, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    save('storm_separation', 640, 220, b1, d1)

    # 2. Cave bird (card 280x150)
    d2 = lgrad('cave_bg', '#334155', '#1e293b')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}cave_bg)"/>'
    b2 += '<path d="M18 150 Q40 42 110 42 Q178 42 195 150Z" fill="#52525b" stroke="#27272a" stroke-width="2"/>'
    b2 += '<path d="M58 150 Q75 74 110 74 Q145 74 162 150Z" fill="#09090b"/>'
    # Robber silhouette inside cave
    b2 += '<circle cx="110" cy="112" r="11" fill="#475569"/><path d="M92 150 Q110 122 128 150Z" fill="#475569"/>'
    b2 += '<path d="M196 150 V48" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>'
    b2 += '<circle cx="204" cy="44" r="28" fill="#4d7c0f"/>'
    b2 += draw_bird(212, 54, 1.0, '#ef4444', '#991b1b', flip=True, angry=True)
    b2 += pill(140, 22, "Near Robbers' Cave", 162, '#b4232c', '#b4232c', '#fff1f1', 12)
    save('cave_bird', 280, 150, b2, d2)

    # 3. Ashram bird (card 280x150)
    d3 = lgrad('ash_bg', '#dcfce7', '#bbf7d0')
    b3 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}ash_bg)"/>'
    b3 += '<rect x="42" y="76" width="84" height="60" fill="#fde68a" stroke="#92400e" stroke-width="2"/>'
    b3 += '<polygon points="32,78 84,42 136,78" fill="#b45309" stroke="#78350f" stroke-width="2"/>'
    b3 += '<rect x="74" y="102" width="20" height="34" fill="#78350f"/>'
    # Wise rishi meditating
    b3 += '<circle cx="164" cy="108" r="10" fill="#f59e0b"/><path d="M148 136 Q164 116 180 136Z" fill="#ea580c"/>'
    b3 += '<path d="M158 114 q6 8 12 0" fill="#ffffff"/>'
    # Tree + kind bird
    b3 += '<path d="M224 142 V50" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>'
    b3 += '<circle cx="224" cy="46" r="28" fill="#22c55e"/>'
    b3 += draw_bird(212, 54, 1.0, '#3b82f6', '#1d4ed8', flip=True, angry=False)
    b3 += pill(140, 22, "Near Rishi's Ashram", 166, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    save('ashram_bird', 280, 150, b3, d3)

    # 4. King encounter (figure 640x220)
    d4 = lgrad('king_bg', '#fef3c7', '#fde68a')
    b4 = f'<rect x="6" y="6" width="628" height="208" rx="14" fill="url(#{PREFIX}king_bg)" stroke="#d97706" stroke-width="2"/>'
    # Left panel: Cave + scared king on horse
    b4 += '<rect x="18" y="18" width="294" height="184" rx="10" fill="#fff1f1" stroke="#b4232c" stroke-width="2"/>'
    b4 += '<path d="M36 180 Q60 112 104 112 Q148 112 164 180Z" fill="#52525b"/><path d="M65 180 Q80 132 104 132 Q128 132 142 180Z" fill="#18181b"/>'
    b4 += draw_bird(106, 78, 0.95, '#ef4444', '#991b1b', flip=False, angry=True)
    # Horse + King (simple expressive shapes)
    b4 += '<rect x="195" y="136" width="46" height="22" rx="8" fill="#92400e"/><path d="M200 158 v20 M210 158 v20 M228 158 v20 M236 158 v20" stroke="#78350f" stroke-width="3.5"/>'
    b4 += '<path d="M236 140 l14 -16 l8 6 l-10 16Z" fill="#92400e"/>'
    b4 += '<circle cx="216" cy="116" r="9" fill="#fed7aa"/><path d="M206 138 l6 -14 h12 l4 14Z" fill="#7c3aed"/>'
    b4 += '<polygon points="208,108 212,100 216,107 220,100 224,108" fill="#facc15"/>'
    b4 += pill(165, 38, 'Cave Bird: "Steal jewels & horse!"', 252, '#b4232c', '#b4232c', '#ffffff', 11)

    # Right panel: Ashram + welcoming bird + king
    b4 += '<rect x="328" y="18" width="294" height="184" rx="10" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2"/>'
    b4 += '<rect x="514" y="122" width="76" height="58" fill="#fde68a" stroke="#92400e" stroke-width="2"/>'
    b4 += '<polygon points="504,124 552,88 600,124" fill="#b45309"/>'
    b4 += draw_bird(525, 76, 0.95, '#3b82f6', '#1d4ed8', flip=True, angry=False)
    b4 += '<circle cx="404" cy="126" r="10" fill="#fed7aa"/><path d="M392 178 l4 -42 h16 l4 42Z" fill="#7c3aed"/>'
    b4 += '<polygon points="396,117 400,109 404,116 408,109 412,117" fill="#facc15"/>'
    b4 += pill(475, 38, 'Ashram Bird: "Please rest inside!"', 246, '#1f7a3a', '#1f7a3a', '#ffffff', 11)
    save('king_encounter', 640, 220, b4, d4)

    # 5. Company shapes character (figure 640x195)
    d5 = lgrad('mor_bg', '#f5f3ff', '#ede9fe')
    b5 = f'<rect x="6" y="6" width="628" height="183" rx="14" fill="url(#{PREFIX}mor_bg)" stroke="#6b3fa0" stroke-width="2"/>'
    b5 += pill(320, 32, 'Moral: Company Shapes Character', 300, '#6b3fa0', '#6b3fa0', '#ffffff', 14)
    # Left box
    b5 += '<rect x="28" y="58" width="265" height="114" rx="12" fill="#fff1f1" stroke="#b4232c" stroke-width="2.2"/>'
    b5 += draw_bird(84, 114, 1.0, '#ef4444', '#991b1b', flip=False, angry=True)
    b5 += '<text x="200" y="96" font-size="14" font-weight="700" fill="#b4232c" text-anchor="middle">Robbers Company</text>'
    b5 += '<text x="200" y="122" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Harsh, mean speech</text>'
    b5 += '<text x="200" y="144" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Talks of stealing</text>'
    # Right box
    b5 += '<rect x="347" y="58" width="265" height="114" rx="12" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2.2"/>'
    b5 += draw_bird(402, 114, 1.0, '#3b82f6', '#1d4ed8', flip=False, angry=False)
    b5 += '<text x="518" y="96" font-size="14" font-weight="700" fill="#1f7a3a" text-anchor="middle">Rishi Company</text>'
    b5 += '<text x="518" y="122" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Polite, kind speech</text>'
    b5 += '<text x="518" y="144" font-size="12.5" font-weight="500" fill="#1e293b" text-anchor="middle">Welcomes guests warmly</text>'
    save('company_moral', 640, 195, b5, d5)


def build_icons() -> None:
    # 1. mommy_bird
    save('mommy_bird', 120, 120,
         shadow() + draw_bird(54, 62, 1.65, '#f97316', '#c2410c', flip=False, angry=False))
    # 2. baby_birds
    save('baby_birds', 120, 120,
         shadow() + '<ellipse cx="60" cy="78" rx="38" ry="16" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         + draw_bird(43, 62, 0.85, '#60a5fa', '#2563eb', flip=False, angry=False)
         + draw_bird(76, 62, 0.85, '#34d399', '#059669', flip=True, angry=False))
    # 3. storm_tree
    save('storm_tree', 120, 120,
         shadow() + '<path d="M55 98 L66 56" stroke="#78350f" stroke-width="10" stroke-linecap="round"/>'
         '<circle cx="68" cy="48" r="24" fill="#16a34a" stroke="#14532d" stroke-width="2.2"/>'
         '<polygon points="34,20 26,42 36,42 28,64 46,38 37,38" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>')
    # 4. robbers_cave
    save('robbers_cave', 120, 120,
         shadow() + '<path d="M18 98 Q32 28 60 28 Q88 28 102 98Z" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<path d="M36 98 Q46 52 60 52 Q74 52 84 98Z" fill="#0f172a"/>'
         '<circle cx="60" cy="76" r="6" fill="#ef4444"/><path d="M50 94 Q60 82 70 94Z" fill="#ef4444"/>')
    # 5. rishi_ashram
    save('rishi_ashram', 120, 120,
         shadow() + '<rect x="30" y="54" width="60" height="44" rx="4" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>'
         '<polygon points="22,56 60,24 98,56" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="51" y="70" width="18" height="28" rx="2" fill="#78350f"/>')
    # 6. king_deer
    save('king_deer', 120, 120,
         shadow() + '<circle cx="44" cy="48" r="14" fill="#fed7aa" stroke="#78350f" stroke-width="2"/>'
         '<polygon points="32,36 37,24 44,34 51,24 56,36" fill="#facc15" stroke="#a16207" stroke-width="2"/>'
         '<path d="M28 96 l6 -34 h20 l6 34Z" fill="#7c3aed" stroke="#4c1d95" stroke-width="2"/>'
         '<ellipse cx="86" cy="78" rx="16" ry="11" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<circle cx="96" cy="60" r="8" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<path d="M94 52 l-4 -10 M98 52 l4 -10" stroke="#78350f" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
