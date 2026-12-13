#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG artwork for Poorvi (VI) Ch 10: Change of Heart."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'poorvi_ch10_'


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(svgname: str, gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    full_id = f'{PREFIX}{svgname}_{gid}'
    return (
        f'<linearGradient id="{full_id}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def gid_ref(svgname: str, gid: str) -> str:
    return f'url(#{PREFIX}{svgname}_{gid})'


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    s = 'hero'
    defs = (
        lgrad(s, 'sky', '#e0f2fe', '#bbf7d0')
        + lgrad(s, 'court', '#16a34a', '#15803d')
        + lgrad(s, 'board', '#1e293b', '#0f172a')
    )
    b = f'<rect width="720" height="230" fill="{gid_ref(s, "sky")}"/>'
    # Badminton court floor
    b += f'<polygon points="40,152 680,152 720,230 0,230" fill="{gid_ref(s, "court")}"/>'
    b += '<line x1="80" y1="184" x2="640" y2="184" stroke="#ffffff" stroke-width="2.5" opacity="0.85"/>'
    b += '<line x1="360" y1="152" x2="360" y2="230" stroke="#ffffff" stroke-width="2.5" opacity="0.75"/>'
    # Badminton net in middle
    b += '<line x1="360" y1="74" x2="360" y2="175" stroke="#475569" stroke-width="4"/>'
    b += '<rect x="275" y="82" width="170" height="44" fill="#ffffff" fill-opacity="0.55" stroke="#334155" stroke-width="2"/>'
    for nx in range(295, 445, 20):
        b += f'<line x1="{nx}" y1="82" x2="{nx}" y2="126" stroke="#94a3b8" stroke-width="1"/>'
    for ny in (96, 111):
        b += f'<line x1="275" y1="{ny}" x2="445" y2="{ny}" stroke="#94a3b8" stroke-width="1"/>'

    # Left racket (Prabhat)
    b += '<g transform="translate(155, 110) rotate(-25)">'
    b += '<ellipse cx="0" cy="-24" rx="22" ry="28" fill="#dbeafe" fill-opacity="0.45" stroke="#1d4ed8" stroke-width="4"/>'
    b += '<line x1="0" y1="4" x2="0" y2="48" stroke="#1e40af" stroke-width="5" stroke-linecap="round"/>'
    b += '</g>'
    # Right racket (Surya)
    b += '<g transform="translate(565, 110) rotate(25)">'
    b += '<ellipse cx="0" cy="-24" rx="22" ry="28" fill="#fef3c7" fill-opacity="0.45" stroke="#d97706" stroke-width="4"/>'
    b += '<line x1="0" y1="4" x2="0" y2="48" stroke="#b45309" stroke-width="5" stroke-linecap="round"/>'
    b += '</g>'

    # Flying shuttlecock arc above net
    b += '<path d="M210 92 Q360 22 505 88" fill="none" stroke="#f59e0b" stroke-width="2.5" stroke-dasharray="6 4"/>'
    b += '<g transform="translate(358, 48) rotate(12)">'
    b += '<polygon points="-10,-16 10,-16 5,4 -5,4" fill="#ffffff" stroke="#475569" stroke-width="1.8"/>'
    b += '<circle cx="0" cy="8" r="6" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.8"/>'
    b += '</g>'

    # Scoreboard + Heart badge
    b += f'<rect x="64" y="136" width="112" height="62" rx="10" fill="{gid_ref(s, "board")}" stroke="#64748b" stroke-width="2.5"/>'
    b += '<text x="120" y="154" font-size="10" font-weight="700" fill="#fde047" text-anchor="middle">FAIR SCORE</text>'
    b += '<text x="95" y="182" font-size="18" font-weight="700" fill="#ffffff" text-anchor="middle">15</text>'
    b += '<text x="120" y="182" font-size="14" font-weight="700" fill="#94a3b8" text-anchor="middle">-</text>'
    b += '<text x="145" y="182" font-size="18" font-weight="700" fill="#4ade80" text-anchor="middle">15</text>'

    # Basketball on right side
    b += '<circle cx="606" cy="176" r="24" fill="#f97316" stroke="#7c2d12" stroke-width="2.5"/>'
    b += '<path d="M582 176 H630 M606 152 V200" stroke="#7c2d12" stroke-width="1.8"/>'
    b += '<path d="M589 160 Q606 176 589 192 M623 160 Q606 176 623 192" fill="none" stroke="#7c2d12" stroke-width="1.8"/>'

    # Pills across top
    b += pill(145, 34, 'Honest Scoring', 150, '#1558b0', '#1558b0', '#eff6ff', 13)
    b += pill(575, 34, 'Sporting Spirit', 155, '#1f7a3a', '#16a34a', '#f0fdf4', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Prabhat Before vs After Change
    s1 = 'prabhat_change'
    b1 = '<rect x="8" y="8" width="664" height="224" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    # Before card
    b1 += '<rect x="24" y="26" width="286" height="188" rx="14" fill="#fff1f1" stroke="#b4232c" stroke-width="2.5"/>'
    b1 += '<text x="167" y="54" font-size="16" font-weight="700" fill="#b4232c" text-anchor="middle">Prabhat Before the Change</text>'
    before_lines = [
        'Main concern: winning at any cost',
        'Avoids games he might lose',
        'Serious, anxious, alters scoreboard',
        'No lasting joy even after winning',
    ]
    for i, line in enumerate(before_lines):
        b1 += f'<text x="167" y="{88 + i*30}" font-size="12.5" fill="#1e293b" text-anchor="middle">{line}</text>'

    # Arrow middle
    b1 += '<line x1="316" y1="120" x2="354" y2="120" stroke="#1f7a3a" stroke-width="4"/>'
    b1 += '<polygon points="354,112 368,120 354,128" fill="#1f7a3a"/>'

    # After card
    b1 += '<rect x="370" y="26" width="286" height="188" rx="14" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2.5"/>'
    b1 += '<text x="513" y="54" font-size="16" font-weight="700" fill="#1f7a3a" text-anchor="middle">Prabhat After the Change</text>'
    after_lines = [
        'Tries his best &amp; enjoys playing',
        'Joins games freely (hide-and-seek)',
        'Cheerful, jokes, shows sporting spirit',
        'Classmates enjoy playing with him',
    ]
    for i, line in enumerate(after_lines):
        b1 += f'<text x="513" y="{88 + i*30}" font-size="12.5" fill="#1e293b" text-anchor="middle">{line}</text>'
    save('prabhat_change', 680, 240, b1, '')

    # 2. Past Perfect Timeline (had + past participle)
    s2 = 'past_perfect'
    b2 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    b2 += '<line x1="60" y1="106" x2="620" y2="106" stroke="#1558b0" stroke-width="4"/>'
    b2 += '<polygon points="620,99 634,106 620,113" fill="#1558b0"/>'
    # Earlier action box
    b2 += '<rect x="44" y="34" width="250" height="62" rx="12" fill="#ffffff" stroke="#6b3fa0" stroke-width="2.5"/>'
    b2 += '<text x="169" y="58" font-size="14" font-weight="700" fill="#6b3fa0" text-anchor="middle">1. Earlier Action (Past Perfect)</text>'
    b2 += '<text x="169" y="80" font-size="12.5" fill="#1e293b" text-anchor="middle">had + past participle (had played)</text>'
    b2 += '<circle cx="169" cy="106" r="7" fill="#6b3fa0"/>'
    # Later action box
    b2 += '<rect x="370" y="34" width="250" height="62" rx="12" fill="#ffffff" stroke="#1f7a3a" stroke-width="2.5"/>'
    b2 += '<text x="495" y="58" font-size="14" font-weight="700" fill="#1f7a3a" text-anchor="middle">2. Later Action / State</text>'
    b2 += '<text x="495" y="80" font-size="12.5" fill="#1e293b" text-anchor="middle">Simple / Continuous past (went)</text>'
    b2 += '<circle cx="495" cy="106" r="7" fill="#1f7a3a"/>'
    # Warning & Examples bar
    b2 += pill(210, 162, 'Negative: had not felt / had never met', 320, '#1558b0', '#1558b0', '#ffffff', 12)
    b2 += pill(516, 162, 'Avoid: had never meet / had wonned', 280, '#b4232c', '#b4232c', '#fff1f1', 12)
    save('past_perfect', 680, 220, b2, '')

    # 3. Friday Matches Announcement Board
    s3 = 'friday_matches'
    b3 = '<rect x="8" y="8" width="664" height="204" rx="14" fill="#fff6e8" stroke="#fdba74" stroke-width="2"/>'
    matches = [
        (120, 'Chess', 'Sarita &amp; Nupur', 'Scorekeeper: Vani', '1st-floor activity room', '#1558b0', '#eff6ff'),
        (340, 'Kho-Kho', 'VI-B vs VI-D', '2nd &amp; 3rd periods', 'Sports ground | Xydium Club', '#1f7a3a', '#f0fdf4'),
        (560, 'Badminton', 'Friendly match', 'Regular games period', 'Ground-floor hall', '#6b3fa0', '#f6f0ff'),
    ]
    for mx, title, line1, line2, line3, col, bg in matches:
        b3 += f'<rect x="{mx-96}" y="28" width="192" height="162" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b3 += f'<text x="{mx}" y="58" font-size="17" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        b3 += f'<text x="{mx}" y="94" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">{line1}</text>'
        b3 += f'<text x="{mx}" y="124" font-size="12" fill="#334155" text-anchor="middle">{line2}</text>'
        b3 += f'<text x="{mx}" y="154" font-size="11.5" fill="#334155" text-anchor="middle">{line3}</text>'
    save('friday_matches', 680, 220, b3, '')

    # 4. Three Magic Words (Polite Speaking)
    s4 = 'magic_words'
    b4 = '<rect x="8" y="8" width="664" height="164" rx="14" fill="#f6f0ff" stroke="#d8b4fe" stroke-width="2"/>'
    words = [
        (120, 'Please', 'Polite requests', '"Could you please...?"', '#1558b0', '#eff6ff'),
        (340, 'Sorry', 'Sincere apologies', '"I am very sorry..."', '#b4232c', '#fff1f1'),
        (560, 'Thank you', 'Gratitude', '"I truly appreciate..."', '#1f7a3a', '#f0fdf4'),
    ]
    for wx, w, sub, ex, col, bg in words:
        b4 += f'<rect x="{wx-96}" y="24" width="192" height="130" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b4 += f'<text x="{wx}" y="56" font-size="18" font-weight="700" fill="{col}" text-anchor="middle">{w}</text>'
        b4 += f'<text x="{wx}" y="86" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">{sub}</text>'
        b4 += f'<text x="{wx}" y="116" font-size="12" fill="#334155" text-anchor="middle">{ex}</text>'
    save('magic_words', 680, 180, b4, '')


def build_cards() -> None:
    # Cards for sportspersons
    # 1. Deepika Kumari (Archery)
    s = 'card_archery'
    d = lgrad(s, 'bg', '#fff7ed', '#fed7aa')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    # Archery target + bow & arrow
    b += '<circle cx="166" cy="76" r="34" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>'
    b += '<circle cx="166" cy="76" r="24" fill="#3b82f6"/>'
    b += '<circle cx="166" cy="76" r="14" fill="#ef4444"/>'
    b += '<circle cx="166" cy="76" r="6" fill="#facc15"/>'
    b += '<path d="M62 42 Q94 76 62 110" fill="none" stroke="#78350f" stroke-width="4.5" stroke-linecap="round"/>'
    b += '<line x1="62" y1="42" x2="62" y2="110" stroke="#475569" stroke-width="1.8"/>'
    b += '<line x1="56" y1="76" x2="156" y2="76" stroke="#1e293b" stroke-width="2.5"/>'
    b += '<polygon points="156,72 166,76 156,80" fill="#1e293b"/>'
    b += pill(120, 22, 'Deepika Kumari (Archery)', 190, '#9a3412', '#ea580c', '#ffffff', 12)
    save('card_archery', 240, 140, b, d)

    # 2. Neeraj Chopra (Javelin)
    s = 'card_javelin'
    d = lgrad(s, 'bg', '#eff6ff', '#bfdbfe')
    b = f'<rect width="240" height="140" rx="12" fill="{gid_ref(s, "bg")}"/>'
    # Gold medal + javelin spear
    b += '<line x1="36" y1="114" x2="206" y2="48" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/>'
    b += '<polygon points="204,44 218,43 207,53" fill="#0f172a"/>'
    b += '<circle cx="88" cy="86" r="22" fill="#facc15" stroke="#a16207" stroke-width="2.5"/>'
    b += '<path d="M78 44 L88 64 L98 44" fill="none" stroke="#dc2626" stroke-width="5"/>'
    b += '<text x="88" y="92" font-size="14" font-weight="700" fill="#854d0e" text-anchor="middle">1</text>'
    b += pill(120, 22, 'Neeraj Chopra (Javelin)', 186, '#1558b0', '#1558b0', '#ffffff', 12)
    save('card_javelin', 240, 140, b, d)


def build_icons() -> None:
    # 1. Badminton
    s = 'badminton'
    save(s, 120, 120,
         shadow()
         + '<g transform="rotate(-30 52 58)"><ellipse cx="52" cy="40" rx="18" ry="23" fill="#dbeafe" stroke="#1d4ed8" stroke-width="3"/><line x1="52" y1="63" x2="52" y2="96" stroke="#1e40af" stroke-width="4.5" stroke-linecap="round"/></g>'
         + '<polygon points="78,50 96,50 90,66 84,66" fill="#ffffff" stroke="#475569" stroke-width="2"/>'
         + '<circle cx="87" cy="70" r="5" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.5"/>')

    # 2. Basketball
    s = 'basketball'
    save(s, 120, 120,
         shadow()
         + '<circle cx="60" cy="60" r="34" fill="#f97316" stroke="#7c2d12" stroke-width="3"/>'
         + '<path d="M26 60 H94 M60 26 V94" stroke="#7c2d12" stroke-width="2"/>'
         + '<path d="M36 36 Q60 60 36 84 M84 36 Q60 60 84 84" fill="none" stroke="#7c2d12" stroke-width="2"/>')

    # 3. Chess
    s = 'chess'
    save(s, 120, 120,
         shadow()
         + '<rect x="24" y="76" width="72" height="18" rx="4" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>'
         + '<rect x="34" y="76" width="16" height="18" fill="#f8fafc"/>'
         + '<rect x="68" y="76" width="16" height="18" fill="#f8fafc"/>'
         + '<path d="M46 76 L52 44 H68 L74 76 Z" fill="#fef3c7" stroke="#78350f" stroke-width="2.5"/>'
         + '<circle cx="60" cy="36" r="10" fill="#fde68a" stroke="#78350f" stroke-width="2.5"/>'
         + '<path d="M60 20 V26 M56 23 H64" stroke="#78350f" stroke-width="2.5" stroke-linecap="round"/>')

    # 4. Kho-Kho
    s = 'khokho'
    save(s, 120, 120,
         shadow()
         + '<line x1="20" y1="86" x2="100" y2="86" stroke="#16a34a" stroke-width="4" stroke-linecap="round"/>'
         + '<rect x="24" y="34" width="8" height="52" rx="3" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
         + '<rect x="88" y="34" width="8" height="52" rx="3" fill="#b45309" stroke="#451a03" stroke-width="2"/>'
         + '<circle cx="60" cy="44" r="10" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2.5"/>'
         + '<path d="M44 74 Q60 54 76 74" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/>')

    # 5. Scoreboard
    s = 'scoreboard'
    save(s, 120, 120,
         shadow()
         + '<rect x="22" y="30" width="76" height="56" rx="8" fill="#1e293b" stroke="#475569" stroke-width="3"/>'
         + '<text x="44" y="66" font-size="22" font-weight="700" fill="#fde047" text-anchor="middle">15</text>'
         + '<text x="60" y="65" font-size="16" font-weight="700" fill="#94a3b8" text-anchor="middle">:</text>'
         + '<text x="76" y="66" font-size="22" font-weight="700" fill="#4ade80" text-anchor="middle">15</text>')

    # 6. Diary
    s = 'diary'
    save(s, 120, 120,
         shadow()
         + '<rect x="30" y="24" width="60" height="72" rx="8" fill="#f59e0b" stroke="#78350f" stroke-width="3"/>'
         + '<rect x="38" y="24" width="8" height="72" fill="#b45309"/>'
         + '<rect x="52" y="40" width="28" height="18" rx="4" fill="#fffbeb"/>'
         + '<line x1="56" y1="68" x2="80" y2="68" stroke="#fffbeb" stroke-width="2.5"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_cards()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
