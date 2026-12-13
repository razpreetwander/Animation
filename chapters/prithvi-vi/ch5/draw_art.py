#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Prithvi Hamara Aawas Ch 5 (Prithvi Ke Pramukh Parimandal)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1e293b', stroke: str = '#15803d', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    # Hero: Intersecting Spheres (Bhumandal, Jalmandal, Vayumandal -> Jivmandal)
    defs = lg('prithvi_ch5_hero_bg', '#e0f2fe', '#dcfce7', 1, 1)
    b = '<rect width="720" height="230" fill="url(#prithvi_ch5_hero_bg)"/>'
    b += '<circle cx="290" cy="128" r="70" fill="#fed7aa" opacity="0.72" stroke="#ea580c" stroke-width="2.5"/>'
    b += '<circle cx="430" cy="128" r="70" fill="#bae6fd" opacity="0.72" stroke="#0284c7" stroke-width="2.5"/>'
    b += '<circle cx="360" cy="76" r="66" fill="#e9d5ff" opacity="0.65" stroke="#7c3aed" stroke-width="2.5"/>'
    b += '<circle cx="360" cy="116" r="24" fill="#22c55e" stroke="#14532d" stroke-width="2.5"/>'
    b += '<text x="360" y="121" font-size="11.5" font-weight="700" fill="#ffffff" text-anchor="middle">जीवमंडल</text>'
    b += pill(145, 58, 'वायुमंडल (5 परतें · N2 78%, O2 21%)', 235, '#7c3aed', '#7c3aed', 11)
    b += pill(135, 165, 'भूमंडल (7 महाद्वीप · 29%)', 195, '#c2410c', '#ea580c', 11)
    b += pill(580, 72, 'जलमंडल (5 महासागर · 71%)', 200, '#0369a1', '#0284c7', 11)
    b += pill(580, 165, 'एवरेस्ट 8,848m · मेरियाना 11,022m', 218, '#15803d', '#16a34a', 10.5)
    save('hero', 720, 230, b, defs)

    # Diagram 1: 7 Continents + 5 Oceans Overview
    b2 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="24" y="24" width="308" height="192" rx="12" fill="#fff7ed" stroke="#ea580c" stroke-width="2.2"/>'
    b2 += '<text x="178" y="50" font-size="15" font-weight="700" fill="#c2410c" text-anchor="middle">7 प्रमुख महाद्वीप</text>'
    conts = ['1. एशिया (सबसे बड़ा)', '2. अफ्रीका (तीनों रेखाएँ व नील)', '3. यूरोप · 4. उत्तर अमेरिका', '5. दक्षिण अमेरिका (अमेजन)', '6. ऑस्ट्रेलिया (द्वीपीय)', '7. अंटार्कटिका (मैत्री व द. गंगोत्री)']
    for i, t in enumerate(conts):
        b2 += f'<text x="42" y="{78 + i*22}" font-size="12" fill="#1e293b">• {t}</text>'

    b2 += '<rect x="348" y="24" width="308" height="192" rx="12" fill="#eff6ff" stroke="#2563eb" stroke-width="2.2"/>'
    b2 += '<text x="502" y="50" font-size="15" font-weight="700" fill="#1d4ed8" text-anchor="middle">5 महासागर (97% खारा जल)</text>'
    oceans = ['1. प्रशांत (सबसे बड़ा · मेरियाना)', '2. अटलांटिक (S आकार · दंतुरित तट)', '3. हिंद महासागर (त्रिभुजाकार)', '4. दक्षिणी (अंटार्कटिका 60° द.)', '5. आर्कटिक (बेरिंग जलसंधि से जुड़ा)']
    for i, t in enumerate(oceans):
        b2 += f'<text x="366" y="{82 + i*25}" font-size="12" fill="#1e293b">• {t}</text>'
    save('continents_oceans', 680, 240, b2, '')

    # Diagram 2: 5 Layers of Atmosphere + Gas Composition
    b3 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#faf5ff" stroke="#d8b4fe" stroke-width="2"/>'
    layers = [
        ('बहिर्मंडल', '#312e81', '#ffffff'),
        ('आयनमंडल', '#4338ca', '#ffffff'),
        ('मध्यमंडल', '#6366f1', '#ffffff'),
        ('समतापमंडल', '#818cf8', '#ffffff'),
        ('क्षोभमंडल (पृथ्वी सतह से)', '#c7d2fe', '#1e1b4b'),
    ]
    for i, (nm, bg, fg) in enumerate(layers):
        b3 += f'<rect x="28" y="{24 + i*34}" width="320" height="30" rx="8" fill="{bg}"/>'
        b3 += f'<text x="188" y="{44 + i*34}" font-size="12.5" font-weight="700" fill="{fg}" text-anchor="middle">{nm}</text>'
    b3 += '<rect x="372" y="24" width="280" height="172" rx="12" fill="#ffffff" stroke="#7c3aed" stroke-width="2.2"/>'
    b3 += '<text x="512" y="52" font-size="14.5" font-weight="700" fill="#6d28d9" text-anchor="middle">वायुमंडल में गैसें (आयतन से)</text>'
    b3 += '<text x="394" y="84" font-size="13" fill="#1e293b">• नाइट्रोजन : 78% (वृद्धि सहायक)</text>'
    b3 += '<text x="394" y="112" font-size="13" fill="#1e293b">• ऑक्सीजन : 21% (साँस के लिए)</text>'
    b3 += '<text x="394" y="140" font-size="13" fill="#1e293b">• CO2 : 0.03% · ऑर्गन : 0.093%</text>'
    b3 += '<text x="394" y="168" font-size="13" fill="#1e293b">• अन्य सभी गैसें : 0.04</text>'
    save('atmosphere_layers', 680, 220, b3, '')

    save('lithosphere', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M18 86 L46 38 L66 64 L84 44 L104 86 Z" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>', '')
    save('hydrosphere', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M18 68 Q38 48 60 66 T102 64 V94 H18 Z" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2.5"/>', '')
    save('atmosphere_ic', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="36" fill="#e0e7ff" stroke="#4f46e5" stroke-width="2" stroke-dasharray="5 3"/>'
         '<circle cx="60" cy="58" r="24" fill="#60a5fa" stroke="#1e3a8a" stroke-width="2"/>', '')
    save('biosphere_ic', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="54" y="64" width="12" height="38" fill="#8d5524"/>'
         '<circle cx="60" cy="46" r="28" fill="#22c55e" stroke="#14532d" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
