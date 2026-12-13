#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 6: The Wonderful Words."""
from pathlib import Path
import html
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp6_'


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


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{P}{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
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
    defs = (
        lgrad('hero_bg', '#312e81', '#0f766e', 1, 0)
        + rgrad('hero_aura', '#fde047', '#fde04700')
    )
    b = f'<rect width="720" height="230" fill="url(#{P}hero_bg)"/>'
    # Stars
    for sx, sy, sr in ((54, 34, 2.2), (160, 24, 1.8), (280, 40, 2.5), (450, 28, 2.2), (650, 36, 2.6), (690, 90, 1.8)):
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fef08a" opacity="0.85"/>'
    # Glowing head silhouette + wellspring fountain on left
    b += f'<circle cx="150" cy="112" r="78" fill="url(#{P}hero_aura)" opacity="0.45"/>'
    b += '<path d="M110 185 V152 Q86 144 88 112 Q88 70 135 66 Q178 66 184 106 Q192 122 184 134 L174 152 V185 Z" fill="#c084fc" stroke="#ffffff" stroke-width="2.5" opacity="0.9"/>'
    # Fountain sparkles rising from mind
    b += '<path d="M135 76 Q126 44 104 38 M138 74 Q146 38 172 34 M136 74 Q136 42 136 24" fill="none" stroke="#fde047" stroke-width="2.5" stroke-dasharray="4 3"/>'
    for bx, by in ((104, 38), (136, 24), (172, 34)):
        b += f'<circle cx="{bx}" cy="{by}" r="5.5" fill="#fde047"/>'

    # Center: Open cage + Golden "WORDS" Key
    b += '<path d="M320 156 V88 A40 34 0 0 1 400 88 V156 Z" fill="#1e1b4b" fill-opacity="0.4" stroke="#fde68a" stroke-width="2.5"/>'
    for kx in (338, 360, 382):
        b += f'<line x1="{kx}" y1="60" x2="{kx}" y2="156" stroke="#fde68a" stroke-width="1.8" opacity="0.65"/>'
    # Open door swinging right
    b += '<rect x="396" y="96" width="24" height="54" rx="2" fill="#facc15" fill-opacity="0.35" stroke="#fde047" stroke-width="2" transform="skewY(-14)"/>'
    # Golden key
    b += '<circle cx="282" cy="120" r="14" fill="none" stroke="#facc15" stroke-width="4.5"/>'
    b += '<path d="M296 120 H340 V132 M326 120 V130" fill="none" stroke="#facc15" stroke-width="4.5" stroke-linecap="round"/>'

    # Right: Soaring glowing thought-birds + idea star
    for bx, by, col in ((472, 92, '#38bdf8'), (540, 66, '#f472b6'), (606, 98, '#facc15')):
        b += f'<path d="M{bx-22} {by} Q{bx-8} {by-18} {bx} {by} Q{bx+8} {by-18} {bx+22} {by}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round"/>'
    b += '<circle cx="628" cy="134" r="24" fill="#fde047" stroke="#f59e0b" stroke-width="2.5"/>'
    b += '<text x="628" y="139" font-size="13" font-weight="700" fill="#78350f" text-anchor="middle">IDEA!</text>'

    b += pill(146, 206, 'Mind: Wellspring', 152, '#6b3fa0', '#7e22ce', '#faf5ff', 12)
    b += pill(360, 206, 'Words Unlock Thoughts', 184, '#b85c00', '#d97706', '#fffbeb', 12)
    b += pill(574, 206, 'Ideas Set Free!', 152, '#0f766e', '#0d9488', '#f0fdfa', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # Words Freedom & Nourishment Diagram
    b = '<rect x="8" y="8" width="308" height="204" rx="14" fill="#fff7ed" stroke="#ea580c" stroke-width="2.2"/>'
    b += '<rect x="334" y="8" width="308" height="204" rx="14" fill="#faf5ff" stroke="#7e22ce" stroke-width="2.2"/>'
    b += pill(162, 32, '1. Nourishment & Attire', 194, '#9a3412', '#ea580c', '#ffffff', 12)
    b += pill(488, 32, '2. Setting Thoughts Free', 194, '#581c87', '#7e22ce', '#ffffff', 12)

    # Left panel: glowing thought orb + scarf attire + golden nourishment drops
    b += '<circle cx="162" cy="108" r="36" fill="#fed7aa" stroke="#ea580c" stroke-width="2.5"/>'
    b += '<text x="162" y="106" font-size="12" font-weight="700" fill="#7c2d12" text-anchor="middle">THOUGHT</text>'
    b += '<path d="M126 122 Q162 142 198 122" fill="none" stroke="#2563eb" stroke-width="8" stroke-linecap="round"/>'
    b += '<path d="M178 130 L188 156 L172 152 Z" fill="#2563eb"/>'
    b += pill(90, 178, 'Form & Vitality', 124, '#b85c00', '#ea580c', '#ffffff', 11)
    b += pill(234, 178, 'Body & Dress', 114, '#1558b0', '#2563eb', '#ffffff', 11)

    # Right panel: open cage + soaring bird + key
    b += '<path d="M448 148 V92 A34 28 0 0 1 516 92 V148 Z" fill="#f3e8ff" stroke="#6b3fa0" stroke-width="2.5"/>'
    b += '<path d="M532 82 Q546 66 558 80 Q570 66 584 82" fill="none" stroke="#16a34a" stroke-width="4" stroke-linecap="round"/>'
    b += leader(558, 86, 560, 134, '#16a34a')
    b += pill(556, 146, 'Set Free!', 92, '#15803d', '#16a34a', '#f0fdf4', 11)
    b += pill(488, 182, 'Only Right Words Unlock Ideas', 226, '#581c87', '#7e22ce', '#ffffff', 11)
    save('words_freedom', 650, 220, b, '')


def build_icons() -> None:
    # 1. wellspring
    save('wellspring', 120, 120,
         shadow() + '<ellipse cx="60" cy="86" rx="34" ry="12" fill="#38bdf8" stroke="#0369a1" stroke-width="2.5"/>'
         '<path d="M60 86 V42 Q42 28 32 46 M60 86 V42 Q78 28 88 46" fill="none" stroke="#0284c7" stroke-width="4" stroke-linecap="round"/>'
         '<circle cx="60" cy="30" r="5" fill="#7dd3fc"/>')

    # 2. words_scroll
    save('words_scroll', 120, 120,
         shadow() + '<rect x="28" y="28" width="64" height="64" rx="8" fill="#fffbeb" stroke="#b45309" stroke-width="2.5"/>'
         '<text x="60" y="54" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">ABC</text>'
         '<line x1="38" y1="68" x2="82" y2="68" stroke="#94a3b8" stroke-width="3"/>'
         '<line x1="38" y1="78" x2="72" y2="78" stroke="#94a3b8" stroke-width="3"/>')

    # 3. word_game
    save('word_game', 120, 120,
         shadow() + '<rect x="24" y="34" width="34" height="34" rx="6" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<rect x="62" y="52" width="34" height="34" rx="6" fill="#facc15" stroke="#a16207" stroke-width="2.5"/>'
         '<text x="41" y="57" font-size="18" font-weight="700" fill="#ffffff" text-anchor="middle">W</text>'
         '<text x="79" y="75" font-size="18" font-weight="700" fill="#78350f" text-anchor="middle">G</text>')

    # 4. voice
    save('voice', 120, 120,
         shadow() + '<path d="M26 52 H44 L70 32 V88 L44 68 H26 Z" fill="#6b3fa0" stroke="#4c1d95" stroke-width="2.5"/>'
         '<path d="M80 46 Q92 60 80 74 M88 38 Q104 60 88 82" fill="none" stroke="#9333ea" stroke-width="3.5" stroke-linecap="round"/>')

    # 5. nourishment
    save('nourishment', 120, 120,
         shadow() + '<path d="M24 58 H96 A36 32 0 0 1 24 58 Z" fill="#16a34a" stroke="#14532d" stroke-width="2.5"/>'
         '<circle cx="48" cy="48" r="10" fill="#f97316"/><circle cx="72" cy="48" r="10" fill="#facc15"/><circle cx="60" cy="40" r="10" fill="#ef4444"/>')

    # 6. attire
    save('attire', 120, 120,
         shadow() + '<path d="M34 34 L48 26 H72 L86 34 L98 52 L82 60 L76 48 V92 H44 V48 L38 60 L22 52 Z" fill="#ec4899" stroke="#9d174d" stroke-width="2.5"/>')

    # 7. captive_cage
    save('captive_cage', 120, 120,
         shadow() + '<path d="M34 88 V48 A26 24 0 0 1 86 48 V88 Z" fill="#fef3c7" stroke="#92400e" stroke-width="3"/>'
         '<line x1="48" y1="28" x2="48" y2="88" stroke="#92400e" stroke-width="2.2"/>'
         '<line x1="60" y1="24" x2="60" y2="88" stroke="#92400e" stroke-width="2.2"/>'
         '<line x1="72" y1="28" x2="72" y2="88" stroke="#92400e" stroke-width="2.2"/>')

    # 8. idea_spark
    save('idea_spark', 120, 120,
         shadow() + '<circle cx="60" cy="48" r="22" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         '<rect x="50" y="70" width="20" height="14" rx="4" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
         '<path d="M54 50 Q60 38 66 50" fill="none" stroke="#ea580c" stroke-width="2.5"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
