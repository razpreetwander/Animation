#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 5: Where Do All the Teachers Go."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp5_'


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


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#6b3fa0') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.2" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def build_hero() -> None:
    defs = lgrad('hero_sky', '#fde68a', '#93c5fd', 1, 0) + lgrad('hero_grass', '#4ade80', '#16a34a')
    b = f'<rect width="720" height="230" fill="url(#{P}hero_sky)"/>'
    b += f'<path d="M0 170 Q360 144 720 170 V230 H0 Z" fill="url(#{P}hero_grass)"/>'
    b += '<path d="M120 175 Q320 185 520 205 L560 230 H180 Z" fill="#fef3c7" opacity="0.85"/>'

    # School building with 4 o'clock clock
    b += '<rect x="34" y="76" width="136" height="96" rx="4" fill="#fca5a5" stroke="#991b1b" stroke-width="2.5"/>'
    b += '<polygon points="24,78 102,38 180,78" fill="#b91c1c" stroke="#7f1d1d" stroke-width="2.5"/>'
    b += '<circle cx="102" cy="96" r="18" fill="#ffffff" stroke="#1e293b" stroke-width="2"/>'
    # 4 o'clock hands
    b += '<line x1="102" y1="96" x2="102" y2="83" stroke="#1e293b" stroke-width="2.5" stroke-linecap="round"/>'
    b += '<line x1="102" y1="96" x2="112" y2="102" stroke="#dc2626" stroke-width="2.5" stroke-linecap="round"/>'
    b += '<rect x="86" y="130" width="32" height="42" rx="3" fill="#78350f"/>'

    # Teacher walking with satchel + glasses
    b += '<rect x="278" y="122" width="32" height="46" rx="8" fill="#6b3fa0" stroke="#1e293b" stroke-width="2"/>'
    b += '<circle cx="294" cy="102" r="15" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<path d="M279 100 Q294 82 309 100 Q294 94 279 100 Z" fill="#451a03"/>'
    b += '<circle cx="289" cy="102" r="4" fill="none" stroke="#1e293b" stroke-width="1.5"/>'
    b += '<circle cx="299" cy="102" r="4" fill="none" stroke="#1e293b" stroke-width="1.5"/>'
    b += '<rect x="306" y="136" width="16" height="20" rx="3" fill="#b45309" stroke="#78350f" stroke-width="1.8"/>'

    # Curious young poet peeking with magnifying glass + floating question bubbles
    b += '<rect x="444" y="134" width="24" height="36" rx="6" fill="#2563eb" stroke="#1e293b" stroke-width="2"/>'
    b += '<circle cx="456" cy="116" r="13" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    b += '<path d="M443 113 Q456 98 469 113 Q456 108 443 113 Z" fill="#1e293b"/>'
    b += '<circle cx="426" cy="126" r="11" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>'
    b += '<line x1="434" y1="134" x2="444" y2="146" stroke="#78350f" stroke-width="3.5" stroke-linecap="round"/>'
    # Thought clouds on right
    b += '<circle cx="516" cy="106" r="5" fill="#ffffff"/><circle cx="534" cy="92" r="8" fill="#ffffff"/>'
    b += '<ellipse cx="614" cy="68" rx="84" ry="42" fill="#ffffff" stroke="#6b3fa0" stroke-width="2.5"/>'
    b += '<text x="614" y="64" font-size="13" font-weight="700" fill="#6b3fa0" text-anchor="middle">Where do they go</text>'
    b += '<text x="614" y="84" font-size="13" font-weight="700" fill="#b85c00" text-anchor="middle">at 4 o\'clock?</text>'

    b += pill(102, 204, '4:00 PM School Over', 164, '#b4232c', '#b4232c', '#fff1f1', 12)
    b += pill(314, 204, 'Teacher Walks Home', 168, '#6b3fa0', '#6b3fa0', '#faf5ff', 12)
    b += pill(556, 204, 'Poet Investigates & Writes', 194, '#1558b0', '#1558b0', '#eff6ff', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # Curious Mind-Map
    b = '<rect x="8" y="8" width="634" height="204" rx="14" fill="#faf5ff" stroke="#c084fc" stroke-width="2.2"/>'
    # Center node
    b += '<ellipse cx="325" cy="110" rx="86" ry="38" fill="#6b3fa0" stroke="#4c1d95" stroke-width="2.5"/>'
    b += '<text x="325" y="106" font-size="14" font-weight="700" fill="#ffffff" text-anchor="middle">Young Poet\'s</text>'
    b += '<text x="325" y="125" font-size="13" font-weight="700" fill="#fde68a" text-anchor="middle">4 o\'clock Questions</text>'

    nodes = [
        (134, 52, 212, '#eff6ff', '#2563eb', 'Live in ordinary homes?', 246, 86, 178, 66),
        (516, 52, 212, '#fff7ed', '#ea580c', 'Do cleaning & washing?', 404, 86, 472, 66),
        (134, 168, 218, '#fef2f2', '#dc2626', 'Struggle with spellings?', 246, 134, 178, 154),
        (516, 168, 226, '#f0fdf4', '#16a34a', 'Misplace books / dirty clothes?', 404, 134, 472, 154),
    ]
    for nx, ny, nw, bg, col, lbl, lx1, ly1, lx2, ly2 in nodes:
        b += leader(lx1, ly1, lx2, ly2, col)
        b += pill(nx, ny, lbl, nw, col, col, bg, 12)
    save('teacher_questions', 650, 220, b, '')


def build_icons() -> None:
    # 1. school_clock
    save('school_clock', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#ffffff" stroke="#1558b0" stroke-width="4"/>'
         '<circle cx="60" cy="58" r="28" fill="#eff6ff"/>'
         '<line x1="60" y1="58" x2="60" y2="36" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>'
         '<line x1="60" y1="58" x2="77" y2="68" stroke="#dc2626" stroke-width="3.5" stroke-linecap="round"/>'
         '<circle cx="60" cy="58" r="3.5" fill="#1e293b"/>')

    # 2. ordinary_home
    save('ordinary_home', 120, 120,
         shadow() + '<rect x="30" y="54" width="60" height="42" rx="3" fill="#fef3c7" stroke="#92400e" stroke-width="2.5"/>'
         '<polygon points="22,56 60,26 98,56" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<rect x="52" y="68" width="16" height="28" rx="2" fill="#78350f"/>')

    # 3. cleaning
    save('cleaning', 120, 120,
         shadow() + '<line x1="42" y1="22" x2="66" y2="66" stroke="#92400e" stroke-width="5" stroke-linecap="round"/>'
         '<polygon points="56,64 76,60 88,92 48,94" fill="#facc15" stroke="#a16207" stroke-width="2.5"/>'
         '<line x1="60" y1="78" x2="58" y2="92" stroke="#a16207" stroke-width="1.8"/>'
         '<line x1="72" y1="76" x2="76" y2="91" stroke="#a16207" stroke-width="1.8"/>')

    # 4. washing
    save('washing', 120, 120,
         shadow() + '<path d="M26 52 H94 L86 90 H34 Z" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<circle cx="46" cy="44" r="9" fill="#ffffff" stroke="#7dd3fc" stroke-width="2"/>'
         '<circle cx="62" cy="40" r="11" fill="#ffffff" stroke="#7dd3fc" stroke-width="2"/>'
         '<circle cx="76" cy="46" r="8" fill="#ffffff" stroke="#7dd3fc" stroke-width="2"/>')

    # 5. books
    save('books', 120, 120,
         shadow() + '<rect x="28" y="64" width="64" height="16" rx="4" fill="#2563eb" stroke="#1e3a8a" stroke-width="2"/>'
         '<rect x="32" y="46" width="56" height="16" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
         '<rect x="36" y="28" width="48" height="16" rx="4" fill="#ea580c" stroke="#7c2d12" stroke-width="2"/>')

    # 6. clothes
    save('clothes', 120, 120,
         shadow() + '<path d="M34 34 L48 26 H72 L86 34 L98 52 L82 60 L76 48 V92 H44 V48 L38 60 L22 52 Z" fill="#4ade80" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="56" cy="64" r="5" fill="#a16207" opacity="0.65"/><circle cx="68" cy="76" r="4" fill="#a16207" opacity="0.65"/>')

    # 7. footprints
    save('footprints', 120, 120,
         shadow() + '<ellipse cx="42" cy="48" rx="10" ry="16" transform="rotate(-12 42 48)" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
         '<ellipse cx="44" cy="70" rx="7" ry="8" fill="#16a34a" stroke="#14532d" stroke-width="2"/>'
         '<ellipse cx="76" cy="36" rx="10" ry="16" transform="rotate(10 76 36)" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
         '<ellipse cx="74" cy="58" rx="7" ry="8" fill="#22c55e" stroke="#14532d" stroke-width="2"/>')

    # 8. poem_pen
    save('poem_pen', 120, 120,
         shadow() + '<rect x="26" y="26" width="54" height="68" rx="6" fill="#fffbeb" stroke="#b45309" stroke-width="2.5"/>'
         '<line x1="36" y1="42" x2="68" y2="42" stroke="#cbd5e1" stroke-width="3"/>'
         '<line x1="36" y1="54" x2="68" y2="54" stroke="#cbd5e1" stroke-width="3"/>'
         '<line x1="36" y1="66" x2="58" y2="66" stroke="#cbd5e1" stroke-width="3"/>'
         '<path d="M68 78 L96 36 L102 42 L74 84 L64 88 Z" fill="#6b3fa0" stroke="#4c1d95" stroke-width="2"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
