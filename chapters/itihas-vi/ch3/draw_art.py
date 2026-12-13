#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 3 (Aarambhik Nagar - Harappa)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('itihas_ch3_hero_bg', '#ffedd5', '#e0f2fe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#itihas_ch3_hero_bg)"/>'
    # Great Bath + Brick Citadel
    b += '<rect x="70" y="52" width="160" height="90" rx="8" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
    b += '<rect x="88" y="70" width="124" height="54" rx="4" fill="#38bdf8" stroke="#0284c7" stroke-width="2"/>'
    b += '<text x="150" y="162" font-size="12" font-weight="700" fill="#78350f" text-anchor="middle">विशाल स्नानागार (मोहनजोदड़ो)</text>'
    b += '<rect x="330" y="42" width="320" height="44" rx="22" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="490" y="69" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">हड़प्पा सभ्यता (4700 वर्ष पूर्व · सिंधु नदी)</text>'
    b += '<rect x="330" y="106" width="320" height="44" rx="22" fill="#ffffff" stroke="#1d4ed8" stroke-width="2"/>'
    b += '<text x="490" y="133" font-size="12" font-weight="700" fill="#1d4ed8" text-anchor="middle">नगर दुर्ग + निचला नगर · ढके नाले · लोथल/धौलावीरा</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect x="8" y="8" width="664" height="174" rx="14" fill="#fff7ed" stroke="#fdba74" stroke-width="2"/>'
    cols = [
        (118, 'ताँबा', 'राजस्थान व ओमान से', '#ea580c', '#ffedd5'),
        (340, 'सोना व टिन', 'कर्नाटक (सोना) · ईरान (टिन)', '#ca8a04', '#fef9c3'),
        (562, 'बहुमूल्य पत्थर', 'गुजरात व कार्निलियन मनके', '#0284c7', '#e0f2fe'),
    ]
    for cx, hd, sub, col, bg in cols:
        b2 += f'<rect x="{cx - 96}" y="38" width="192" height="114" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="78" font-size="15" font-weight="700" fill="{col}" text-anchor="middle">{hd}</text>'
        b2 += f'<text x="{cx}" y="114" font-size="11.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('harappa_trade', 680, 190, b2, '')

    save('harappa_seal', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="68" rx="6" fill="#fde68a" stroke="#78350f" stroke-width="2.5"/>'
         '<circle cx="60" cy="64" r="16" fill="#92400e"/>', '')
    save('great_bath', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="18" y="42" width="84" height="50" rx="6" fill="#d97706" stroke="#78350f" stroke-width="2"/>'
         '<rect x="30" y="52" width="60" height="30" rx="4" fill="#38bdf8"/>', '')


if __name__ == '__main__':
    build()
