#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 12 (Hind Mahasagar Mein Chhota-sa Hindustan)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch12_sky', '#e0f2fe', '#fef9c3', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch12_sky)"/>'
    b += '<rect x="0" y="164" width="720" height="66" fill="#0284c7"/>'
    # Lush volcanic green island
    b += '<path d="M180 170 Q280 86 360 120 Q440 76 540 170 Z" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
    b += '<rect x="290" y="138" width="140" height="32" rx="10" fill="#fde68a" stroke="#b45309" stroke-width="2"/>'
    for bx, t, col in [(155, 'हिंद महासागर में मॉरिशस', '#0369a1'), (360, 'दिनकर जी का यात्रा-वृत्तांत', '#ea580c'), (565, 'भारतीय संस्कृति व स्वच्छता', '#15803d')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    pillars = [
        (114, 'प्रकृति व इतिहास', 'ज्वालामुखी पहाड़ · गन्ने के खेत', '#15803d', '#ecfdf5'),
        (330, 'भारत से जुड़ाव', 'गंगा तालाब · रामचरितमानस व हिन्दी', '#ea580c', '#fff7ed'),
        (546, 'नागरिक स्वच्छता', 'अत्यंत स्वच्छ गाँव, खेत और सड़कें', '#0284c7', '#ffffff'),
    ]
    for cx, t, sub, col, bg in pillars:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('mauritius_culture', 660, 186, b2, '')

    save('mauritius_island', 120, 120,
         '<ellipse cx="60" cy="108" rx="38" ry="5" fill="#0284c730"/>'
         '<path d="M18 86 H102" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M28 84 Q50 38 68 58 Q82 44 94 84 Z" fill="#16a34a" stroke="#14532d" stroke-width="2"/>', '')
    save('sugarcane_field', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<line x1="42" y1="96" x2="42" y2="26" stroke="#16a34a" stroke-width="6"/><line x1="60" y1="96" x2="60" y2="22" stroke="#22c55e" stroke-width="6"/><line x1="78" y1="96" x2="78" y2="26" stroke="#16a34a" stroke-width="6"/>', '')
    save('cultural_lamp', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<path d="M26 74 H94 L82 94 H38 Z" fill="#ea580c" stroke="#9a3412" stroke-width="2"/>'
         '<path d="M60 36 C70 50 70 64 60 72 C50 64 50 50 60 36 Z" fill="#fde047"/>', '')
    save('ocean_waves', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M20 50 Q40 36 60 50 T100 50 M20 72 Q40 58 60 72 T100 72" fill="none" stroke="#0284c7" stroke-width="5" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
