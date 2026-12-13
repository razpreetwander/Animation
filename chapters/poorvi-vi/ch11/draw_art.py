#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG artwork for Poorvi (VI) Ch 11: The Winner."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'poorvi_ch11_'


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(svgname: str, gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    full_id = f'{PREFIX}{svgname}_{gid}'
    return (
        f'<linearGradient id="{full_id}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def gid_ref(svgname: str, gid: str) -> str:
    return f'url(#{PREFIX}{svgname}_{gid})'


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    s = 'hero'
    defs = (
        lgrad(s, 'sky', '#1e3a8a', '#0f172a')
        + lgrad(s, 'grass', '#15803d', '#064e3b')
        + lgrad(s, 'creek', '#38bdf8', '#0284c7')
    )
    b = f'<rect width="720" height="230" fill="{gid_ref(s, "sky")}"/>'
    # Twilight stars & crescent moon
    for sx, sy, sr in ((95, 36, 2), (165, 58, 1.8), (275, 32, 2.2), (430, 44, 1.8), (520, 28, 2.5), (610, 56, 2)):
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fef08a"/>'
    b += '<circle cx="628" cy="48" r="22" fill="#fde047"/>'
    b += '<circle cx="638" cy="42" r="20" fill="#172554"/>'

    # Rolling neighbour's field
    b += f'<path d="M0 144 Q180 116 360 142 T720 130 V230 H0Z" fill="{gid_ref(s, "grass")}"/>'
    # Winding creek on left-center
    b += f'<path d="M120 230 Q180 185 150 150 Q195 148 218 152 Q245 186 215 230Z" fill="{gid_ref(s, "creek")}" opacity="0.9"/>'

    # Dark creeping trees silhouettes on both edges
    for tx, th in ((42, 86), (92, 72), (620, 78), (676, 92)):
        b += f'<rect x="{tx-6}" y="{146-th*0.45:.0f}" width="12" height="{th*0.45:.0f}" fill="#1e293b"/>'
        b += f'<circle cx="{tx}" cy="{140-th*0.55:.0f}" r="{th*0.36:.0f}" fill="#0f172a" stroke="#1e293b" stroke-width="2"/>'

    # Ball on the cool grass + running motion dashes
    b += '<path d="M295 178 Q350 132 415 174" fill="none" stroke="#fde047" stroke-width="2.5" stroke-dasharray="5 4"/>'
    b += '<circle cx="422" cy="176" r="18" fill="#f97316" stroke="#ffffff" stroke-width="2.5"/>'
    b += '<path d="M404 176 H440 M422 158 V194" stroke="#ffffff" stroke-width="1.8"/>'

    # Silhouetted joyful children playing
    for cx, cy in ((306, 152), (344, 156)):
        b += f'<circle cx="{cx}" cy="{cy-22}" r="9" fill="#fde68a"/>'
        b += f'<line x1="{cx}" y1="{cy-13}" x2="{cx}" y2="{cy+8}" stroke="#fde68a" stroke-width="4" stroke-linecap="round"/>'
        b += f'<line x1="{cx-10}" y1="{cy-4}" x2="{cx+10}" y2="{cy-10}" stroke="#fde68a" stroke-width="3" stroke-linecap="round"/>'
        b += f'<line x1="{cx}" y1="{cy+8}" x2="{cx-8}" y2="{cy+22}" stroke="#fde68a" stroke-width="3.5" stroke-linecap="round"/>'
        b += f'<line x1="{cx}" y1="{cy+8}" x2="{cx+9}" y2="{cy+20}" stroke="#fde68a" stroke-width="3.5" stroke-linecap="round"/>'

    # Hero pills
    b += pill(178, 38, 'Beside the Creek', 150, '#1e3a8a', '#60a5fa', '#eff6ff', 13)
    b += pill(360, 32, 'Blue Dark to Black', 166, '#6b21a8', '#c084fc', '#faf5ff', 13)
    b += pill(532, 38, 'Night Wins!', 126, '#9a3412', '#fb923c', '#fff7ed', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Evening Play Progression
    s1 = 'twilight_flow'
    b1 = '<rect x="8" y="8" width="664" height="194" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    stages = [
        (92, '1. Evening Play', 'Field by the creek', 'Children play ball', '#1f7a3a', '#eefaf0'),
        (258, '2. Fast Speed', "Can't catch breath", 'Short broken lines', '#b85c00', '#fff6e8'),
        (424, '3. Twilight Fades', 'Blue dark to black', 'Cold grass, close trees', '#6b3fa0', '#f6f0ff'),
        (588, "4. Game's Over", 'Night wins!', 'Darkness ends play', '#1558b0', '#e0f2fe'),
    ]
    for i, (sx, title, l1, l2, col, bg) in enumerate(stages):
        b1 += f'<rect x="{sx-74}" y="30" width="148" height="146" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b1 += f'<text x="{sx}" y="60" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        b1 += f'<text x="{sx}" y="98" font-size="12" font-weight="700" fill="#1e293b" text-anchor="middle">{l1}</text>'
        b1 += f'<text x="{sx}" y="128" font-size="11.5" fill="#334155" text-anchor="middle">{l2}</text>'
        if i < 3:
            b1 += f'<line x1="{sx+76}" y1="103" x2="{sx+88}" y2="103" stroke="#475569" stroke-width="2.5"/>'
            b1 += f'<polygon points="{sx+86},98 {sx+94},103 {sx+86},108" fill="#475569"/>'
    save('twilight_flow', 680, 210, b1, '')

    # 2. Poetic Devices & Enjambment Layout
    s2 = 'poetic_devices'
    b2 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#f6f0ff" stroke="#d8b4fe" stroke-width="2"/>'
    # Left box: Personification & Imagery
    b2 += '<rect x="24" y="24" width="380" height="86" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2.2"/>'
    b2 += '<text x="214" y="48" font-size="14" font-weight="700" fill="#6b3fa0" text-anchor="middle">Personification</text>'
    b2 += '<text x="214" y="72" font-size="12.5" fill="#1e293b" text-anchor="middle">"Night wins!" &amp; "trees creep close"</text>'
    b2 += '<text x="214" y="94" font-size="11.5" fill="#475569" text-anchor="middle">Non-human things given human action/winning</text>'
    b2 += '<rect x="24" y="124" width="380" height="86" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2.2"/>'
    b2 += '<text x="214" y="148" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">Visual &amp; Touch Imagery</text>'
    b2 += '<text x="214" y="172" font-size="12.5" fill="#1e293b" text-anchor="middle">Sky: blue dark to black | Cold grass aches feet</text>'
    b2 += '<text x="214" y="194" font-size="11.5" fill="#475569" text-anchor="middle">Free verse (no regular end-rhyme)</text>'
    # Right box: Short Line Breaks / Enjambment
    b2 += '<rect x="424" y="24" width="232" height="186" rx="12" fill="#fff6e8" stroke="#b85c00" stroke-width="2.2"/>'
    b2 += '<text x="540" y="48" font-size="14" font-weight="700" fill="#b85c00" text-anchor="middle">Short Line Breaks</text>'
    words = ['I', "can't", 'even', 'catch', 'my', 'breath.']
    for idx, w in enumerate(words):
        b2 += f'<text x="{490 + idx*12}" y="{78 + idx*20}" font-size="13" font-weight="700" fill="#1e293b">{w}</text>'
    b2 += '<text x="540" y="198" font-size="11" fill="#9a3412" text-anchor="middle">Imitates breathless pauses</text>'
    save('poetic_devices', 680, 240, b2, '')

    # 3. Water Bodies Word Web
    s3 = 'water_web'
    d3 = lgrad(s3, 'bg', '#e0f2fe', '#bae6fd')
    b3 = f'<rect x="8" y="8" width="664" height="224" rx="14" fill="{gid_ref(s3, "bg")}" stroke="#38bdf8" stroke-width="2"/>'
    satellites = [
        (140, 56, 'River'),
        (340, 44, 'Stream'),
        (540, 56, 'Lake'),
        (140, 184, 'Pond'),
        (340, 196, 'Sea'),
        (540, 184, 'Ocean'),
    ]
    for sx, sy, lbl in satellites:
        b3 += f'<line x1="340" y1="120" x2="{sx}" y2="{sy}" stroke="#0284c7" stroke-width="2.8" stroke-dasharray="5 3"/>'
        b3 += pill(sx, sy, lbl, 120, '#0369a1', '#0284c7', '#ffffff', 14)
    b3 += '<ellipse cx="340" cy="120" rx="108" ry="34" fill="#0369a1" stroke="#ffffff" stroke-width="3"/>'
    b3 += '<text x="340" y="116" font-size="15" font-weight="700" fill="#ffffff" text-anchor="middle">Water Bodies</text>'
    b3 += '<text x="340" y="136" font-size="12" fill="#bae6fd" text-anchor="middle">(from "Creek")</text>'
    save('water_web', 680, 240, b3, d3)


def build_cards() -> None:
    # 4 Sport Riddle Cards
    # 1. Football
    s = 'card_football'
    d = lgrad(s, 'bg', '#eefaf0', '#bbf7d0')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<rect x="130" y="54" width="76" height="54" fill="none" stroke="#1e293b" stroke-width="3"/>'
    b += '<circle cx="80" cy="88" r="24" fill="#ffffff" stroke="#0f172a" stroke-width="2.5"/>'
    b += '<polygon points="80,74 90,82 86,94 74,94 70,82" fill="#0f172a"/>'
    b += pill(120, 24, 'Riddle 1: Football', 150, '#1f7a3a', '#16a34a', '#ffffff', 12)
    save('card_football', 240, 140, b, d)

    # 2. Kabaddi
    s = 'card_kabaddi'
    d = lgrad(s, 'bg', '#fff6e8', '#fed7aa')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<line x1="120" y1="48" x2="120" y2="122" stroke="#b45309" stroke-width="3" stroke-dasharray="5 3"/>'
    b += '<circle cx="80" cy="78" r="12" fill="#ea580c"/><path d="M62 110 Q80 88 98 110" fill="none" stroke="#ea580c" stroke-width="4"/>'
    b += '<circle cx="160" cy="78" r="12" fill="#1d4ed8"/><path d="M142 110 Q160 88 178 110" fill="none" stroke="#1d4ed8" stroke-width="4"/>'
    b += pill(120, 24, 'Riddle 2: Kabaddi', 150, '#9a3412', '#ea580c', '#ffffff', 12)
    save('card_kabaddi', 240, 140, b, d)

    # 3. Swimming
    s = 'card_swimming'
    d = lgrad(s, 'bg', '#e0f2fe', '#bae6fd')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<path d="M24 88 Q54 74 84 88 T144 88 T204 88 V124 H24Z" fill="#0284c7" opacity="0.8"/>'
    b += '<circle cx="106" cy="72" r="11" fill="#fde68a" stroke="#92400e" stroke-width="2"/>'
    b += '<path d="M74 78 Q106 54 144 76" fill="none" stroke="#1e293b" stroke-width="4" stroke-linecap="round"/>'
    b += pill(120, 24, 'Riddle 3: Swimming', 160, '#1558b0', '#0284c7', '#ffffff', 12)
    save('card_swimming', 240, 140, b, d)

    # 4. Yoga
    s = 'card_yoga'
    d = lgrad(s, 'bg', '#f6f0ff', '#e9d5ff')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    b += '<ellipse cx="120" cy="112" rx="68" ry="12" fill="#7c3aed" opacity="0.35"/>'
    b += '<circle cx="120" cy="60" r="11" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
    b += '<path d="M120 71 V96 M94 86 L120 76 L146 86 M96 110 L120 96 L144 110" fill="none" stroke="#6b21a8" stroke-width="4" stroke-linecap="round"/>'
    b += pill(120, 24, 'Riddle 4: Yoga', 140, '#6b3fa0', '#9333ea', '#ffffff', 12)
    save('card_yoga', 240, 140, b, d)


def build_icons() -> None:
    # Indigenous games icons for Section 13
    # 1. Kho-kho
    s = 'kho_kho'
    save(s, 120, 120,
         shadow()
         + '<line x1="20" y1="88" x2="100" y2="88" stroke="#16a34a" stroke-width="4"/>'
         + '<rect x="24" y="34" width="8" height="54" rx="3" fill="#b45309"/>'
         + '<rect x="88" y="34" width="8" height="54" rx="3" fill="#b45309"/>'
         + '<circle cx="60" cy="48" r="10" fill="#2563eb"/><path d="M44 76 Q60 56 76 76" fill="none" stroke="#2563eb" stroke-width="4"/>')

    # 2. Kabaddi
    s = 'kabaddi'
    save(s, 120, 120,
         shadow()
         + '<line x1="60" y1="26" x2="60" y2="96" stroke="#b45309" stroke-width="3" stroke-dasharray="4 3"/>'
         + '<circle cx="38" cy="52" r="10" fill="#ea580c"/><circle cx="82" cy="52" r="10" fill="#1d4ed8"/>'
         + '<path d="M26 84 Q38 62 50 84" fill="none" stroke="#ea580c" stroke-width="4"/>'
         + '<path d="M70 84 Q82 62 94 84" fill="none" stroke="#1d4ed8" stroke-width="4"/>')

    # 3. Gilli-danda
    s = 'gilli_danda'
    save(s, 120, 120,
         shadow()
         + '<rect x="26" y="58" width="68" height="10" rx="5" transform="rotate(-24 60 63)" fill="#b45309" stroke="#451a03" stroke-width="2.5"/>'
         + '<polygon points="62,36 86,30 82,42" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>')

    # 4. Seven-stones (Pitthu)
    s = 'seven_stones'
    stones = ''.join(
        f'<rect x="{42+i*1.5}" y="{84-i*8}" width="{36-i*3}" height="7" rx="3" fill="#94a3b8" stroke="#334155" stroke-width="1.5"/>'
        for i in range(7)
    )
    save(s, 120, 120, shadow() + stones + '<circle cx="88" cy="78" r="10" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_cards()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
