#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 9 (Shahari Kshetra Me Aajivika)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('samajik_ch9_hero_bg', '#fff7ed', '#e0e7ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch9_hero_bg)"/>'
    cols = [
        (115, 'सड़कों पर काम', '12% (अहमदाबाद) · स्वरोजगार', '#ea580c', '#ffedd5'),
        (280, 'बाजार व शोरूम', 'स्थायी दुकान · नगर निगम लाइसेंस', '#2563eb', '#dbeafe'),
        (445, 'लेबर चौक व फैक्ट्री', 'अनियमित बनाम 9am–10pm', '#dc2626', '#fee2e2'),
        (610, 'स्थाई दफ्तर नौकरी', 'बचत PF + छुट्टी + चिकित्सा', '#15803d', '#dcfce7'),
    ]
    for cx, hd, sub, col, bg in cols:
        b += f'<rect x="{cx - 76}" y="46" width="152" height="138" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.4"/>'
        b += f'<text x="{cx}" y="90" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b += f'<text x="{cx}" y="128" font-size="10.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    b2 += '<rect x="26" y="28" width="300" height="134" rx="12" fill="#fee2e2" stroke="#dc2626" stroke-width="2.2"/>'
    b2 += '<text x="176" y="64" font-size="15" font-weight="700" fill="#dc2626" text-anchor="middle">अस्थायी / अनियमित रोजगार</text>'
    b2 += '<text x="176" y="102" font-size="12" fill="#1e293b" text-anchor="middle">फुटपाथ, ठेला, लेबर चौक (कोई सुरक्षा नहीं)</text>'
    b2 += '<rect x="354" y="28" width="300" height="134" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2.2"/>'
    b2 += '<text x="504" y="64" font-size="15" font-weight="700" fill="#15803d" text-anchor="middle">स्थायी नौकरी के 3 बड़े फायदे</text>'
    b2 += '<text x="504" y="102" font-size="12" fill="#1e293b" text-anchor="middle">भविष्य निधि बचत · छुट्टियाँ · परिवार चिकित्सा</text>'
    save('urban_job_compare', 680, 190, b2, '')

    save('street_cart', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="46" width="68" height="32" rx="5" fill="#f97316" stroke="#9a3412" stroke-width="2.5"/>'
         '<circle cx="40" cy="90" r="14" fill="none" stroke="#1e293b" stroke-width="4"/><circle cx="76" cy="90" r="14" fill="none" stroke="#1e293b" stroke-width="4"/>', '')
    save('office_briefcase', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="38" width="72" height="54" rx="8" fill="#1d4ed8" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<path d="M46 38 v-10 h28 v10" fill="none" stroke="#1e3a8a" stroke-width="4"/>', '')


if __name__ == '__main__':
    build()
