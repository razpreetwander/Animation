#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 9 (Vyapari Rajya aur Tirthyatri)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = (
        lg('ih_ch9_bg', '#fffbeb', '#eff6ff', 1, 1)
        + lg('ih_ch9_c1', '#ffffff', '#fef3c7', 0, 1)
        + lg('ih_ch9_c2', '#ffffff', '#dbeafe', 0, 1)
        + lg('ih_ch9_c3', '#ffffff', '#fce7f3', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch9_bg)"/>'
    b += '<rect x="135" y="18" width="450" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="39" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">दक्षिण भारत व्यापार · संगम मुवेन्दार · सिल्क रूट · बौद्ध तीर्थयात्री</text>'
    cards = [
        (36, 'काला सोना व मुवेन्दार', 'काली मिर्च (रोम व्यापार)\nचोल · चेर · पाण्ड्य व सातवाहन', 'ih_ch9_c1', '#d97706'),
        (256, 'रेशम मार्ग (सिल्क रूट)', 'चीन (7000 साल) व कुषाण\nकनिष्क, अश्वघोष व महायान', 'ih_ch9_c2', '#2563eb'),
        (476, 'चीनी यात्री व भक्ति', 'फा-शिएन · ह्वेन त्सांग · इत्सिंग\nभगवदगीता (शिव, विष्णु, दुर्गा)', 'ih_ch9_c3', '#db2777'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="68" width="208" height="136" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="82" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="101" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="138" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="164" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    save(
        'pepper_gold', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<circle cx="48" cy="64" r="18" fill="#1e293b" stroke="#0f172a" stroke-width="2.5"/>'
        '<circle cx="72" cy="68" r="16" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>'
        '<circle cx="60" cy="46" r="14" fill="#0f172a"/>'
        '<circle cx="44" cy="58" r="4" fill="#94a3b8"/>'
        '<rect x="26" y="84" width="68" height="14" rx="7" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>', ''
    )
    save(
        'silk_ship', 120, 120,
        '<ellipse cx="60" cy="106" rx="38" ry="5" fill="#0284c730"/>'
        '<path d="M22 76 L98 76 L86 96 L34 96 Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
        '<line x1="58" y1="26" x2="58" y2="76" stroke="#451a03" stroke-width="3"/>'
        '<path d="M60 28 Q92 48 60 68 Z" fill="#fef3c7" stroke="#d97706" stroke-width="2"/>'
        '<path d="M56 36 Q32 52 56 68 Z" fill="#fde68a" stroke="#d97706" stroke-width="2"/>', ''
    )
    save(
        'traveler_scroll', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<rect x="30" y="26" width="60" height="72" rx="6" fill="#fef9c3" stroke="#ca8a04" stroke-width="2.5"/>'
        '<rect x="24" y="22" width="72" height="10" rx="5" fill="#b45309"/>'
        '<rect x="24" y="92" width="72" height="10" rx="5" fill="#b45309"/>'
        '<line x1="42" y1="48" x2="78" y2="48" stroke="#854d0e" stroke-width="2.5"/>'
        '<line x1="42" y1="62" x2="78" y2="62" stroke="#854d0e" stroke-width="2.5"/>'
        '<line x1="42" y1="76" x2="66" y2="76" stroke="#854d0e" stroke-width="2.5"/>', ''
    )


if __name__ == '__main__':
    build()
