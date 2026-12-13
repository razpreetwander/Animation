#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 1 (Saurmandal Me Prithvi)."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 130, fg: str = '#1e293b', stroke: str = '#1d4ed8', size: int = 12) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # 1. Hero Banner: Solar System + Earth + Moon + Stars
    defs = lg('prithvi_ch1_hero_bg', '#0b1026', '#1e3a8a', 1, 1) + lg('prithvi_ch1_hero_sun', '#fff3bf', '#f97316')
    b = '<rect width="720" height="230" fill="url(#prithvi_ch1_hero_bg)"/>'
    # Stars
    for sx, sy, sr in ((48,28,2),(130,42,1.6),(220,24,2.2),(310,48,1.5),(430,28,2),(520,52,1.8),(610,30,2.2),(685,68,1.6),(645,188,2),(195,195,1.8),(390,192,1.5)):
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#ffffff" opacity="0.85"/>'
    # Sun on left
    b += '<circle cx="62" cy="115" r="52" fill="url(#prithvi_ch1_hero_sun)"/>'
    b += '<circle cx="62" cy="115" r="64" fill="#fbbf24" opacity="0.22"/>'
    # Orbits & 8 Planets
    planets = [
        (145, 115, 7, '#a8a29e', 'बुध'),
        (195, 95, 11, '#fdba74', 'शुक्र'),
        (260, 120, 14, '#3b82f6', 'पृथ्वी'),
        (325, 102, 10, '#ef4444', 'मंगल'),
        (415, 115, 25, '#f59e0b', 'बृहस्पति'),
        (505, 102, 20, '#fde047', 'शनि'),
        (595, 122, 14, '#38bdf8', 'अरुण'),
        (670, 108, 13, '#6366f1', 'वरुण'),
    ]
    for idx, (px, py, pr, col, nm) in enumerate(planets):
        rx = px - 62
        b += f'<ellipse cx="62" cy="115" rx="{rx}" ry="{min(105, int(rx*0.32)+22)}" fill="none" stroke="#93c5fd" stroke-width="1" stroke-dasharray="3 4" opacity="0.45"/>'
    # Saturn ring
    b += '<ellipse cx="505" cy="102" rx="34" ry="9" fill="none" stroke="#fef08a" stroke-width="4" transform="rotate(-18 505 102)"/>'
    for px, py, pr, col, nm in planets:
        b += f'<circle cx="{px}" cy="{py}" r="{pr}" fill="{col}" stroke="#ffffff" stroke-width="1.5"/>'
        if nm == 'पृथ्वी':
            b += '<circle cx="282" cy="106" r="4.5" fill="#e2e8f0"/>'  # Moon
        b += f'<text x="{px}" y="{py + pr + 18}" font-size="11.5" font-weight="700" fill="#f8fafc" text-anchor="middle">{nm}</text>'
    b += pill(62, 198, 'सूर्य (तारा)', 105, '#b45309', '#f59e0b', 11.5)
    b += pill(360, 28, 'सौरमंडल में आठ ग्रह व क्षुद्रग्रह', 250, '#1e3a8a', '#3b82f6', 12)
    save('hero', 720, 230, b, defs)

    # 2. Diagram: Saptarishi + Pole Star + Purnima/Amavasya
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#0f172a" stroke="#3b82f6" stroke-width="2.5"/>'
    # Left panel: Purnima vs Amavasya
    b2 += '<rect x="24" y="24" width="292" height="172" rx="12" fill="#1e293b" stroke="#475569" stroke-width="1.8"/>'
    b2 += '<circle cx="96" cy="96" r="34" fill="#fef08a" stroke="#facc15" stroke-width="2.5"/>'
    b2 += '<text x="96" y="152" font-size="13" font-weight="700" fill="#fef08a" text-anchor="middle">पूर्णिमा (पूर्ण चंद्र)</text>'
    b2 += '<circle cx="236" cy="96" r="34" fill="#0f172a" stroke="#64748b" stroke-width="2" stroke-dasharray="4 3"/>'
    b2 += '<text x="236" y="152" font-size="13" font-weight="700" fill="#cbd5e1" text-anchor="middle">अमावस्या (15 दिन बाद)</text>'
    # Right panel: Saptarishi pointing to Dhruv Tara
    b2 += '<rect x="336" y="24" width="320" height="172" rx="12" fill="#1e293b" stroke="#475569" stroke-width="1.8"/>'
    pts = [(380,148),(412,136),(436,154),(466,142),(468,112),(500,110),(502,138)]
    for i in range(len(pts)-1):
        b2 += f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[i+1][0]}" y2="{pts[i+1][1]}" stroke="#60a5fa" stroke-width="2"/>'
    for sx, sy in pts:
        b2 += f'<circle cx="{sx}" cy="{sy}" r="4.5" fill="#fde047"/>'
    b2 += '<line x1="500" y1="110" x2="575" y2="60" stroke="#f87171" stroke-width="2" stroke-dasharray="5 3"/>'
    b2 += '<circle cx="585" cy="54" r="7" fill="#fef08a" stroke="#ef4444" stroke-width="2"/>'
    b2 += '<text x="585" y="84" font-size="12.5" font-weight="700" fill="#fca5a5" text-anchor="middle">ध्रुव तारा (उत्तर)</text>'
    b2 += '<text x="440" y="180" font-size="12.5" font-weight="700" fill="#93c5fd" text-anchor="middle">सप्तऋषि (अर्सा मेजर)</text>'
    save('sky_nav_phases', 680, 220, b2, '')

    # 3. Diagram: Solar System Revolution Periods
    b3 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    pl_cards = [
        (95, 68, 'बुध', 'परिक्रमण: 88 दिन', '#64748b', '#f1f5f9'),
        (258, 68, 'शुक्र', 'परिक्रमण: 255 दिन', '#d97706', '#fffbeb'),
        (422, 68, 'पृथ्वी', '365 दिन · 6371 किमी व्यास', '#2563eb', '#dbeafe'),
        (585, 68, 'मंगल', 'परिक्रमण: 687 दिन', '#dc2626', '#fee2e2'),
        (95, 168, 'बृहस्पति', '12 साल · ग्यानिमिड', '#b45309', '#fef3c7'),
        (258, 168, 'शनि', '29 साल · टाइटन', '#ca8a04', '#fef9c3'),
        (422, 168, 'अरुण', '84 साल · टाइटेनिया', '#0284c7', '#e0f2fe'),
        (585, 168, 'वरुण', '164 साल · ट्राइटन', '#4f46e5', '#e0e7ff'),
    ]
    for cx, cy, ttl, sub, col, bg in pl_cards:
        b3 += f'<rect x="{cx - 76}" y="{cy - 36}" width="152" height="72" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b3 += f'<text x="{cx}" y="{cy - 6}" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{ttl}</text>'
        b3 += f'<text x="{cx}" y="{cy + 16}" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('planets_summary', 680, 240, b3, '')

    # 4. Custom 120x120 Icons
    save('sun_star', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="url(#prithvi_ch1_ic_sun)" stroke="#ea580c" stroke-width="2"/>'
         + ''.join(f'<line x1="{60+math.cos(a)*34:.0f}" y1="{56+math.sin(a)*34:.0f}" x2="{60+math.cos(a)*44:.0f}" y2="{56+math.sin(a)*44:.0f}" stroke="#f59e0b" stroke-width="4" stroke-linecap="round"/>' for a in [i*math.pi/4 for i in range(8)]),
         lg('prithvi_ch1_ic_sun', '#fef08a', '#f97316'))
    save('blue_earth', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="36" fill="url(#prithvi_ch1_ic_ea)" stroke="#1d4ed8" stroke-width="2.5"/>'
         '<path d="M36 52 q18 -14 34 6 t18 -6" fill="none" stroke="#22c55e" stroke-width="10" stroke-linecap="round"/>'
         '<path d="M40 72 q20 8 36 -8" fill="none" stroke="#22c55e" stroke-width="9" stroke-linecap="round"/>',
         lg('prithvi_ch1_ic_ea', '#93c5fd', '#1d4ed8'))
    save('moon_sat', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="32" fill="#e2e8f0" stroke="#64748b" stroke-width="2.5"/>'
         '<circle cx="48" cy="46" r="7" fill="#cbd5e1"/><circle cx="72" cy="64" r="9" fill="#cbd5e1"/><circle cx="52" cy="70" r="5" fill="#cbd5e1"/>', '')
    save('asteroids_belt', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="32,58 48,40 66,48 62,68 42,74" fill="#a8a29e" stroke="#57534e" stroke-width="2"/>'
         '<polygon points="68,36 86,28 94,46 80,58" fill="#d6d3d1" stroke="#57534e" stroke-width="2"/>'
         '<polygon points="62,74 82,66 90,84 72,92" fill="#78716c" stroke="#44403c" stroke-width="2"/>', '')
    save('milkyway_galaxy', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="56" rx="42" ry="22" transform="rotate(-24 60 56)" fill="#1e1b4b" stroke="#6366f1" stroke-width="2.5"/>'
         '<circle cx="60" cy="56" r="10" fill="#fef08a"/>'
         '<circle cx="42" cy="62" r="2.5" fill="#ffffff"/><circle cx="78" cy="48" r="2.5" fill="#ffffff"/>', '')


if __name__ == '__main__':
    build()
