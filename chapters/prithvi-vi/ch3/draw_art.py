#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 3 (Prithvi Ki Gatiyan)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 165, fg: str = '#1e293b', stroke: str = '#2563eb', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: Sun Center + Elliptical Orbit + 4 Seasons + Day/Night Circle of Illumination
    defs = lg('prithvi_ch3_hero_bg', '#0f172a', '#1e3a8a', 1, 1)
    b = '<rect width="720" height="230" fill="url(#prithvi_ch3_hero_bg)"/>'
    # Orbit ellipse
    b += '<ellipse cx="360" cy="115" rx="220" ry="74" fill="none" stroke="#93c5fd" stroke-width="2" stroke-dasharray="6 4"/>'
    # Sun center
    b += '<circle cx="360" cy="115" r="32" fill="#facc15" stroke="#ea580c" stroke-width="3"/>'
    b += '<text x="360" y="120" font-size="13" font-weight="700" fill="#7c2d12" text-anchor="middle">सूर्य</text>'
    # 4 Earth positions
    pos = [
        (140, 115, '21 जून (उत्तर अयनांत)'),
        (580, 115, '22 दिसंबर (दक्षिण अयनांत)'),
        (360, 41, '21 मार्च (वसंत विषुव)'),
        (360, 189, '23 सितंबर (शरद विषुव)'),
    ]
    for ex, ey, lbl in pos:
        b += f'<circle cx="{ex}" cy="{ey}" r="20" fill="#3b82f6" stroke="#ffffff" stroke-width="2"/>'
        b += f'<path d="M{ex} {ey-20} a20 20 0 0 1 0 40 z" fill="#1e293b" opacity="0.55"/>'
        b += f'<line x1="{ex+6}" y1="{ey-26}" x2="{ex-6}" y2="{ey+26}" stroke="#fef08a" stroke-width="2"/>'
    b += pill(140, 162, '21 जून · उत्तर अयनांत', 168, '#dc2626', '#dc2626')
    b += pill(580, 162, '22 दिसंबर · मकर पर सीधी', 178, '#1d4ed8', '#1d4ed8')
    b += pill(360, 19, '21 मार्च · दिन-रात बराबर', 175, '#15803d', '#15803d')
    b += pill(360, 214, '23 सितंबर · विषुव', 165, '#d97706', '#d97706')
    save('hero', 720, 230, b, defs)

    # Diagram 1: Rotation vs Revolution & Circle of Illumination
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    b2 += '<rect x="26" y="26" width="300" height="168" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2.2"/>'
    b2 += '<text x="176" y="54" font-size="15" font-weight="700" fill="#1d4ed8" text-anchor="middle">घूर्णन (दैनिक गति)</text>'
    b2 += '<circle cx="176" cy="116" r="36" fill="#60a5fa" stroke="#1e3a8a" stroke-width="2"/>'
    b2 += '<path d="M176 80 a36 36 0 0 1 0 72 z" fill="#1e293b" opacity="0.72"/>'
    b2 += '<line x1="176" y1="74" x2="176" y2="158" stroke="#dc2626" stroke-width="2.5"/>'
    b2 += '<text x="155" y="120" font-size="11.5" font-weight="700" fill="#fef08a" text-anchor="middle">दिन</text>'
    b2 += '<text x="197" y="120" font-size="11.5" font-weight="700" fill="#ffffff" text-anchor="middle">रात</text>'
    b2 += '<text x="176" y="178" font-size="12" fill="#1e293b" text-anchor="middle">24 घंटे · प्रदीप्ति वृत्त विभाजन</text>'

    b2 += '<rect x="354" y="26" width="300" height="168" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2.2"/>'
    b2 += '<text x="504" y="54" font-size="15" font-weight="700" fill="#c2410c" text-anchor="middle">परिक्रमण (वार्षिक गति)</text>'
    b2 += '<ellipse cx="504" cy="114" rx="88" ry="38" fill="none" stroke="#ea580c" stroke-width="2.5" stroke-dasharray="5 3"/>'
    b2 += '<circle cx="504" cy="114" r="18" fill="#facc15"/>'
    b2 += '<circle cx="416" cy="114" r="10" fill="#3b82f6"/>'
    b2 += '<text x="504" y="178" font-size="12" fill="#1e293b" text-anchor="middle">365 1/4 दिन · हर 4 साल लीप वर्ष (366 दिन)</text>'
    save('rotation_revolution', 680, 220, b2, '')

    # Custom 120x120 Icons
    save('day_night', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="36" fill="#fef08a" stroke="#d97706" stroke-width="2.5"/>'
         '<path d="M60 20 a36 36 0 0 1 0 72 z" fill="#1e293b"/>', '')
    save('leap_feb', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="26" width="72" height="72" rx="10" fill="#ffffff" stroke="#2563eb" stroke-width="3"/>'
         '<rect x="24" y="26" width="72" height="22" rx="6" fill="#2563eb"/>'
         '<text x="60" y="78" font-size="24" font-weight="700" fill="#dc2626" text-anchor="middle">29</text>', '')
    save('four_seasons', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M60 56 L60 20 A36 36 0 0 1 96 56 Z" fill="#f59e0b"/>'
         '<path d="M60 56 L96 56 A36 36 0 0 1 60 92 Z" fill="#38bdf8"/>'
         '<path d="M60 56 L60 92 A36 36 0 0 1 24 56 Z" fill="#4ade80"/>'
         '<path d="M60 56 L24 56 A36 36 0 0 1 60 20 Z" fill="#fb7185"/>', '')


if __name__ == '__main__':
    build()
