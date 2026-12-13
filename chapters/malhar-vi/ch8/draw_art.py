#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG illustrations and icons for Malhar VI Ch 8 (सत्रिया और बिहू नृत्य)."""
from pathlib import Path
import unicodedata

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PFX = 'mal_ch8_'


def esc(s: str) -> str:
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def text_len(s: str) -> int:
    return sum(1 for c in s if not unicodedata.combining(c))


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{PFX}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330',
         stroke: str = '#b4232c', bg: str = '#ffffff', size: int = 13) -> str:
    w = max(w, text_len(text) * (size * 0.72) + 28)
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w:.1f}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#fef3c7', '#fde68a')
        + lgrad('hero_hill', '#2d6a4f', '#1b4332')
        + lgrad('hero_river', '#38bdf8', '#0284c7')
    )
    b = f'<rect width="720" height="230" rx="12" fill="url(#{PFX}hero_sky)"/>'
    # Sun + soft clouds
    b += '<circle cx="620" cy="54" r="28" fill="#fb923c" opacity="0.85"/>'
    b += '<path d="M90 48 Q110 34 134 44 Q156 32 174 48 Q186 58 170 64 H92 Q78 58 90 48Z" fill="#ffffff" opacity="0.8"/>'
    # Assam green hills & Brahmaputra river
    b += f'<path d="M0 132 Q160 88 340 128 T720 110 V230 H0Z" fill="url(#{PFX}hero_hill)"/>'
    b += f'<path d="M0 172 Q220 154 460 172 T720 162 V230 H0Z" fill="url(#{PFX}hero_river)"/>'
    # Banyan tree left-center stage
    b += '<rect x="134" y="96" width="24" height="80" fill="#78350f"/>'
    b += '<path d="M128 112 v50 M162 112 v48" stroke="#78350f" stroke-width="4" stroke-linecap="round"/>'
    b += '<ellipse cx="146" cy="86" rx="76" ry="34" fill="#15803d" stroke="#14532d" stroke-width="2.5"/>'
    # Stage platform
    b += '<rect x="85" y="168" width="225" height="16" rx="4" fill="#9a3412" stroke="#431407" stroke-width="2"/>'
    # Bihu dancer & dhol player silhouettes
    b += '<circle cx="170" cy="116" r="10" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
    b += '<path d="M156 128 L184 128 L194 166 L146 166 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b += '<path d="M158 134 L136 122 M182 134 L204 122" stroke="#fed7aa" stroke-width="4" stroke-linecap="round"/>'
    # Dhol on stage
    b += '<ellipse cx="242" cy="146" rx="18" ry="11" fill="#f59e0b" stroke="#78350f" stroke-width="2.2"/>'
    b += '<circle cx="242" cy="122" r="9" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
    b += '<path d="M230 132 L254 132 L258 166 L226 166 Z" fill="#f8fafc" stroke="#dc2626" stroke-width="2"/>'
    # Sattriya Satra temple arch on right
    b += '<path d="M446 176 V112 Q510 68 574 112 V176 Z" fill="#fffbeb" stroke="#b45309" stroke-width="3"/>'
    b += '<path d="M490 74 L510 50 L530 74 Z" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
    # Graceful Sattriya dancer inside arch
    b += '<circle cx="510" cy="116" r="10" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
    b += '<path d="M496 128 H524 L536 174 H484 Z" fill="#facc15" stroke="#b45309" stroke-width="2"/>'
    b += '<path d="M496 134 Q478 126 476 112 M524 134 Q542 126 544 112" stroke="#fed7aa" stroke-width="4" fill="none" stroke-linecap="round"/>'
    # Floating badges
    b += pill(178, 36, 'बोहाग बिहू (असम · अप्रैल)', 195, '#b4232c', '#dc2626', '#fff1f1', 13)
    b += pill(380, 36, 'सत्रिया (वैष्णव मठ परंपरा)', 208, '#b85c00', '#d97706', '#fffbeb', 13)
    b += pill(580, 36, 'एंजेला · एलेसेंड्रा · अनु', 195, '#1558b0', '#2563eb', '#eff6ff', 13)
    b += pill(360, 206, 'देखना → सीखना → साझा करना', 225, '#14532d', '#16a34a', '#f0fdf4', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Journey map diagram
    d1 = lgrad('jm_bg', '#eff6ff', '#dbeafe')
    b1 = f'<rect x="8" y="8" width="624" height="190" rx="14" fill="url(#{PFX}jm_bg)" stroke="#93c5fd" stroke-width="2"/>'
    b1 += '<path d="M72 92 Q185 38 310 92 T568 92" stroke="#2563eb" stroke-width="3" stroke-dasharray="6 4" fill="none"/>'
    stops = [
        (72, 92, 'लंदन', 'कल्पना', '#6b3fa0', '#f6f0ff'),
        (196, 66, 'नई दिल्ली', 'प्रस्थान', '#1558b0', '#eef5ff'),
        (320, 92, 'गुवाहाटी', 'बोहाग बिहू', '#b4232c', '#fff1f1'),
        (444, 118, 'उत्तरी असम', 'दक्षिणापथ सत्र', '#b85c00', '#fff7ed'),
        (568, 92, 'लंदन कक्षा', 'साझा करना', '#1f7a3a', '#eefaf0'),
    ]
    for sx, sy, title, sub, col, bg in stops:
        b1 += f'<circle cx="{sx}" cy="{sy}" r="12" fill="{col}" stroke="#ffffff" stroke-width="3"/>'
        b1 += pill(sx, sy - 28 if sy >= 92 else sy - 28, title, 108, col, col, bg, 12)
        b1 += f'<text x="{sx}" y="{sy + 28}" font-size="11.5" font-weight="700" fill="#1e293b" text-anchor="middle">{esc(sub)}</text>'
    b1 += pill(320, 174, 'पाठ की यात्रा: कल्पना से देखना → सीखना → साझा करना', 390, '#1558b0', '#1558b0', '#ffffff', 12.5)
    save('journey_map', 640, 206, b1, d1)

    # 2. Three forms of Bihu
    b2 = '<rect x="8" y="8" width="644" height="194" rx="14" fill="#fff7ed" stroke="#fdba74" stroke-width="2"/>'
    b2 += pill(330, 32, 'बिहू के तीन रूप (खेती, ऋतु और सामूहिक जीवन)', 340, '#b85c00', '#b85c00', '#ffffff', 13)
    cards = [
        (26, 58, 'रोंगाली या बोहाग', 'अप्रैल · बसंत-नववर्ष', 'ढोल, वाद्य व रंगीन नृत्य', '#b4232c', '#fff1f1'),
        (234, 58, 'भोगाली या माघ', 'फसल के बाद आनंद', 'पकवान व सामूहिक उत्सव', '#b85c00', '#fffbeb'),
        (442, 58, 'कोंगाली या काटी', 'खेतों में बढ़ती फसल', 'प्रार्थना व दीप परंपरा', '#1f7a3a', '#eefaf0'),
    ]
    for x, y, t1, t2, t3, col, bg in cards:
        b2 += f'<rect x="{x}" y="{y}" width="192" height="122" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{x+96}" y="{y+30}" font-size="14" font-weight="700" fill="{col}" text-anchor="middle">{esc(t1)}</text>'
        b2 += f'<line x1="{x+24}" y1="{y+44}" x2="{x+168}" y2="{y+44}" stroke="{col}" stroke-width="1.5" opacity="0.4"/>'
        b2 += f'<text x="{x+96}" y="{y+70}" font-size="12.5" font-weight="700" fill="#1e293b" text-anchor="middle">{esc(t2)}</text>'
        b2 += f'<text x="{x+96}" y="{y+96}" font-size="12" fill="#334155" text-anchor="middle">{esc(t3)}</text>'
    save('bihu_three_types', 660, 210, b2, '')

    # 3. Sattriya tradition & Jay-Vijay Katha
    b3 = '<rect x="8" y="8" width="624" height="184" rx="14" fill="#f6f0ff" stroke="#d8b4fe" stroke-width="2"/>'
    b3 += '<rect x="24" y="24" width="276" height="152" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2.2"/>'
    b3 += pill(162, 48, 'सत्र = वैष्णव मठ परंपरा', 210, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b3 += '<text x="162" y="84" font-size="12.5" fill="#1e293b" text-anchor="middle">• मठ के युवा साधुओं द्वारा प्रारंभ</text>'
    b3 += '<text x="162" y="108" font-size="12.5" fill="#1e293b" text-anchor="middle">• बाद में पुरुष व महिला दोनों कलाकार</text>'
    b3 += '<text x="162" y="132" font-size="12.5" font-weight="700" fill="#1f7a3a" text-anchor="middle">• केवल पुरुष नृत्य का अनुमान बदला</text>'
    b3 += '<text x="162" y="156" font-size="12" fill="#475569" text-anchor="middle">(प्रिया और रीता से मुद्राएँ सीखीं)</text>'
    b3 += '<rect x="336" y="24" width="280" height="152" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2.2"/>'
    b3 += pill(476, 48, 'जय-विजय की कथा व अभिनय', 224, '#b85c00', '#b85c00', '#fff7ed', 13)
    b3 += '<text x="476" y="84" font-size="12.5" fill="#1e293b" text-anchor="middle">• विष्णु के द्वारपाल → ऋषियों का शाप</text>'
    b3 += '<text x="476" y="108" font-size="12.5" fill="#1e293b" text-anchor="middle">• विष्णु जी का मुक्ति वचन</text>'
    b3 += '<text x="476" y="132" font-size="12.5" font-weight="700" fill="#b4232c" text-anchor="middle">• चाल, मुद्रा और अभिनय से कथा</text>'
    b3 += '<text x="476" y="156" font-size="12" fill="#475569" text-anchor="middle">(केवल ताल पर शरीर चलाना नहीं)</text>'
    save('sattriya_katha', 640, 200, b3, '')


def build_cards() -> None:
    save('card_bihu', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#fff1f1" stroke="#fca5a5" stroke-width="2"/>'
         '<ellipse cx="88" cy="64" rx="34" ry="20" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="56" cy="64" rx="8" ry="18" fill="#fef3c7" stroke="#78350f" stroke-width="2"/>'
         '<ellipse cx="120" cy="64" rx="8" ry="18" fill="#fef3c7" stroke="#78350f" stroke-width="2"/>'
         '<path d="M144 44 L178 36 L172 52 L144 52Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
         '<path d="M40 94 Q110 82 180 94" stroke="#15803d" stroke-width="4" fill="none"/>')

    save('card_sattriya', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#f6f0ff" stroke="#d8b4fe" stroke-width="2"/>'
         '<path d="M52 104 V46 Q110 18 168 46 V104 Z" fill="#fffbeb" stroke="#7e22ce" stroke-width="2.5"/>'
         '<circle cx="110" cy="52" r="9" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
         '<path d="M98 63 H122 L132 100 H88 Z" fill="#facc15" stroke="#b45309" stroke-width="2"/>')

    save('card_friendship', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#eefaf0" stroke="#86efac" stroke-width="2"/>'
         '<circle cx="76" cy="50" r="12" fill="#fed7aa" stroke="#7c2d12" stroke-width="2"/>'
         '<path d="M62 64 H90 L94 98 H58 Z" fill="#3b82f6"/>'
         '<circle cx="144" cy="50" r="12" fill="#fdba74" stroke="#7c2d12" stroke-width="2"/>'
         '<path d="M130 64 H158 L162 98 H126 Z" fill="#ec4899"/>'
         '<path d="M90 74 Q110 66 130 74" stroke="#15803d" stroke-width="3" fill="none"/>')

    save('card_camera', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
         '<rect x="62" y="48" width="84" height="48" rx="8" fill="#1e293b" stroke="#0f172a" stroke-width="2.5"/>'
         '<circle cx="80" cy="36" r="14" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
         '<circle cx="118" cy="36" r="14" fill="#475569" stroke="#1e293b" stroke-width="2.5"/>'
         '<polygon points="146,60 170,50 170,90 146,80" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'
         '<circle cx="104" cy="72" r="14" fill="#60a5fa" stroke="#ffffff" stroke-width="2"/>')


def build_icons() -> None:
    save('ic_camera', 120, 120,
         shadow() + '<rect x="26" y="48" width="56" height="36" rx="7" fill="#334155" stroke="#0f172a" stroke-width="2.5"/>'
         '<circle cx="40" cy="36" r="10" fill="#64748b" stroke="#0f172a" stroke-width="2"/>'
         '<circle cx="64" cy="36" r="10" fill="#64748b" stroke="#0f172a" stroke-width="2"/>'
         '<polygon points="82,58 98,50 98,82 82,74" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>')

    save('ic_satra', 120, 120,
         shadow() + '<path d="M24 94 V50 Q60 22 96 50 V94 Z" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
         '<path d="M46 94 V64 Q60 50 74 64 V94 Z" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>')

    save('ic_dancer', 120, 120,
         shadow() + '<circle cx="60" cy="32" r="10" fill="#fed7aa" stroke="#7c2d12" stroke-width="2.5"/>'
         '<path d="M48 44 H72 L86 90 H34 Z" fill="#dc2626" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<path d="M48 50 Q28 42 26 28 M72 50 Q92 42 94 28" stroke="#7c2d12" stroke-width="3.5" fill="none" stroke-linecap="round"/>')

    save('ic_mudra', 120, 120,
         shadow() + '<path d="M46 90 V54 Q46 44 52 44 Q58 44 58 56 V40 Q58 30 64 30 Q70 30 70 44 V58 Q76 48 82 52 Q86 58 76 76 L70 90 Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2.5"/>'
         '<circle cx="52" cy="36" r="5" fill="none" stroke="#b4232c" stroke-width="2"/>')

    save('ic_mic', 120, 120,
         shadow() + '<rect x="46" y="22" width="28" height="42" rx="14" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<path d="M36 52 A24 24 0 0 0 84 52" fill="none" stroke="#1e293b" stroke-width="3"/>'
         '<line x1="60" y1="76" x2="60" y2="94" stroke="#1e293b" stroke-width="3.5"/>'
         '<line x1="44" y1="94" x2="76" y2="94" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_cards()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
