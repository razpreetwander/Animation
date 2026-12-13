#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 8: What if."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp8_'


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{P}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 0, fg: str = '#1d2330',
         stroke: str = '#6b3fa0', bg: str = '#ffffff', size: int = 12) -> str:
    pw = w if w > 0 else max(86, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#6b3fa0') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.2" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = lgrad('hero_bg', '#1e1b4b', '#4c1d95', 1, 1)
    b = f'<rect width="720" height="230" fill="url(#{P}hero_bg)"/>'
    # Window with crescent moon
    b += '<rect x="34" y="28" width="90" height="96" rx="6" fill="#0f172a" stroke="#c084fc" stroke-width="3"/>'
    b += '<line x1="79" y1="28" x2="79" y2="124" stroke="#c084fc" stroke-width="2.5"/>'
    b += '<line x1="34" y1="76" x2="124" y2="76" stroke="#c084fc" stroke-width="2.5"/>'
    b += '<circle cx="60" cy="52" r="12" fill="#fde047"/><circle cx="65" cy="48" r="10" fill="#0f172a"/>'
    # Stars outside and swirling thoughts
    for sx, sy in ((104, 48), (48, 102), (270, 32), (430, 26), (620, 34), (684, 72)):
        b += f'<circle cx="{sx}" cy="{sy}" r="2.3" fill="#fef08a"/>'

    # Bed + worried awake child
    b += '<rect x="116" y="148" width="176" height="44" rx="8" fill="#78350f" stroke="#451a03" stroke-width="2"/>'
    b += '<rect x="122" y="138" width="44" height="18" rx="6" fill="#f8fafc" stroke="#cbd5e1" stroke-width="1.5"/>'
    b += '<circle cx="144" cy="128" r="14" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<circle cx="140" cy="126" r="2" fill="#1e293b"/><circle cx="149" cy="126" r="2" fill="#1e293b"/>'
    b += '<circle cx="144" cy="134" r="2.2" fill="#991b1b"/>'
    b += '<rect x="164" y="134" width="124" height="36" rx="10" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>'

    # Spinning thought bubbles -> storm of What-Ifs
    b += '<circle cx="182" cy="108" r="5" fill="#e9d5ff"/><circle cx="204" cy="92" r="8" fill="#e9d5ff"/>'
    b += '<path d="M236 96 q20 -34 56 -16 q28 -30 64 -6 q34 -22 64 4 q28 -12 42 18 q18 20 -12 38 h-204 q-24 -16 -10 -40 Z" fill="#ffffff" opacity="0.93" stroke="#a855f7" stroke-width="2.5"/>'
    b += '<text x="352" y="88" font-size="18" font-weight="700" fill="#b4232c" text-anchor="middle">WHAT IF...?</text>'
    b += pill(278, 120, 'Test?', 78, '#1558b0', '#2563eb', '#eff6ff', 11)
    b += pill(366, 120, 'Lightning?', 94, '#b85c00', '#ea580c', '#fff7ed', 11)
    b += pill(456, 120, 'Broken Kite?', 98, '#b4232c', '#dc2626', '#fef2f2', 11)

    # Floating extra mini icons on right
    b += '<polygon points="574,66 560,94 574,94 562,124 590,88 576,88" fill="#facc15" stroke="#ea580c" stroke-width="2"/>'
    b += '<polygon points="640,78 616,104 640,130 662,102" fill="#ef4444" stroke="#ffffff" stroke-width="2"/>'

    b += pill(210, 206, 'Spinning Worries at Night', 196, '#6b3fa0', '#7e22ce', '#faf5ff', 12)
    b += pill(510, 206, 'Imagined Negative Scenarios', 216, '#b4232c', '#dc2626', '#fff1f1', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    b = '<rect x="8" y="8" width="634" height="204" rx="14" fill="#faf5ff" stroke="#c084fc" stroke-width="2.2"/>'
    cols = [
        (114, '#eff6ff', '#2563eb', 'SCHOOL & PEERS', ['Cannot answer questions?', 'Teased at swimming pool?', 'Fail my class test?']),
        (325, '#fff7ed', '#ea580c', 'STRANGE & WILD FEARS', ['Green hair on chest?', 'Hit by lightning?', 'Shorter / broken kite?']),
        (536, '#fef2f2', '#dc2626', 'DEEP ANXIETIES', ['Something bad in drink?', 'Get sick and die?', 'War / parents divorce?']),
    ]
    for cx, bg, col, hdr, pts in cols:
        b += f'<rect x="{cx-94}" y="22" width="188" height="176" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += pill(cx, 44, hdr, 168, '#ffffff', col, col, 11.5)
        for i, pt in enumerate(pts):
            b += pill(cx, 92 + i * 38, pt, 172, '#1e293b', col, '#ffffff', 10.5)
    save('whatif_spiral', 650, 220, b, '')


def build_icons() -> None:
    # 1. school_test
    save('school_test', 120, 120,
         shadow() + '<rect x="30" y="22" width="60" height="74" rx="6" fill="#ffffff" stroke="#1558b0" stroke-width="3"/>'
         '<line x1="42" y1="42" x2="78" y2="42" stroke="#cbd5e1" stroke-width="4"/>'
         '<line x1="42" y1="56" x2="78" y2="56" stroke="#cbd5e1" stroke-width="4"/>'
         '<text x="60" y="84" font-size="22" font-weight="700" fill="#dc2626" text-anchor="middle">?</text>')

    # 2. pool
    save('pool', 120, 120,
         shadow() + '<rect x="20" y="42" width="80" height="50" rx="10" fill="#38bdf8" stroke="#0369a1" stroke-width="3"/>'
         '<path d="M26 62 Q43 52 60 62 T94 62" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>'
         '<path d="M26 76 Q43 66 60 76 T94 76" fill="none" stroke="#bae6fd" stroke-width="3" stroke-linecap="round"/>')

    # 3. drink
    save('drink', 120, 120,
         shadow() + '<path d="M36 28 H84 L76 92 H44 Z" fill="#e0f2fe" stroke="#0284c7" stroke-width="3"/>'
         '<path d="M40 52 H80 L76 90 H44 Z" fill="#a855f7" opacity="0.7"/>'
         '<line x1="68" y1="16" x2="60" y2="62" stroke="#dc2626" stroke-width="4" stroke-linecap="round"/>')

    # 4. tears
    save('tears', 120, 120,
         shadow() + '<path d="M60 22 Q34 58 34 72 A26 24 0 0 0 86 72 Q86 58 60 22 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="3"/>'
         '<path d="M48 64 Q46 74 52 80" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>')

    # 5. lightning
    save('lightning', 120, 120,
         shadow() + '<polygon points="68,18 36,64 58,64 48,100 86,52 64,52" fill="#facc15" stroke="#b45309" stroke-width="3"/>')

    # 6. kite_wind
    save('kite_wind', 120, 120,
         shadow() + '<polygon points="60,22 30,54 60,86 88,54" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<path d="M46 42 L74 66 M74 42 L46 66" stroke="#facc15" stroke-width="3"/>')

    # 7. height_ruler
    save('height_ruler', 120, 120,
         shadow() + '<rect x="44" y="20" width="32" height="76" rx="4" fill="#fef08a" stroke="#ca8a04" stroke-width="2.5"/>'
         + ''.join(f'<line x1="44" y1="{30+i*11}" x2="{60 if i%2==0 else 54}" y2="{30+i*11}" stroke="#78350f" stroke-width="2.2"/>' for i in range(6))
         + '<path d="M30 42 V78 M24 70 L30 80 L36 70" fill="none" stroke="#dc2626" stroke-width="3" stroke-linecap="round"/>')

    # 8. night_bed
    save('night_bed', 120, 120,
         shadow() + '<rect x="20" y="54" width="80" height="32" rx="6" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<rect x="20" y="40" width="12" height="52" rx="3" fill="#78350f"/>'
         '<rect x="28" y="48" width="24" height="14" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
         '<rect x="46" y="48" width="52" height="26" rx="6" fill="#6366f1" stroke="#312e81" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
