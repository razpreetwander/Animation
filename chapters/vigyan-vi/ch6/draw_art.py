#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams for Vigyan VI Ch 6."""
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
    # Hero: Farm seasons + blooming flower + ice melting -> water vapor
    bh = f'<rect width="720" height="230" fill="url(#ch6_sky)"/>'
    bh += '<path d="M0 165 Q240 120 480 158 T720 148 V230 H0Z" fill="#52b788"/>'
    # Field crop + falling leaves left
    bh += '<path d="M90 190 v-85" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>'
    bh += '<circle cx="90" cy="88" r="40" fill="#2f9e44"/><ellipse cx="148" cy="135" rx="9" ry="5" transform="rotate(28 148 135)" fill="#e67700"/><ellipse cx="132" cy="162" rx="9" ry="5" transform="rotate(-22 132 162)" fill="#d97706"/>'
    # Flower bloom center
    for ang in range(0, 360, 60):
        bh += f'<ellipse cx="330" cy="94" rx="16" ry="26" transform="rotate({ang} 330 112)" fill="#ff6b6b" stroke="#c92a2a" stroke-width="1.5"/>'
    bh += '<circle cx="330" cy="112" r="14" fill="#fcc419"/><path d="M330 126 v56" stroke="#2b8a3e" stroke-width="5"/>'
    # Heating flask -> expansion/evaporation right
    bh += '<path d="M530 158 L560 90 h24 l30 68 Z" fill="#e7f5ff" stroke="#1864ab" stroke-width="3"/>'
    bh += '<path d="M542 154 h60 l-10 -24 h-40 Z" fill="#74c0fc"/>'
    bh += '<path d="M555 170 q16 -14 32 0 q-16 14 -32 0" fill="#ef4444"/>'
    bh += pill(150, 42, 'मौसम व पौधों में परिवर्तन', 195, '#1f7a3a')
    bh += pill(572, 42, 'ऊष्मा, प्रसार व वाष्पन', 180, '#b85c00')
    save('hero', 720, 230, bh, lgrad('ch6_sky', '#ebfbee', '#a3e635'))

    # Reversible vs Irreversible Roti cards
    save('dough_roti', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#ebfbee" stroke="#2f9e44" stroke-width="2"/>'
         '<circle cx="72" cy="84" r="24" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
         '<path d="M110 84 h38 M142 78 l8 6 -8 6 M148 94 h-38 M116 100 l-8 -6 8 -6" stroke="#1f7a3a" stroke-width="2.5" fill="none"/>'
         '<ellipse cx="195" cy="86" rx="34" ry="20" fill="#fef08a" stroke="#ca8a04" stroke-width="2.5"/>'
         + pill(130, 24, 'उत्क्रमित (लोई ⇄ रोटी)', 185, '#1f7a3a'))

    save('baked_roti', 260, 140,
         '<rect x="6" y="6" width="248" height="128" rx="12" fill="#fff1f1" stroke="#b4232c" stroke-width="2"/>'
         '<ellipse cx="76" cy="86" rx="32" ry="20" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<circle cx="70" cy="82" r="4" fill="#78350f"/><circle cx="84" cy="90" r="3" fill="#78350f"/>'
         '<path d="M118 84 h32 M128 74 l18 20 M146 74 l-18 20" stroke="#b4232c" stroke-width="3"/>'
         '<circle cx="192" cy="86" r="24" fill="#fde68a" stroke="#9ca3af" stroke-width="2" stroke-dasharray="4 3"/>'
         + pill(130, 24, 'पकी रोटी -> लोई संभव नहीं', 195, '#b4232c'))

    # Expansion & Contraction diagram
    bex = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#fff9f0" stroke="#fdba74" stroke-width="2"/>'
    bex += '<rect x="50" y="64" width="210" height="32" rx="6" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>'
    bex += '<path d="M35 80 h-16 M275 80 h16" stroke="#b4232c" stroke-width="3.5"/>'
    bex += pill(155, 134, 'प्रसार (गर्म होने पर फैलना)', 200, '#b4232c')
    bex += '<rect x="395" y="68" width="150" height="24" rx="6" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
    bex += '<path d="M362 80 h26 M552 80 h26" stroke="#1558b0" stroke-width="3.5"/>'
    bex += pill(470, 134, 'संकुचन (ठंडा होने पर सिकुड़ना)', 225, '#1558b0')
    save('exp_cont', 640, 190, bex)

    # Periodic (Sunrise) vs Melting & Evaporation diagram
    bpe = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bpe += '<circle cx="140" cy="78" r="28" fill="#facc15"/><path d="M70 105 h140" stroke="#15803d" stroke-width="4"/>'
    bpe += pill(140, 142, 'आवर्ती: सूरज का उगना', 175, '#1558b0')
    bpe += '<rect x="290" y="62" width="46" height="44" rx="6" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/><path d="M348 84 h32" stroke="#0284c7" stroke-width="3"/>'
    bpe += '<ellipse cx="425" cy="96" rx="34" ry="12" fill="#38bdf8"/>'
    bpe += pill(365, 142, 'गलन (ठोस -> द्रव)', 160, '#6b3fa0')
    bpe += '<path d="M510 106 h76" stroke="#b85c00" stroke-width="3"/><path d="M535 98 q-6 -14 0 -28 M565 98 q-6 -14 0 -28" stroke="#0284c7" stroke-width="3" fill="none"/>'
    bpe += pill(548, 142, 'वाष्पन (जल -> वाष्प)', 160, '#b85c00')
    save('melting_evap', 640, 190, bpe)


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
