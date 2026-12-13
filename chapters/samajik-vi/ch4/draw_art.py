#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Samajik Ch 4 (Loktantrik Sarkar Ke Mukhya Tatva)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def pill(x: float, y: float, text: str, w: float = 175, fg: str = '#1e293b', stroke: str = '#16a34a', size: int = 11.5) -> str:
    return (
        f'<rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" fill="#ffffff" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" fill="{fg}" text-anchor="middle">{text}</text>'
    )


def build() -> None:
    defs = lg('samajik_ch4_hero_bg', '#dcfce7', '#eff6ff', 1, 1)
    b = '<rect width="720" height="230" fill="url(#samajik_ch4_hero_bg)"/>'
    pillars = [
        (165, '1. भागीदारी', 'हर 5 वर्ष में वोट + धरना/आंदोलन', '#2563eb', '#dbeafe'),
        (360, '2. विवादों का समाधान', 'संविधान व कानून द्वारा न्यायपूर्ण हल', '#ea580c', '#ffedd5'),
        (555, '3. समानता एवं न्याय', 'मौलिक अधिकार · अस्पृश्यता पर रोक', '#15803d', '#dcfce7'),
    ]
    for cx, hd, sub, col, bg in pillars:
        b += f'<rect x="{cx - 88}" y="44" width="176" height="142" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b += f'<text x="{cx}" y="94" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b += f'<text x="{cx}" y="132" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
    b += pill(360, 26, 'लोकतांत्रिक सरकार के मुख्य तत्त्व', 240, '#1e3a8a', '#1d4ed8')
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#f0fdf4" stroke="#86efac" stroke-width="2"/>'
    acts = [
        (118, 'चुनाव (हर 5 वर्ष)', '#2563eb'),
        (266, 'धरना व जुलूस', '#ea580c'),
        (414, 'हड़ताल व अभियान', '#dc2626'),
        (562, 'चिपको / नर्मदा आंदोलन', '#15803d'),
    ]
    for cx, txt, col in acts:
        b2 += f'<rect x="{cx - 68}" y="46" width="136" height="96" rx="12" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="100" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{txt}</text>'
    save('participation_modes', 680, 190, b2, '')

    save('vote_hand', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="28" y="48" width="64" height="50" rx="8" fill="#2563eb" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<rect x="44" y="24" width="32" height="28" rx="3" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>', '')
    save('justice_hammer', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="34" y="34" width="52" height="22" rx="6" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
         '<line x1="60" y1="56" x2="60" y2="96" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>', '')


if __name__ == '__main__':
    build()
