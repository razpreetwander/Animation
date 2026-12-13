#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Deepakam Ch 3 (Eshah Kah, Esha Ka, Etat Kim)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('dp_ch3_bg', '#eff6ff', '#fce7f3', 1, 1)
    b = '<rect width="720" height="230" fill="url(#dp_ch3_bg)"/>'
    b += '<rect x="135" y="16" width="450" height="32" rx="16" fill="#ffffff" stroke="#2563eb" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#1e40af" text-anchor="middle">तीन लिङ्ग · तीन वचन · पास (एषः) और दूर (सः) का प्रश्न-परिचय</text>'
    cards = [
        (36, 'पुंल्लिङ्ग (कः?)', 'पास: एषः / एतौ / एते\nदूर: सः / तौ / ते', '#2563eb', '#dbeafe'),
        (256, 'स्त्रीलिङ्ग (का?)', 'पास: एषा / एते / एताः\nदूर: सा / ते / ताः', '#db2777', '#fce7f3'),
        (476, 'नपुंसकलिङ्ग (किम्?)', 'पास: एतत् / एते / एतानि\nदूर: तत् / ते / तानि', '#15803d', '#dcfce7'),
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
    cols = [
        (114, 'एकवचन (1)', 'बालकः · बालिका · फलम्', '#ea580c', '#fff7ed'),
        (330, 'द्विवचन (2)', 'बालकौ · बालिके · फले', '#2563eb', '#eff6ff'),
        (546, 'बहुवचन (3+)', 'बालकाः · बालिकाः · फलानि', '#15803d', '#ecfdf5'),
    ]
    for cx, t, sub, col, bg in cols:
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="66" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="106" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('three_genders_numbers', 660, 186, b2, '')

    save('near_pointer', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="42" cy="58" r="18" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
         '<path d="M68 58 H96 M84 44 L98 58 L84 72" fill="none" stroke="#1e40af" stroke-width="5" stroke-linecap="round"/>', '')
    save('far_pointer', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="90" cy="58" r="12" fill="#db2777"/>'
         '<path d="M22 58 H72 M58 46 L72 58 L58 70" fill="none" stroke="#be185d" stroke-width="4" stroke-dasharray="6 4" stroke-linecap="round"/>', '')
    save('question_mark', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="56" r="30" fill="#fef3c7" stroke="#d97706" stroke-width="2.5"/>'
         '<text x="60" y="68" font-size="36" font-weight="700" fill="#b45309" text-anchor="middle">?</text>', '')
    save('action_verb', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="24" y="34" width="72" height="52" rx="10" fill="#dcfce7" stroke="#15803d" stroke-width="2.5"/>'
         '<text x="60" y="66" font-size="22" font-weight="700" fill="#166534" text-anchor="middle">पठति</text>', '')


if __name__ == '__main__':
    build()
