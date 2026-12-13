#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams and icons for Vigyan VI Ch 11."""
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
    # Hero: Sun rays hitting opaque tree casting shadow + Mirror reflection + Pinhole camera
    bh = f'<rect width="720" height="230" fill="url(#ch11_sky)"/>'
    bh += '<rect x="0" y="165" width="720" height="65" fill="#d97706"/>'
    # Sun + rays
    bh += '<circle cx="90" cy="52" r="28" fill="#ffd43b"/>'
    bh += '<path d="M120 64 L320 155 M114 78 L250 185" stroke="#fcc419" stroke-width="3" stroke-dasharray="6 4"/>'
    # Tree + Dark Shadow
    bh += '<rect x="240" y="110" width="14" height="60" fill="#78350f"/><circle cx="247" cy="96" r="30" fill="#2f9e44"/>'
    bh += '<ellipse cx="325" cy="182" rx="68" ry="12" fill="#1e293b" opacity="0.72"/>'
    # Mirror reflection right
    bh += '<line x1="535" y1="74" x2="535" y2="180" stroke="#38bdf8" stroke-width="7"/>'
    bh += '<path d="M460 100 L535 128 L460 156" stroke="#ef4444" stroke-width="3" fill="none"/>'
    bh += pill(255, 40, 'प्रकाश, छाया और परावर्तन', 200, '#b85c00')
    save('hero', 720, 230, bh, lgrad('ch11_sky', '#fffbeb', '#fde68a'))

    # Diagram 1: Transparent vs Translucent vs Opaque
    btr = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    for bx, lbl, col, op in [
        (110, 'पारदर्शी (काँच, पानी)', '#1558b0', 0.2),
        (320, 'पारभासी (कोहरा, तेल कागज़)', '#b85c00', 0.55),
        (530, 'अपारदर्शी (दीवार, लकड़ी)', '#b4232c', 0.95),
    ]:
        btr += f'<line x1="{bx-68}" y1="84" x2="{bx+68 if op<0.9 else bx}" y2="84" stroke="#f59f00" stroke-width="4" stroke-dasharray="5 3"/>'
        btr += f'<rect x="{bx-14}" y="42" width="28" height="84" rx="4" fill="{col}" fill-opacity="{op}" stroke="{col}" stroke-width="2.5"/>'
        btr += pill(bx, 154, lbl, 185, col)
    save('transparency', 640, 190, btr)

    # Diagram 2: Reflection on Plane Mirror & Curved Mirrors + Pinhole
    bmr = '<rect x="8" y="8" width="624" height="174" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    bmr += '<rect x="52" y="128" width="180" height="10" rx="3" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>'
    bmr += '<path d="M75 60 L142 128 L210 60" stroke="#ef4444" stroke-width="3.5" fill="none"/>'
    bmr += pill(142, 160, 'समतल दर्पण परावर्तन', 175, '#1558b0')
    bmr += '<path d="M315 54 Q290 90 315 126" stroke="#1f7a3a" stroke-width="6" fill="none"/><path d="M375 54 Q400 90 375 126" stroke="#6b3fa0" stroke-width="6" fill="none"/>'
    bmr += pill(345, 160, 'अवतल व उत्तल दर्पण', 170, '#6b3fa0')
    bmr += '<rect x="475" y="54" width="120" height="72" rx="6" fill="#fff7ed" stroke="#b85c00" stroke-width="2.5"/>'
    bmr += '<circle cx="475" cy="90" r="4" fill="#1e293b"/><path d="M442 66 L475 90 L575 112" stroke="#f59f00" stroke-width="2.5" stroke-dasharray="4 3" fill="none"/>'
    bmr += pill(535, 160, 'सूची छिद्र कैमरा', 150, '#b85c00')
    save('mirrors_pinhole', 640, 190, bmr)

    # Small icons
    save('sun_glow', 120, 120, '<circle cx="60" cy="60" r="28" fill="#facc15" stroke="#ca8a04" stroke-width="3"/>')
    save('bulb', 120, 120, '<circle cx="60" cy="52" r="24" fill="#fef08a" stroke="#ca8a04" stroke-width="3"/><rect x="48" y="76" width="24" height="16" rx="4" fill="#64748b"/>')
    save('glass_ic', 120, 120, '<rect x="30" y="28" width="60" height="64" rx="6" fill="#dbeafe" fill-opacity="0.6" stroke="#0284c7" stroke-width="3"/>')
    save('wood_ic', 120, 120, '<rect x="26" y="34" width="68" height="52" rx="6" fill="#a16207" stroke="#451a03" stroke-width="3"/>')


if __name__ == '__main__':
    main()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')
