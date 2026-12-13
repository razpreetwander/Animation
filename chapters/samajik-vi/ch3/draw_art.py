#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 3 (Sarkar Kya Hai)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 175, fg: str = '#1e293b', stroke: str = '#1d4ed8', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    defs = lg('samajik_ch3_hero_bg', '#eff6ff', '#fefce8', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch3_hero_bg)"/>'
    # Parliament / Pillars graphic center
    b += '<polygon points="240,78 360,36 480,78" fill="#f59e0b" stroke="#92400e" stroke-width="2.5"/>'
    b += '<rect x="255" y="78" width="210" height="90" fill="#ffffff" stroke="#b45309" stroke-width="2.5"/>'
    for px in (278, 326, 374, 422):
        b += f'<rect x="{px}" y="86" width="16" height="74" fill="#fde68a" stroke="#b45309" stroke-width="1.5"/>'
    b += '<rect x="235" y="168" width="250" height="16" rx="4" fill="#92400e"/>'
    b += pill(125, 64, '3 अंग: विधायिका, कार्यपालिका, न्यायपालिका', 235, '#1d4ed8', '#2563eb', 10.5)
    b += pill(125, 134, '3 स्तर: राष्ट्रीय · राज्य · स्थानीय', 225, '#15803d', '#16a34a', 11)
    b += pill(595, 64, 'लोकतंत्र बनाम राजतंत्र', 180, '#7c3aed', '#7c3aed', 11.5)
    b += pill(595, 134, 'सफ्रेज: अमेरिका 1920 · इंग्लैंड 1928', 218, '#b91c1c', '#dc2626', 10.5)
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="190" rx="14" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
    cards = [
        (170, 103, '1. लोकतांत्रिक सरकार', 'वास्तविक शक्ति जनता के पास (वोट द्वारा प्रतिनिधि)', '#16a34a', '#dcfce7'),
        (510, 103, '2. राजतंत्र सरकार', 'निर्णय शक्ति राजा/रानी के पास (निरंकुश)', '#dc2626', '#fee2e2'),
    ]
    for cx, cy, hd, sub, col, bg in cards:
        b2 += f'<rect x="{cx - 148}" y="{cy - 54}" width="296" height="108" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="{cy - 14}" font-size="15.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="{cy + 20}" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('democracy_vs_monarchy', 680, 206, b2, '')

    save('ballot_vote', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="48" width="68" height="52" rx="6" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<rect x="44" y="24" width="32" height="32" rx="3" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>', '')
    save('crown_monarch', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="22,84 30,36 48,60 60,28 72,60 90,36 98,84" fill="#facc15" stroke="#b45309" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
