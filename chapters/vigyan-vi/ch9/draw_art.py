#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 9."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    (OUT / f'{name}.svg').write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>',
        encoding='utf-8',
    )


def lgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 165, col: str = '#1f7a3a') -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#fff" stroke="{col}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{text}</text>'
    )


def main() -> None:
    # Hero: Terrestrial (mountain + desert + forest) meets Aquatic pond ecosystem
    bh = f'<rect width="720" height="230" fill="url(#ch9_sky)"/>'
    bh += '<polygon points="0,150 110,68 220,150" fill="#74c69d"/><polygon points="150,150 265,78 360,150" fill="#52b788"/>'
    bh += '<path d="M0 150 H390 V230 H0Z" fill="#d8f3dc"/><path d="M390 150 Q555 135 720 155 V230 H390Z" fill="#74c0fc"/>'
    # Cactus in desert strip
    bh += '<rect x="300" y="96" width="18" height="62" rx="9" fill="#2b8a3e"/><path d="M300 124 h-16 v-20 M318 118 h16 v-18" stroke="#2b8a3e" stroke-width="8" fill="none" stroke-linecap="round"/>'
    # Tree + Deer left
    bh += '<rect x="145" y="135" width="14" height="44" fill="#78350f"/><circle cx="152" cy="116" r="32" fill="#2f9e44"/>'
    # Fish + lotus right
    bh += '<ellipse cx="560" cy="186" rx="34" ry="16" fill="#228be6"/><polygon points="594,186 614,172 614,200" fill="#1864ab"/><circle cx="542" cy="182" r="3.5" fill="#fff"/>'
    bh += '<circle cx="655" cy="48" r="24" fill="#ffd43b"/>'
    bh += pill(175, 42, 'स्थलीय आवास', 145, '#1f7a3a')
    bh += pill(550, 42, 'जलीय आवास', 140, '#1558b0')
    save('hero', 720, 230, bh, lgrad('ch9_sky', '#e7f5ff', '#d8f3dc'))

    # Card 1 & 2: Terrestrial vs Aquatic Habitat
    save('terrestrial_hab', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#ebfbee" stroke="#2f9e44" stroke-width="2"/>'
         '<path d="M16 112 Q80 65 148 92 T244 82 V126 H16Z" fill="#8ce99a"/>'
         '<rect x="70" y="68" width="10" height="40" fill="#78350f"/><circle cx="75" cy="58" r="24" fill="#2f9e44"/>'
         '<rect x="180" y="62" width="12" height="46" rx="6" fill="#40c057"/><circle cx="220" cy="44" r="14" fill="#facc15"/>'
         + pill(130, 24, 'स्थलीय: वन, मरुस्थल, पर्वत', 195, '#1f7a3a'))

    save('aquatic_hab', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#eef5ff" stroke="#1558b0" stroke-width="2"/>'
         '<path d="M16 64 Q80 54 140 66 T244 62 V126 H16Z" fill="#74c0fc"/>'
         '<ellipse cx="105" cy="96" rx="26" ry="12" fill="#1c7ed6"/><polygon points="130,96 146,86 146,106" fill="#1864ab"/>'
         '<path d="M180 120 q8 -24 2 -44 M200 120 q-6 -20 4 -40" stroke="#2b8a3e" stroke-width="4" fill="none"/>'
         + pill(130, 24, 'जलीय: नदी, झील, समुद्र', 185, '#1558b0'))

    # Diagram: Biotic vs Abiotic Ecosystem Components
    bec = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    bec += '<rect x="26" y="34" width="275" height="126" rx="12" fill="#ebfbee" stroke="#2f9e44" stroke-width="2.5"/>'
    bec += '<text x="163" y="64" font-size="16" font-weight="700" fill="#1f7a3a" text-anchor="middle">जैव घटक (सजीव)</text>'
    bec += '<text x="163" y="96" font-size="14" fill="#1e293b" text-anchor="middle">पेड़-पौधे तथा जन्तु</text>'
    bec += '<circle cx="115" cy="128" r="16" fill="#2b8a3e"/><ellipse cx="205" cy="128" rx="22" ry="12" fill="#e67700"/>'
    bec += '<rect x="339" y="34" width="275" height="126" rx="12" fill="#fff4e6" stroke="#b85c00" stroke-width="2.5"/>'
    bec += '<text x="476" y="64" font-size="16" font-weight="700" fill="#b85c00" text-anchor="middle">अजैव घटक (निर्जीव)</text>'
    bec += '<text x="476" y="96" font-size="14" fill="#1e293b" text-anchor="middle">चट्टान, मिट्टी, वायु, जल, सूर्य व ऊष्मा</text>'
    bec += '<circle cx="425" cy="128" r="14" fill="#fcc419"/><polygon points="480,140 500,114 522,140" fill="#94a3b8"/>'
    save('biotic_abiotic', 640, 190, bec)

    # Diagram: Respiration organisms (Earthworm skin, Fish gill, Leaf stomata)
    bre = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bre += '<path d="M58 100 Q110 78 160 100" stroke="#e03131" stroke-width="12" stroke-linecap="round" fill="none"/>'
    bre += pill(110, 144, 'केंचुआ : त्वचा द्वारा', 160, '#b4232c')
    bre += '<ellipse cx="320" cy="90" rx="44" ry="22" fill="#339af0"/><polygon points="364,90 386,74 386,106" fill="#1864ab"/><path d="M300 78 q8 12 0 24" stroke="#fff" stroke-width="3" fill="none"/>'
    bre += pill(325, 144, 'मछली : गिल द्वारा', 160, '#1558b0')
    bre += '<ellipse cx="525" cy="90" rx="42" ry="24" fill="#40c057" stroke="#2b8a3e" stroke-width="2.5"/><ellipse cx="525" cy="90" rx="8" ry="4" fill="#fff"/>'
    bre += pill(525, 144, 'पौधे : सूक्ष्म रन्ध्रों द्वारा', 175, '#1f7a3a')
    save('respiration', 640, 190, bre)

    # Small icons (rock, wind, plant, earthworm, sprout)
    save('rock', 120, 120, '<polygon points="20,92 38,44 74,36 102,68 96,96" fill="#94a3b8" stroke="#334155" stroke-width="3"/>')
    save('soil', 120, 120, '<path d="M18 92 Q60 40 102 92Z" fill="#a16207" stroke="#451a03" stroke-width="3"/>')
    save('sun', 120, 120, '<circle cx="60" cy="60" r="28" fill="#facc15" stroke="#ca8a04" stroke-width="3"/>')
    save('plant_ic', 120, 120, '<path d="M60 96 V40" stroke="#15803d" stroke-width="6"/><ellipse cx="44" cy="54" rx="18" ry="10" transform="rotate(-28 44 54)" fill="#22c55e"/><ellipse cx="76" cy="54" rx="18" ry="10" transform="rotate(28 76 54)" fill="#22c55e"/>')


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
