#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 2 (Gol - Major Dhyan Chand)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch2_bg', '#ecfdf5', '#fef3c7', 1, 1) + lg('mal_ch2_fld', '#22c55e', '#15803d', 0, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch2_bg)"/>'
    b += '<rect x="0" y="164" width="720" height="66" fill="url(#mal_ch2_fld)"/>'
    b += '<line x1="0" y1="164" x2="720" y2="164" stroke="#ffffff" stroke-width="2.5"/>'
    # Goalpost right
    b += '<path d="M540 164 V92 H652 V164" fill="none" stroke="#ffffff" stroke-width="4.5"/>'
    b += '<rect x="544" y="96" width="104" height="68" fill="#ffffff24"/>'
    # Hockey stick & ball
    b += '<path d="M210 56 L278 164 Q292 184 316 172" fill="none" stroke="#78350f" stroke-width="9" stroke-linecap="round"/>'
    b += '<circle cx="338" cy="164" r="11" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>'
    b += '<path d="M356 160 Q450 132 544 134" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/>'
    # Top badges
    for bx, bw, t, col in [(135, 200, '1933: पंजाब रेजिमेंट मैच', '#15803d'), (360, 204, 'मेजर ध्यानचंद · 6 गोल', '#d97706'), (585, 200, '1936: बर्लिन ओलंपिक स्वर्ण', '#2563eb')]:
        b += f'<rect x="{bx-bw/2}" y="22" width="{bw}" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="42" font-size="12" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="190" rx="12" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="154" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2"/>'
    b2 += '<text x="169" y="46" font-size="13.5" font-weight="700" fill="#991b1b" text-anchor="middle">विरोधी खिलाड़ी (क्रोध व डर)</text>'
    b2 += '<text x="169" y="82" font-size="11.5" fill="#1e293b" text-anchor="middle">• गेंद न छीन पाने पर हॉकी सिर पर मारी</text>'
    b2 += '<text x="169" y="110" font-size="11.5" fill="#1e293b" text-anchor="middle">• बदला होने के डर से ध्यान भटका</text>'
    b2 += '<text x="169" y="138" font-size="11.5" fill="#1e293b" text-anchor="middle">• क्रोध ने खेल की क्षमता घटा दी</text>'
    b2 += '<rect x="340" y="18" width="302" height="154" rx="12" fill="#ffffff" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="491" y="46" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">ध्यानचंद (संयम व खेल भावना)</text>'
    b2 += '<text x="491" y="82" font-size="11.5" fill="#1e293b" text-anchor="middle">• पट्टी बाँधकर मैदान में शांत लौटे</text>'
    b2 += '<text x="491" y="110" font-size="11.5" fill="#1e293b" text-anchor="middle">• मारपीट की जगह 6 गोल दागकर उत्तर दिया</text>'
    b2 += '<text x="491" y="138" font-size="11.5" fill="#1e293b" text-anchor="middle">• मैच बाद मित्रवत भाव से खेल भावना समझाई</text>'
    save('sport_temperament', 660, 190, b2, '')

    save('hockey_stick', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M38 24 L68 86 Q78 100 94 86" fill="none" stroke="#92400e" stroke-width="9" stroke-linecap="round"/>'
         '<circle cx="90" cy="70" r="10" fill="#f8fafc" stroke="#1e293b" stroke-width="2"/>', '')
    save('bandaged_head', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="28" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         '<rect x="32" y="34" width="56" height="14" rx="4" fill="#ffffff" stroke="#ef4444" stroke-width="2"/>'
         '<path d="M50 70 q10 6 20 0" stroke="#78350f" stroke-width="2.5" fill="none"/>', '')
    save('olympic_gold', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<polygon points="44,20 76,20 66,46 54,46" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
         '<circle cx="60" cy="68" r="24" fill="#fbbf24" stroke="#b45309" stroke-width="3"/>'
         '<text x="60" y="74" font-size="16" font-weight="700" fill="#78350f" text-anchor="middle">1</text>', '')
    save('team_spirit', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="42" cy="48" r="12" fill="#fed7aa"/><rect x="28" y="62" width="28" height="32" rx="8" fill="#16a34a"/>'
         '<circle cx="78" cy="48" r="12" fill="#fed7aa"/><rect x="64" y="62" width="28" height="32" rx="8" fill="#ea580c"/>', '')


if __name__ == '__main__':
    build()
