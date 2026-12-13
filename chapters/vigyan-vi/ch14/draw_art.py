#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams for Vigyan VI Ch 14 (Water)."""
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
    # Hero: Full Water Cycle (Sun, Evaporation, Clouds, Rain, Mountains, Sea)
    bh = f'<rect width="720" height="230" fill="url(#ch14_sky)"/>'
    bh += '<circle cx="100" cy="48" r="26" fill="#ffd43b"/>'
    bh += '<polygon points="440,175 560,64 690,175" fill="#74c69d"/>'
    bh += '<rect x="0" y="168" width="460" height="62" fill="#339af0"/>'
    # Cloud
    bh += '<ellipse cx="420" cy="64" rx="70" ry="24" fill="#ffffff" stroke="#93c5fd" stroke-width="2.5"/>'
    bh += '<ellipse cx="380" cy="54" rx="40" ry="20" fill="#ffffff"/><ellipse cx="450" cy="54" rx="44" ry="22" fill="#ffffff"/>'
    # Rain drops + evap arrows
    for rx in (385, 415, 445):
        bh += f'<path d="M{rx} 95 v32" stroke="#1864ab" stroke-width="3" stroke-dasharray="5 4"/>'
    for ex in (140, 190, 240):
        bh += f'<path d="M{ex} 162 q-8 -18 0 -36 q8 -18 0 -34" stroke="#f59f00" stroke-width="2.5" fill="none"/>'
    bh += pill(190, 82, 'वाष्पीकरण', 120, '#b85c00')
    bh += pill(420, 32, 'संघनन व बादल', 140, '#1558b0')
    bh += pill(575, 195, 'भौम-जल व वर्षा', 155, '#1f7a3a')
    save('hero', 720, 230, bh, lgrad('ch14_sky', '#dbeafe', '#eff6ff'))

    # Diagram 1: Chilled Glass Condensation + Salt Pans
    bcg = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bcg += '<polygon points="105,46 195,46 180,142 120,142" fill="#bae6fd" stroke="#0284c7" stroke-width="3"/>'
    bcg += '<rect x="130" y="54" width="22" height="22" rx="4" fill="#fff"/><rect x="155" y="64" width="20" height="20" rx="4" fill="#fff"/>'
    for dx, dy in ((106, 76), (102, 108), (194, 72), (190, 106)):
        bcg += f'<circle cx="{dx}" cy="{dy}" r="4.5" fill="#1d4ed8"/>'
    bcg += pill(150, 162, 'ठंडे गिलास पर संघनन', 180, '#1558b0')
    bcg += '<ellipse cx="470" cy="116" rx="95" ry="26" fill="#bae6fd" stroke="#0284c7" stroke-width="2.5"/><polygon points="440,122 470,86 500,122" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
    bcg += pill(470, 162, 'सोडियम क्लोराइड (वाष्पन से नमक)', 225, '#b85c00')
    save('condensation_salt', 640, 190, bcg)

    # Diagram 2: Rooftop Rainwater Harvesting + Flood/Drought cards
    brh = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#ebfbee" stroke="#8ce99a" stroke-width="2"/>'
    brh += '<polygon points="85,78 195,42 305,78" fill="#e03131" stroke="#7f1d1d" stroke-width="2.5"/>'
    brh += '<rect x="105" y="78" width="180" height="72" fill="#fff7ed" stroke="#9c4221" stroke-width="2"/>'
    brh += '<path d="M295 78 v64 h60" stroke="#1558b0" stroke-width="6" fill="none"/>'
    brh += '<rect x="355" y="102" width="110" height="58" rx="8" fill="#93c5fd" stroke="#1558b0" stroke-width="2.5"/>'
    brh += pill(290, 174, 'छत से वर्षा जल संग्रहण (शुद्ध संचयन)', 270, '#1f7a3a')
    save('rain_harvest', 640, 200, brh)


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
