#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 7: Vocation."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp7_'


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
         stroke: str = '#1558b0', bg: str = '#ffffff', size: int = 12) -> str:
    pw = w if w > 0 else max(86, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('hero_morn', '#fef3c7', '#fdba74')
        + lgrad('hero_noon', '#dcfce7', '#86efac')
        + lgrad('hero_night', '#1e293b', '#312e81')
    )
    b = f'<rect x="0" y="0" width="240" height="230" fill="url(#{P}hero_morn)"/>'
    b += f'<rect x="240" y="0" width="240" height="230" fill="url(#{P}hero_noon)"/>'
    b += f'<rect x="480" y="0" width="240" height="230" fill="url(#{P}hero_night)"/>'
    b += '<line x1="240" y1="8" x2="240" y2="222" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="5 4"/>'
    b += '<line x1="480" y1="8" x2="480" y2="222" stroke="#ffffff" stroke-width="2.5" stroke-dasharray="5 4"/>'

    # Panel 1: Morning Hawker
    b += '<circle cx="48" cy="42" r="20" fill="#fb923c"/>'
    b += '<rect x="0" y="168" width="240" height="62" fill="#d97706" opacity="0.45"/>'
    b += '<circle cx="116" cy="94" r="14" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<path d="M100 88 Q116 74 132 88 Z" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>'
    b += '<rect x="102" y="108" width="28" height="46" rx="6" fill="#ea580c" stroke="#1e293b" stroke-width="2"/>'
    # Tray of colorful bracelets
    b += '<ellipse cx="152" cy="118" rx="22" ry="7" fill="#78350f" stroke="#451a03" stroke-width="1.8"/>'
    for bx, bc in ((140, '#ec4899'), (148, '#3b82f6'), (156, '#facc15'), (164, '#22c55e')):
        b += f'<circle cx="{bx}" cy="112" r="5.5" fill="none" stroke="{bc}" stroke-width="3"/>'

    # Panel 2: Midday Gardener
    b += '<circle cx="300" cy="40" r="18" fill="#facc15"/>'
    b += '<rect x="240" y="164" width="240" height="66" fill="#78350f"/>'
    b += '<path d="M240 164 Q360 152 480 164 V178 H240 Z" fill="#22c55e"/>'
    b += '<circle cx="362" cy="96" r="14" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<ellipse cx="362" cy="84" rx="20" ry="6" fill="#d97706" stroke="#78350f" stroke-width="1.8"/>'
    b += '<rect x="348" y="110" width="28" height="44" rx="6" fill="#16a34a" stroke="#1e293b" stroke-width="2"/>'
    # Spade digging soil
    b += '<line x1="382" y1="108" x2="404" y2="162" stroke="#92400e" stroke-width="4" stroke-linecap="round"/>'
    b += '<polygon points="396,158 412,158 404,178" fill="#94a3b8" stroke="#334155" stroke-width="1.8"/>'

    # Panel 3: Night Watchman
    b += '<circle cx="524" cy="40" r="16" fill="#fef08a"/><circle cx="531" cy="36" r="14" fill="#1e293b"/>'
    b += '<circle cx="670" cy="36" r="2.5" fill="#ffffff"/><circle cx="610" cy="46" r="2" fill="#ffffff"/>'
    b += '<rect x="480" y="168" width="240" height="62" fill="#0f172a"/>'
    # Streetlamp + watchman with lantern
    b += '<line x1="666" y1="68" x2="666" y2="170" stroke="#94a3b8" stroke-width="4"/>'
    b += '<circle cx="666" cy="64" r="11" fill="#fde047" opacity="0.85"/>'
    b += '<circle cx="586" cy="98" r="14" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<rect x="572" y="112" width="28" height="46" rx="6" fill="#2563eb" stroke="#1e293b" stroke-width="2"/>'
    b += '<rect x="610" y="126" width="14" height="20" rx="3" fill="#fde047" stroke="#b45309" stroke-width="2"/>'

    b += pill(120, 206, 'Morning: Hawker', 148, '#b85c00', '#ea580c', '#fff7ed', 12)
    b += pill(360, 206, 'Afternoon: Gardener', 160, '#15803d', '#16a34a', '#f0fdf4', 12)
    b += pill(600, 206, 'Night: Watchman', 152, '#1558b0', '#2563eb', '#eff6ff', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    b = '<rect x="8" y="8" width="644" height="199" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    cols = [
        (114, '#fff7ed', '#ea580c', '1. THE HAWKER', 'On Way to School', ['Sells colorful bracelets', 'Takes any road he wants', 'No set time to go home']),
        (330, '#f0fdf4', '#16a34a', '2. THE GARDENER', 'At Home by Garden', ['Digs soil with spade', 'Gets clothes dirty freely', 'Nobody stops him']),
        (546, '#eff6ff', '#2563eb', '3. THE WATCHMAN', 'At Night in Street', ['Walks with lantern', 'Walks back and forth', 'No one sends him to bed']),
    ]
    for cx, bg, col, hdr, sub, pts in cols:
        b += f'<rect x="{cx-94}" y="20" width="188" height="176" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b += pill(cx, 42, hdr, 160, '#ffffff', col, col, 12)
        b += f'<text x="{cx}" y="72" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{esc(sub)}</text>'
        for i, pt in enumerate(pts):
            b += pill(cx, 102 + i * 36, pt, 170, '#1e293b', col, '#ffffff', 10.5)
    save('three_vocations', 660, 215, b, '')


def build_icons() -> None:
    # 1. hawker (tray of colorful bracelets)
    save('hawker', 120, 120,
         shadow() + '<ellipse cx="60" cy="76" rx="38" ry="12" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
         '<circle cx="40" cy="60" r="12" fill="none" stroke="#ec4899" stroke-width="5"/>'
         '<circle cx="60" cy="54" r="12" fill="none" stroke="#3b82f6" stroke-width="5"/>'
         '<circle cx="80" cy="60" r="12" fill="none" stroke="#facc15" stroke-width="5"/>')

    # 2. gardener (spade + soil + leaf)
    save('gardener', 120, 120,
         shadow() + '<path d="M22 86 Q60 66 98 86 Z" fill="#78350f"/>'
         '<line x1="60" y1="22" x2="60" y2="62" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>'
         '<rect x="48" y="20" width="24" height="8" rx="4" fill="#92400e"/>'
         '<path d="M44 60 H76 L60 90 Z" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>')

    # 3. watchman (glowing street lantern)
    save('watchman', 120, 120,
         shadow() + '<path d="M46 32 Q60 16 74 32" fill="none" stroke="#1e293b" stroke-width="3.5"/>'
         '<rect x="42" y="32" width="36" height="52" rx="6" fill="#fef08a" stroke="#1e293b" stroke-width="3"/>'
         '<circle cx="60" cy="58" r="12" fill="#f97316" opacity="0.8"/>'
         '<rect x="38" y="84" width="44" height="10" rx="4" fill="#334155"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
