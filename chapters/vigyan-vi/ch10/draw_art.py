#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 10."""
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
    # Hero: Road train/car, river boat, airplane + meter ruler
    bh = f'<rect width="720" height="230" fill="url(#ch10_sky)"/>'
    bh += '<rect x="0" y="138" width="720" height="92" fill="#475569"/>'
    bh += '<path d="M0 175 H720" stroke="#facc15" stroke-width="4" stroke-dasharray="16 14"/>'
    # Car
    bh += '<rect x="85" y="128" width="110" height="36" rx="10" fill="#ef4444"/><rect x="108" y="106" width="60" height="26" rx="6" fill="#fca5a5"/>'
    bh += '<circle cx="110" cy="164" r="13" fill="#1e293b"/><circle cx="170" cy="164" r="13" fill="#1e293b"/>'
    # Boat + river strip
    bh += '<path d="M270 154 h130 l-20 30 h-90 z" fill="#b45309"/><polygon points="335,96 335,150 380,145" fill="#fff"/>'
    # Airplane in sky
    bh += '<path d="M510 56 L615 44 L595 62 L630 68 L535 72Z" fill="#ffffff" stroke="#1e40af" stroke-width="2.5"/>'
    # Yellow Scale ruler bottom
    bh += '<rect x="120" y="188" width="480" height="26" rx="4" fill="#facc15" stroke="#854d0e" stroke-width="2"/>'
    for rx in range(140, 595, 20):
        bh += f'<line x1="{rx}" y1="188" x2="{rx}" y2="{202 if rx%40==0 else 196}" stroke="#451a03" stroke-width="2"/>'
    bh += pill(360, 40, 'परिवहन, मापन और गति के प्रकार', 240, '#1558b0')
    save('hero', 720, 230, bh, lgrad('ch10_sky', '#dbeafe', '#bfdbfe'))

    # Diagram 1: Units ladder & Square Foot
    bun = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#fff9f0" stroke="#fdba74" stroke-width="2"/>'
    bun += '<rect x="30" y="34" width="270" height="122" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2"/>'
    bun += '<text x="165" y="64" font-size="15" font-weight="700" fill="#b85c00" text-anchor="middle">SI व मीट्रिक इकाइयाँ</text>'
    bun += '<text x="165" y="92" font-size="13" fill="#1e293b" text-anchor="middle">1 km = 1000 m</text>'
    bun += '<text x="165" y="114" font-size="13" fill="#1e293b" text-anchor="middle">1 m = 100 cm | 1 cm = 10 mm</text>'
    bun += '<text x="165" y="138" font-size="13" fill="#1558b0" text-anchor="middle">1 गज = 3 फुट = 36 इंच = 0.91 मीटर</text>'
    bun += '<rect x="385" y="40" width="90" height="90" fill="#dbeafe" stroke="#1558b0" stroke-width="3"/>'
    bun += '<text x="430" y="90" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">1 फुट x 1 फुट</text>'
    bun += pill(430, 152, 'वर्ग फीट = 1 वर्ग फुट', 175, '#1558b0')
    save('units_box', 640, 190, bun)

    # Diagram 2: Curved thread measure + Types of Motion
    bmo = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bmo += '<circle cx="110" cy="84" r="38" fill="#dcfce7" stroke="#16a34a" stroke-width="3" stroke-dasharray="6 4"/>'
    bmo += pill(110, 152, 'वक्र रेखा (धागे से मापन)', 170, '#1f7a3a')
    bmo += '<circle cx="320" cy="84" r="38" fill="#fff" stroke="#1558b0" stroke-width="3"/><line x1="320" y1="84" x2="345" y2="62" stroke="#dc2626" stroke-width="3"/>'
    bmo += pill(320, 152, 'वर्तुल गति (घड़ी की सुई)', 170, '#1558b0')
    bmo += '<line x1="530" y1="36" x2="500" y2="104" stroke="#475569" stroke-width="3"/><circle cx="500" cy="108" r="12" fill="#f59f00"/><line x1="530" y1="36" x2="560" y2="104" stroke="#94a3b8" stroke-width="2" stroke-dasharray="4 3"/>'
    bmo += pill(530, 152, 'आवर्ती व घूर्णन गति', 165, '#6b3fa0')
    save('motion_types', 640, 200, bmo)

    # Small transport/measure icons
    save('road_t', 120, 120, '<rect x="20" y="54" width="80" height="30" rx="8" fill="#ef4444"/><circle cx="38" cy="86" r="10" fill="#1e293b"/><circle cx="82" cy="86" r="10" fill="#1e293b"/>')
    save('air_t', 120, 120, '<path d="M18 68 L98 44 L80 70 L98 84Z" fill="#3b82f6" stroke="#1e40af" stroke-width="2"/>')
    save('water_t', 120, 120, '<path d="M20 76 h80 l-14 20 h-52 z" fill="#b45309"/><polygon points="58,34 58,74 86,70" fill="#fef08a"/>')
    save('foot_m', 120, 120, '<rect x="18" y="48" width="84" height="24" rx="4" fill="#facc15" stroke="#854d0e" stroke-width="2.5"/>')


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
