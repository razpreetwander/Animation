#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 3: The Shepherd's Treasure."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch3_'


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


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fde68a', '#fef9c3', 0, 1)
        + lgrad('hero_sand', '#fcd34d', '#d97706')
        + lgrad('hero_box', '#64748b', '#334155')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    b += '<circle cx="620" cy="48" r="24" fill="#fbbf24" stroke="#d97706" stroke-width="2"/>'
    # Desert/Iranian hills & palace silhouette
    b += f'<path d="M0 158 Q180 120 380 156 T720 140 V230 H0Z" fill="url(#{PREFIX}hero_sand)"/>'
    b += '<path d="M0 190 Q240 165 480 188 T720 176 V230 H0Z" fill="#b45309"/>'
    # Left: Shepherd cave & flock
    b += '<path d="M30 202 Q60 105 112 105 Q162 105 182 202Z" fill="#78716c" stroke="#44403c" stroke-width="2"/>'
    b += '<path d="M68 202 Q84 138 112 138 Q138 138 150 202Z" fill="#292524"/>'
    # Shepherd figure
    b += '<circle cx="195" cy="138" r="11" fill="#fed7aa"/><path d="M180 200 l6 -48 h18 l6 48Z" fill="#a16207" stroke="#451a03" stroke-width="1.8"/>'
    b += '<path d="M182 132 Q195 118 208 132Z" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>'
    b += '<line x1="216" y1="126" x2="216" y2="202" stroke="#78350f" stroke-width="3.5" stroke-linecap="round"/>'
    # Grazing sheep
    for sx in (242, 276):
        b += f'<ellipse cx="{sx}" cy="186" rx="14" ry="9" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>'
        b += f'<circle cx="{sx+12}" cy="182" r="5" fill="#1e293b"/>'
    # Center-right: Open Iron Box revealing Old Blanket (not jewels!)
    b += f'<rect x="348" y="138" width="96" height="58" rx="6" fill="url(#{PREFIX}hero_box)" stroke="#1e293b" stroke-width="2.5"/>'
    b += '<polygon points="344,138 358,108 450,108 444,138" fill="#475569" stroke="#1e293b" stroke-width="2.2"/>'
    b += '<rect x="366" y="128" width="60" height="22" rx="6" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b += '<line x1="376" y1="135" x2="416" y2="135" stroke="#fca5a5" stroke-width="2.5"/>'
    # Right: Palace dome & crown
    b += '<rect x="520" y="134" width="128" height="68" fill="#fef3c7" stroke="#b45309" stroke-width="2.2"/>'
    b += '<path d="M548 134 Q584 82 620 134Z" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
    b += '<rect x="568" y="160" width="32" height="42" rx="14" fill="#78350f"/>'
    # Pills
    b += pill(145, 30, 'Humble Shepherd', 152, '#b85c00', '#b85c00', '#fff6e8', 13)
    b += pill(396, 30, 'Box Held Old Blanket', 174, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b += pill(600, 30, 'Rewarded for Wisdom', 170, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Shepherd village (card 280x150)
    d1 = lgrad('sv_bg', '#dbeafe', '#eff6ff')
    b1 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}sv_bg)"/>'
    b1 += '<rect y="112" width="280" height="38" fill="#fde68a"/>'
    b1 += '<path d="M24 126 Q52 62 90 62 Q128 62 146 126Z" fill="#78716c"/>'
    b1 += '<path d="M56 126 Q72 86 90 86 Q108 86 120 126Z" fill="#292524"/>'
    b1 += '<circle cx="176" cy="74" r="11" fill="#fed7aa"/><path d="M162 122 l6 -36 h16 l6 36Z" fill="#b45309"/>'
    b1 += '<circle cx="222" cy="82" r="9" fill="#fed7aa"/><path d="M210 122 l5 -30 h14 l5 30Z" fill="#2563eb"/>'
    b1 += pill(140, 22, 'Wise & Helpful Shepherd', 188, '#1558b0', '#1558b0', '#ffffff', 12)
    save('shepherd_village', 280, 150, b1, d1)

    # 2. King mule visit (card 280x150)
    d2 = lgrad('km_bg', '#fef3c7', '#fffbeb')
    b2 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}km_bg)"/>'
    b2 += '<rect y="114" width="280" height="36" fill="#d97706"/>'
    # Mule + disguised king
    b2 += '<ellipse cx="116" cy="96" rx="26" ry="13" fill="#78716c" stroke="#292524" stroke-width="1.8"/>'
    b2 += '<path d="M98 108 v16 M106 108 v16 M126 108 v16 M134 108 v16" stroke="#44403c" stroke-width="3"/>'
    b2 += '<circle cx="144" cy="82" r="8" fill="#78716c"/><path d="M140 74 l-3 -10 M146 74 l3 -10" stroke="#44403c" stroke-width="2.5"/>'
    b2 += '<circle cx="114" cy="68" r="10" fill="#fed7aa"/><path d="M104 86 l4 -12 h12 l4 12Z" fill="#475569"/>'
    # Campfire outside cave
    b2 += '<polygon points="205,116 215,92 225,116" fill="#f97316"/><polygon points="210,116 215,100 220,116" fill="#fde047"/>'
    b2 += pill(140, 22, 'Disguised King on Mule', 188, '#b85c00', '#b85c00', '#ffffff', 12)
    save('king_mule_visit', 280, 150, b2, d2)

    # 3. Royal recognition (figure 640x200)
    d3 = lgrad('rr_bg', '#eefaf0', '#dcfce7')
    b3 = f'<rect x="6" y="6" width="628" height="188" rx="14" fill="url(#{PREFIX}rr_bg)" stroke="#1f7a3a" stroke-width="2"/>'
    b3 += '<circle cx="146" cy="88" r="15" fill="#fed7aa"/><path d="M126 176 l6 -70 h28 l6 70Z" fill="#a16207" stroke="#451a03" stroke-width="2"/>'
    b3 += '<circle cx="304" cy="82" r="15" fill="#fed7aa"/><path d="M284 176 l6 -76 h28 l6 76Z" fill="#7c3aed" stroke="#4c1d95" stroke-width="2"/>'
    b3 += '<polygon points="292,69 298,57 304,67 310,57 316,69" fill="#facc15" stroke="#a16207" stroke-width="1.5"/>'
    # Scroll of governorship
    b3 += '<rect x="218" y="106" width="36" height="24" rx="4" fill="#fef3c7" stroke="#b45309" stroke-width="2"/>'
    b3 += leader(162, 74, 480, 56, '#1f7a3a')
    b3 += pill(495, 56, 'Recognized "Your Majesty"', 206, '#1f7a3a', '#1f7a3a', '#ffffff', 12)
    b3 += leader(320, 82, 480, 108, '#6b3fa0')
    b3 += pill(495, 108, 'King Delighted by Wisdom', 206, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    b3 += pill(495, 158, 'Appointed District Governor', 210, '#1558b0', '#1558b0', '#eef5ff', 12)
    save('royal_recognition', 640, 200, b3, d3)

    # 4. Jealous governors (card 280x150)
    d4 = lgrad('jg_bg', '#fff1f1', '#ffe4e6')
    b4 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}jg_bg)"/>'
    b4 += '<circle cx="72" cy="76" r="12" fill="#fed7aa"/><path d="M56 134 l6 -44 h20 l6 44Z" fill="#dc2626"/>'
    b4 += '<circle cx="122" cy="76" r="12" fill="#fed7aa"/><path d="M106 134 l6 -44 h20 l6 44Z" fill="#991b1b"/>'
    b4 += '<rect x="176" y="88" width="66" height="44" rx="5" fill="#475569" stroke="#1e293b" stroke-width="2"/>'
    b4 += '<text x="209" y="114" font-size="11" font-weight="700" fill="#fde047" text-anchor="middle">TAX?</text>'
    b4 += pill(140, 22, 'Jealous Governors Spread Rumors', 240, '#b4232c', '#b4232c', '#ffffff', 11)
    save('jealous_governors', 280, 150, b4, d4)

    # 5. Palace summons (card 280x150)
    d5 = lgrad('ps_bg', '#fef3c7', '#fde68a')
    b5 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}ps_bg)"/>'
    b5 += '<rect x="150" y="64" width="104" height="72" fill="#fffbeb" stroke="#b45309" stroke-width="2"/>'
    b5 += '<path d="M174 64 Q202 32 230 64Z" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
    b5 += '<rect x="190" y="96" width="24" height="40" rx="10" fill="#78350f"/>'
    b5 += '<circle cx="74" cy="78" r="12" fill="#fed7aa"/><path d="M58 136 l6 -44 h20 l6 44Z" fill="#7c3aed"/>'
    b5 += '<polygon points="64,67 69,58 74,66 79,58 84,67" fill="#facc15"/>'
    b5 += '<path d="M104 96 H140" stroke="#b4232c" stroke-width="3" stroke-dasharray="4 3"/>'
    b5 += pill(140, 22, 'Summoned to King Palace', 202, '#b4232c', '#b4232c', '#ffffff', 12)
    save('palace_summons', 280, 150, b5, d5)

    # 6. Iron box reveal (figure 640x215)
    d6 = lgrad('ib_bg', '#f6f0ff', '#ede9fe')
    b6 = f'<rect x="6" y="6" width="628" height="203" rx="14" fill="url(#{PREFIX}ib_bg)" stroke="#6b3fa0" stroke-width="2"/>'
    # Camel silhouette on left
    b6 += '<ellipse cx="78" cy="148" rx="32" ry="18" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
    b6 += '<path d="M62 132 Q78 112 94 132Z" fill="#b45309"/>'
    b6 += '<path d="M106 144 l14 -24 l12 2" stroke="#d97706" stroke-width="9" fill="none" stroke-linecap="round"/>'
    b6 += '<path d="M56 164 v26 M70 164 v26 M88 164 v26 M100 164 v26" stroke="#78350f" stroke-width="3.5"/>'
    # Center: Open iron box with folded old blanket
    b6 += '<rect x="195" y="122" width="124" height="68" rx="7" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
    b6 += '<polygon points="190,122 208,82 328,82 318,122" fill="#64748b" stroke="#1e293b" stroke-width="2.5"/>'
    b6 += '<rect x="218" y="106" width="78" height="30" rx="8" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b6 += '<line x1="230" y1="116" x2="284" y2="116" stroke="#fecaca" stroke-width="3"/>'
    b6 += '<line x1="230" y1="125" x2="284" y2="125" stroke="#fecaca" stroke-width="3"/>'
    # Labels with leader lines
    b6 += leader(102, 130, 465, 50, '#b85c00')
    b6 += pill(490, 50, 'Tied on Camel Back', 180, '#b85c00', '#b85c00', '#fff6e8', 12)
    b6 += leader(257, 118, 465, 102, '#b4232c')
    b6 += pill(490, 102, 'Revealed: An Old Blanket', 200, '#b4232c', '#b4232c', '#fff1f1', 12)
    b6 += pill(490, 158, 'Humility & Honesty Rewarded', 224, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    save('iron_box_reveal', 640, 215, b6, d6)


def build_icons() -> None:
    # 1. shepherd
    save('shepherd', 120, 120,
         shadow() + '<circle cx="56" cy="40" r="14" fill="#fed7aa" stroke="#78350f" stroke-width="2"/>'
         '<path d="M40 34 Q56 18 72 34Z" fill="#ffffff" stroke="#64748b" stroke-width="1.8"/>'
         '<path d="M36 98 l6 -44 h28 l6 44Z" fill="#a16207" stroke="#451a03" stroke-width="2"/>'
         '<line x1="86" y1="26" x2="86" y2="100" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>')
    # 2. sheep_flock
    save('sheep_flock', 120, 120,
         shadow() + '<ellipse cx="56" cy="68" rx="28" ry="20" fill="#ffffff" stroke="#64748b" stroke-width="2.5"/>'
         '<circle cx="42" cy="54" r="10" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
         '<circle cx="62" cy="50" r="11" fill="#ffffff" stroke="#64748b" stroke-width="2"/>'
         '<circle cx="84" cy="62" r="11" fill="#1e293b"/>'
         '<path d="M42 86 v12 M52 86 v12 M66 86 v12 M74 86 v12" stroke="#1e293b" stroke-width="3"/>')
    # 3. king_disguise
    save('king_disguise', 120, 120,
         shadow() + '<circle cx="60" cy="42" r="14" fill="#fed7aa" stroke="#4c1d95" stroke-width="2"/>'
         '<polygon points="44,30 52,18 60,28 68,18 76,30" fill="#facc15" stroke="#a16207" stroke-width="2"/>'
         '<path d="M36 98 l8 -42 h32 l8 42Z" fill="#7c3aed" stroke="#4c1d95" stroke-width="2"/>')
    # 4. governor_seal
    save('governor_seal', 120, 120,
         shadow() + '<rect x="28" y="28" width="64" height="68" rx="8" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
         '<line x1="40" y1="46" x2="80" y2="46" stroke="#92400e" stroke-width="3"/>'
         '<line x1="40" y1="58" x2="80" y2="58" stroke="#92400e" stroke-width="3"/>'
         '<circle cx="60" cy="78" r="10" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>')
    # 5. camel_box
    save('camel_box', 120, 120,
         shadow() + '<rect x="26" y="42" width="68" height="48" rx="6" fill="#475569" stroke="#1e293b" stroke-width="3"/>'
         '<line x1="26" y1="60" x2="94" y2="60" stroke="#94a3b8" stroke-width="3"/>'
         '<rect x="54" y="54" width="12" height="16" rx="2" fill="#facc15" stroke="#78350f" stroke-width="2"/>')
    # 6. old_blanket
    save('old_blanket', 120, 120,
         shadow() + '<rect x="24" y="46" width="72" height="44" rx="10" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<line x1="34" y1="58" x2="86" y2="58" stroke="#fecaca" stroke-width="3"/>'
         '<line x1="34" y1="70" x2="86" y2="70" stroke="#fecaca" stroke-width="3"/>'
         '<line x1="34" y1="80" x2="86" y2="80" stroke="#fecaca" stroke-width="3"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
