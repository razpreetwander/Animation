#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 10 (Pariksha - Premchand)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch10_bg', '#fff7ed', '#ecfdf5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch10_bg)"/>'
    b += '<path d="M0 170 Q360 156 720 170 V230 H0 Z" fill="#d97706" opacity="0.35"/>'
    # Bullock cart stuck in muddy pit + young helper + old farmer (Deewan in disguise)
    b += '<rect x="278" y="114" width="96" height="44" rx="6" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
    b += '<circle cx="326" cy="166" r="24" fill="none" stroke="#78350f" stroke-width="5"/>'
    b += '<ellipse cx="326" cy="186" rx="44" ry="8" fill="#78350f" opacity="0.5"/>'
    b += '<circle cx="432" cy="126" r="14" fill="#fed7aa"/><rect x="420" y="142" width="24" height="36" rx="6" fill="#15803d"/>'
    for bx, t, col in [(155, 'दीवान सुजानसिंह की शर्त', '#b45309'), (360, 'कीचड़ में धँसी बैलगाड़ी', '#dc2626'), (565, 'जानकीनाथ: करुणा व सेवा', '#15803d')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>'
    b2 += '<text x="169" y="48" font-size="13.5" font-weight="700" fill="#991b1b" text-anchor="middle">अन्य उम्मीदवार (दिखावा व स्वार्थ)</text>'
    b2 += '<text x="169" y="84" font-size="11.5" fill="#1e293b" text-anchor="middle">• हॉकी खेल व डिग्रियों में व्यस्त</text>'
    b2 += '<text x="169" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">• बूढ़े किसान की सहायता नहीं की</text>'
    b2 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#ecfdf5" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="491" y="48" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">पंडित जानकीनाथ (सच्ची परीक्षा)</text>'
    b2 += '<text x="491" y="84" font-size="11.5" fill="#1e293b" text-anchor="middle">• चोट के बावजूद कीचड़ से गाड़ी निकाली</text>'
    b2 += '<text x="491" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">• दया, साहस और कर्तव्यनिष्ठा से दीवान चुने गए</text>'
    save('character_test', 660, 186, b2, '')

    save('royal_cart', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="42" width="68" height="34" rx="5" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="44" cy="82" r="14" fill="none" stroke="#78350f" stroke-width="4"/><circle cx="76" cy="82" r="14" fill="none" stroke="#78350f" stroke-width="4"/>', '')
    save('muddy_pit', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="76" rx="38" ry="18" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
         '<path d="M36 62 L52 78 M76 58 L64 76" stroke="#d97706" stroke-width="3.5" stroke-linecap="round"/>', '')
    save('kind_helper', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="15" fill="#fed7aa"/><rect x="42" y="58" width="36" height="40" rx="8" fill="#15803d"/>', '')
    save('deewan_seal', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#fbbf24" stroke="#b45309" stroke-width="3"/>'
         '<polygon points="60,34 66,50 82,50 69,60 74,76 60,66 46,76 51,60 38,50 54,50" fill="#92400e"/>', '')


if __name__ == '__main__':
    build()
