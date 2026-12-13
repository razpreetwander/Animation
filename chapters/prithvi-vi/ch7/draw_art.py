#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 7 (Hamara Desh Bharat)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 175, fg: str = '#1e293b', stroke: str = '#ea580c', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: India Geographical Map Outline + Oceans + Tropic of Cancer + Lat/Lon Extents
    defs = lg('prithvi_ch7_hero_bg', '#fff7ed', '#e0f2fe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#prithvi_ch7_hero_bg)"/>'
    # Stylized India peninsula silhouette
    b += '<path d="M352 24 L388 38 L378 62 L408 76 L458 76 L486 58 L502 82 L478 102 L450 96 L432 132 L386 168 L360 206 L334 166 L310 122 L272 104 L298 84 L328 74 L334 42 Z" fill="#fef08a" stroke="#b45309" stroke-width="2.5"/>'
    # Himalayas arc top
    b += '<path d="M312 42 Q370 16 456 64" fill="none" stroke="#78350f" stroke-width="5" stroke-linecap="round"/>'
    # Tropic of Cancer line
    b += '<line x1="255" y1="106" x2="508" y2="106" stroke="#dc2626" stroke-width="2" stroke-dasharray="5 3"/>'
    b += pill(140, 52, 'कश्मीर से कन्याकुमारी: 3200 किमी', 218, '#b45309', '#d97706', 11)
    b += pill(140, 112, 'कच्छ से अरुणाचल: 2900 किमी', 210, '#dc2626', '#dc2626', 11)
    b += pill(140, 174, 'अरब सागर (पश्चिम) · लक्षद्वीप', 210, '#0284c7', '#0284c7', 11)
    b += pill(588, 52, 'हिमालय (उत्तर) · कर्क रेखा मध्य', 215, '#15803d', '#16a34a', 11)
    b += pill(588, 112, 'क्षेत्रफल: 32.8 लाख वर्ग किमी', 210, '#7c3aed', '#7c3aed', 11)
    b += pill(588, 174, 'बंगाल की खाड़ी (पूर्व) · अंडमान', 215, '#0369a1', '#0284c7', 11)
    save('hero', 720, 230, b, defs)

    # Diagram 1: Physical Divisions of India
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    divs = [
        (118, 66, 'उत्तर में हिमालय', 'हिम + आलय = बर्फ का घर', '#1d4ed8', '#eff6ff'),
        (340, 66, 'उत्तरी मैदान व डेल्टा', 'गंगा-ब्रह्मपुत्र · सुंदरबन डेल्टा', '#15803d', '#dcfce7'),
        (562, 66, 'भारतीय महामरुस्थल', 'पश्चिमी भाग (थार मरुस्थल)', '#d97706', '#fffbeb'),
        (170, 160, 'प्रायद्वीपीय पठार व घाट', 'पूर्वी/पश्चिमी घाट + तटीय मैदान', '#b45309', '#fef3c7'),
        (510, 160, 'दो भारतीय द्वीपसमूह', 'लक्षद्वीप (अरब) · अंडमान (बंगाल खाड़ी)', '#7c3aed', '#faf5ff'),
    ]
    for cx, cy, hd, sub, col, bg in divs:
        w = 196 if cy == 66 else 284
        b2 += f'<rect x="{cx - w/2:.0f}" y="{cy - 34}" width="{w}" height="68" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="{cy - 5}" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="{cy + 18}" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('india_physical_divisions', 680, 220, b2, '')

    save('tricolor_flag', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="24" width="6" height="80" fill="#64748b"/>'
         '<rect x="32" y="26" width="64" height="16" fill="#f97316"/>'
         '<rect x="32" y="42" width="64" height="16" fill="#ffffff"/>'
         '<rect x="32" y="58" width="64" height="16" fill="#16a34a"/>'
         '<circle cx="64" cy="50" r="6" fill="none" stroke="#1d4ed8" stroke-width="2"/>', '')
    save('lotus_flower', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="56" rx="16" ry="30" fill="#f472b6" stroke="#be185d" stroke-width="2"/>'
         '<ellipse cx="42" cy="64" rx="14" ry="24" transform="rotate(-28 42 64)" fill="#f9a8d4" stroke="#be185d" stroke-width="2"/>'
         '<ellipse cx="78" cy="64" rx="14" ry="24" transform="rotate(28 78 64)" fill="#f9a8d4" stroke="#be185d" stroke-width="2"/>', '')
    save('mango_fruit', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M58 24 c22 0 32 18 26 42 c-6 22 -24 34 -36 26 c-14 -10 -12 -32 -2 -48 c4 -8 6 -20 12 -20z" fill="#f59e0b" stroke="#b45309" stroke-width="2.5"/>'
         '<path d="M58 24 q14 -12 22 0 q-10 8 -22 0" fill="#16a34a"/>', '')
    save('hockey_stick', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M36 22 v58 a14 14 0 0 0 28 0 v-8" fill="none" stroke="#8d5524" stroke-width="8" stroke-linecap="round"/>'
         '<circle cx="80" cy="84" r="10" fill="#ffffff" stroke="#dc2626" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
