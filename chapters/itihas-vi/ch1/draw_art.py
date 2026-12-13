#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 1 (Kya, Kab, Kahan aur Kaise)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('itihas_ch1_hero_bg', '#fef3c7', '#ffedd5', 1, 1)
    b = '<rect width="720" height="230" fill="url(#itihas_ch1_hero_bg)"/>'
    # Palm leaf manuscript & stone inscription motifs
    b += '<rect x="58" y="48" width="185" height="90" rx="18" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
    b += '<line x1="84" y1="78" x2="216" y2="78" stroke="#92400e" stroke-width="2.5"/><line x1="84" y1="98" x2="216" y2="98" stroke="#92400e" stroke-width="2.5"/>'
    b += '<text x="150" y="124" font-size="12" font-weight="700" fill="#78350f" text-anchor="middle">पाण्डुलिपि (ताड़/भुर्ज)</text>'
    b += '<polygon points="480,44 650,44 666,144 468,144" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
    b += '<text x="566" y="100" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">अभिलेख (कठोर सतह)</text>'
    b += '<rect x="255" y="46" width="205" height="44" rx="22" fill="#ffffff" stroke="#b45309" stroke-width="2.2"/>'
    b += '<text x="358" y="73" font-size="13" font-weight="700" fill="#92400e" text-anchor="middle">क्या, कब, कहाँ और कैसे?</text>'
    b += '<rect x="145" y="172" width="430" height="36" rx="18" fill="#ffffff" stroke="#15803d" stroke-width="2"/>'
    b += '<text x="360" y="195" font-size="11.5" font-weight="700" fill="#15803d" text-anchor="middle">कृषि 8000 वर्ष पूर्व · सिंधु नगर 4700 वर्ष पूर्व · मगध 2500 वर्ष पूर्व</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
    tl = [
        (120, '8000 वर्ष पूर्व', 'कृषि का आरंभ (सुलेमान-किरथर)', '#15803d', '#dcfce7'),
        (340, '4700 वर्ष पूर्व', 'सिंधु सभ्यता के प्रथम नगर', '#b45309', '#fef3c7'),
        (560, '2500 वर्ष पूर्व', 'गंगा घाटी के नगर (मगध)', '#1d4ed8', '#dbeafe'),
    ]
    for i, (cx, hd, sub, col, bg) in enumerate(tl):
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="114" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="78" font-size="14.5" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b2 += f'<line x1="{cx + 98}" y1="95" x2="{cx + 122}" y2="95" stroke="#64748b" stroke-width="3"/>'
    save('history_timeline', 680, 190, b2, '')

    save('manuscript_leaf', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="18" y="38" width="84" height="44" rx="10" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
         '<line x1="32" y1="54" x2="88" y2="54" stroke="#78350f" stroke-width="3"/><line x1="32" y1="68" x2="88" y2="68" stroke="#78350f" stroke-width="3"/>', '')
    save('stone_edict', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<polygon points="28,92 38,28 84,28 94,92" fill="#cbd5e1" stroke="#475569" stroke-width="2.5"/>'
         '<line x1="46" y1="50" x2="76" y2="50" stroke="#334155" stroke-width="3"/><line x1="44" y1="66" x2="78" y2="66" stroke="#334155" stroke-width="3"/>', '')
    save('archaeology_pot', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="68" rx="28" ry="26" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="44" y="30" width="32" height="14" rx="4" fill="#b45309" stroke="#78350f" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
