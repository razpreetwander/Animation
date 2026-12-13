#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams for Vigyan VI Ch 15 (Air Around Us)."""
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


def pill(x: float, y: float, text: str, w: float = 165, col: str = '#1558b0') -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#fff" stroke="{col}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{text}</text>'
    )


def main() -> None:
    # Hero: Windmill + Atmosphere curve + Mountain climber + Moving air
    bh = f'<rect width="720" height="230" fill="url(#ch15_sky)"/>'
    bh += '<path d="M0 175 Q180 120 360 170 T720 155 V230 H0Z" fill="#74c69d"/>'
    # Mountain + oxygen cylinder climber on left
    bh += '<polygon points="45,180 140,70 235,180" fill="#64748b"/>'
    bh += '<polygon points="114,100 140,70 166,100 150,94 140,104 128,94" fill="#ffffff"/>'
    # Windmill on right
    bh += '<path d="M530 185 L546 95 h12 l16 90 Z" fill="#f8f9fa" stroke="#334155" stroke-width="2.5"/>'
    for ang in (0, 90, 180, 270):
        bh += f'<rect x="548" y="42" width="8" height="48" rx="4" transform="rotate({ang+25} 552 95)" fill="#3b82f6" stroke="#1e3a8a" stroke-width="1.5"/>'
    bh += '<circle cx="552" cy="95" r="8" fill="#1e293b"/>'
    # Air streams center
    for y in (72, 96, 120):
        bh += f'<path d="M270 {y} h165 a12 12 0 1 0 -12 -12" stroke="#0284c7" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    bh += pill(355, 38, 'वायुमंडल, पवन और गैस संघटन', 225, '#1558b0')
    save('hero', 720, 230, bh, lgrad('ch15_sky', '#e0f2fe', '#bae6fd'))

    # Diagram 1: 5 Atmosphere Layers + Air Composition Breakdown
    bat = '<rect x="8" y="8" width="624" height="204" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    layers = [
        (30, '#e0e7ff', '#3730a3', '5. बाह्य मंडल (Exosphere)'),
        (64, '#dbeafe', '#1d4ed8', '4. आयन मंड (Thermosphere)'),
        (98, '#d8f3dc', '#15803d', '3. मध्यमंडल (Mesosphere)'),
        (132, '#fef9c3', '#a16207', '2. समताप मंडल (Stratosphere)'),
        (166, '#fee2e2', '#b91c1c', '1. क्षोभ मंडल (Troposphere)'),
    ]
    for ly, bg, col, lbl in layers:
        bat += f'<rect x="24" y="{ly}" width="295" height="28" rx="8" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        bat += f'<text x="171" y="{ly+19}" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{lbl}</text>'
    # Composition bars on right
    bat += '<rect x="342" y="30" width="272" height="164" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2"/>'
    bat += '<text x="478" y="56" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">वायुमंडल का संघटन</text>'
    bars = [
        (78, 'नाइट्रोजन (N2): 78%', 180, '#2563eb'),
        (108, 'ऑक्सीजन (O2): 21%', 95, '#16a34a'),
        (138, 'आर्गन (Ar): 0.93%', 42, '#d97706'),
        (168, 'CO2 (0.03%) + अन्य 0.04%', 28, '#9333ea'),
    ]
    for by, blbl, bw, bcol in bars:
        bat += f'<rect x="360" y="{by}" width="{bw}" height="18" rx="5" fill="{bcol}"/><text x="360" y="{by-4}" font-size="11.5" font-weight="700" fill="#1e293b">{blbl}</text>'
    save('atmosphere_comp', 640, 220, bat)

    # Diagram 2: Windmill + Weathercock + Soil Organisms & Burning Needs O2
    bwi = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#ebfbee" stroke="#8ce99a" stroke-width="2"/>'
    # Windmill + bulb (electricity)
    bwi += '<path d="M105 130 L114 68 h8 l9 62 Z" fill="#fff" stroke="#1e3a8a" stroke-width="2"/>'
    for a in (0, 90, 180, 270):
        bwi += f'<rect x="115" y="34" width="6" height="34" rx="3" transform="rotate({a+20} 118 68)" fill="#2563eb"/>'
    bwi += '<circle cx="178" cy="86" r="16" fill="#fef08a" stroke="#ca8a04" stroke-width="2.5"/>'
    bwi += pill(140, 156, 'पवन चक्की -> विद्युत', 165, '#1558b0')
    # Soil holes & air
    bwi += '<rect x="275" y="64" width="120" height="66" rx="8" fill="#a16207"/>'
    for hx in (300, 335, 368):
        bwi += f'<path d="M{hx} 64 v46" stroke="#fef3c7" stroke-width="5" stroke-dasharray="4 3"/>'
    bwi += pill(335, 156, 'मिट्टी छिद्र में वायु', 155, '#b85c00')
    # Burning candle (O2)
    bwi += '<rect x="515" y="74" width="24" height="54" fill="#fff" stroke="#475569" stroke-width="2"/><path d="M527 72 q-8 -16 0 -24 q8 8 0 24" fill="#f97316"/>'
    bwi += pill(527, 156, 'जलने के लिए ऑक्सीजन', 170, '#b4232c')
    save('air_uses', 640, 190, bwi)


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
