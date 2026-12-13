#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 4 (Aham Cha Tvam Cha)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch4_bg', '#ecfdf5', '#eff6ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch4_bg)"/>'
    b += '<rect x="135" y="16" width="450" height="32" rx="16" fill="#ffffff" stroke="#15803d" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#166534" text-anchor="middle">तीन पुरुष: उत्तम (अहम्) · मध्यम (त्वम्) · प्रथम (सः / भवान्)</text>'
    cards = [
        (36, 'उत्तम पुरुष (बोलने वाला)', 'अहम् · आवाम् · वयम्\nअस्मि · स्वः · स्मः', '#15803d', '#dcfce7'),
        (256, 'मध्यम पुरुष (सुनने वाला)', 'त्वम् · युवाम् · यूयम्\nअसि · स्थः · स्थ', '#2563eb', '#dbeafe'),
        (476, 'आदरसूचक (प्रथम पुरुष)', 'भवान् (पुं.) / भवती (स्त्री.)\nकरोति · पठति · गच्छति', '#ea580c', '#ffedd5'),
    ]
    for x, t, sub, col, bg in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#dcfce7" stroke="#15803d" stroke-width="2"/>'
    b2 += '<text x="169" y="48" font-size="13.5" font-weight="700" fill="#166534" text-anchor="middle">स्वयं (अहम्) — -आमि / -आवः / -आमः</text>'
    b2 += '<text x="169" y="84" font-size="11.5" fill="#1e293b" text-anchor="middle">अहं पठामि · आवां पठावः · वयं पठामः</text>'
    b2 += '<text x="169" y="116" font-size="11.5" fill="#1e293b" text-anchor="middle">अहम् अस्मि · आवां स्वः · वयं स्मः</text>'
    b2 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>'
    b2 += '<text x="491" y="48" font-size="13.5" font-weight="700" fill="#1e40af" text-anchor="middle">श्रोता (त्वम्) — -असि / -अथः / -अथ</text>'
    b2 += '<text x="491" y="84" font-size="11.5" fill="#1e293b" text-anchor="middle">त्वं पठसि · युवां पठथः · यूयं पठथ</text>'
    b2 += '<text x="491" y="116" font-size="11.5" fill="#1e293b" text-anchor="middle">त्वम् असि · युवां स्थः · यूयं स्थ</text>'
    save('purusha_matrix', 660, 186, b2, '')

    save('speaker_aham', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="15" fill="#fed7aa"/><rect x="42" y="58" width="36" height="40" rx="8" fill="#15803d"/>'
         '<text x="60" y="84" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">अहम्</text>', '')
    save('listener_tvam', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="15" fill="#fed7aa"/><rect x="42" y="58" width="36" height="40" rx="8" fill="#2563eb"/>'
         '<text x="60" y="84" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">त्वम्</text>', '')
    save('respect_bhavan', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="15" fill="#fed7aa"/><rect x="40" y="58" width="40" height="40" rx="8" fill="#ea580c"/>'
         '<text x="60" y="84" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">भवान्</text>', '')
    save('dialogue_bubble', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="22" y="28" width="76" height="54" rx="14" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<polygon points="44,82 36,96 58,82" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
