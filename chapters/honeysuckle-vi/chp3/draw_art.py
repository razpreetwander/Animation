#!/usr/bin/env python3
"""Generate expressive AceYourExaam-style SVG artwork for Honeysuckle (VI) Poem 3: The Quarrel."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
P = 'hs_chp3_'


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
    pw = w if w > 0 else max(84, len(text) * (size * 0.62) + 26)
    return (
        f'<g><rect x="{x - pw / 2:.1f}" y="{y - 13:.1f}" width="{pw:.1f}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4.2:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def sibling(cx: float, cy: float, shirt: str, facing: int = 1, frown: bool = False, scale: float = 1.0) -> str:
    g = f'<g transform="translate({cx},{cy}) scale({scale})">'
    g += f'<rect x="-13" y="14" width="26" height="34" rx="7" fill="{shirt}" stroke="#1e293b" stroke-width="2"/>'
    g += '<circle cx="0" cy="-2" r="13" fill="#f6c39b" stroke="#1e293b" stroke-width="2"/>'
    g += '<path d="M-13 -4 Q-10 -18 0 -18 Q10 -18 13 -4 Q4 -10 0 -9 Q-5 -10 -13 -4 Z" fill="#27272a"/>'
    ex = 4 * facing
    g += f'<circle cx="{ex-3}" cy="-3" r="1.6" fill="#1e293b"/><circle cx="{ex+3}" cy="-3" r="1.6" fill="#1e293b"/>'
    if frown:
        g += f'<path d="M{ex-4} 5 Q{ex} 1 {ex+4} 5" fill="none" stroke="#991b1b" stroke-width="1.8" stroke-linecap="round"/>'
    else:
        g += f'<path d="M{ex-4} 2 Q{ex} 7 {ex+4} 2" fill="none" stroke="#1e293b" stroke-width="1.8" stroke-linecap="round"/>'
    g += '</g>'
    return g


def build_hero() -> None:
    defs = (
        lgrad('hero_l', '#e2e8f0', '#94a3b8')
        + lgrad('hero_r', '#fef3c7', '#fde68a')
    )
    b = f'<rect x="0" y="0" width="360" height="230" fill="url(#{P}hero_l)"/>'
    b += f'<rect x="360" y="0" width="360" height="230" fill="url(#{P}hero_r)"/>'
    b += '<line x1="360" y1="10" x2="360" y2="220" stroke="#ffffff" stroke-width="3" stroke-dasharray="6 4"/>'
    b += '<rect x="0" y="178" width="360" height="52" fill="#64748b"/>'
    b += '<rect x="360" y="178" width="360" height="52" fill="#86efac"/>'

    # Left: Storm cloud + two brothers facing away
    b += '<path d="M126 54 q16 -22 38 -8 q18 -18 38 -2 q18 -6 22 14 q12 10 -6 22 h-92 q-14 -12 0 -26 Z" fill="#475569"/>'
    b += '<polygon points="178,76 168,94 180,94 170,114 192,90 180,90" fill="#facc15" stroke="#b45309" stroke-width="1.5"/>'
    b += sibling(124, 134, '#ef4444', facing=-1, frown=True, scale=0.95)
    b += sibling(236, 134, '#2563eb', facing=1, frown=True, scale=0.95)
    b += pill(180, 204, 'Tense Afternoon Quarrel', 196, '#b4232c', '#b4232c', '#fff1f1', 12)

    # Right: Warm sun/moon glow + friendly pat on the back
    b += '<circle cx="635" cy="48" r="24" fill="#fbbf24"/>'
    b += sibling(515, 134, '#16a34a', facing=1, frown=False, scale=0.95)
    b += sibling(568, 134, '#2563eb', facing=1, frown=False, scale=0.95)
    # Arm reaching gently to pat shoulder
    b += '<path d="M524 148 Q544 138 556 146" fill="none" stroke="#f6c39b" stroke-width="7" stroke-linecap="round"/>'
    b += '<path d="M542 84 C535 72 520 75 520 87 C520 99 542 110 542 110 C542 110 564 99 564 87 C564 75 549 72 542 84 Z" fill="#f43f5e"/>'
    b += pill(540, 204, 'Friendly Pat & Peace', 186, '#1f7a3a', '#1f7a3a', '#eefaf0', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. 4-step Quarrel Emotional Arc
    b1 = '<rect x="8" y="8" width="624" height="194" rx="14" fill="#faf5ff" stroke="#d8b4fe" stroke-width="2.2"/>'
    steps = [
        (86, '#fff7ed', '#ea580c', '1. Minor Issue'),
        (242, '#fef2f2', '#dc2626', '2. Grew Bigger'),
        (398, '#eff6ff', '#2563eb', '3. Friendly Pat'),
        (554, '#f0fdf4', '#16a34a', '4. Peace & Night'),
    ]
    for sx, bg, col, lbl in steps:
        b1 += f'<rect x="{sx-66}" y="22" width="132" height="164" rx="12" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        b1 += pill(sx, 166, lbl, 118, col, col, '#ffffff', 11)
    for ax in (154, 310, 466):
        b1 += f'<path d="M{ax} 96 h16" stroke="#64748b" stroke-width="2.8"/><polygon points="{ax+20},96 {ax+12},91 {ax+12},101" fill="#64748b"/>'

    # Step 1 art: tiny spark bubble
    b1 += '<circle cx="86" cy="80" r="24" fill="#ffedd5" stroke="#ea580c" stroke-width="2"/>'
    b1 += '<text x="86" y="86" font-size="18" font-weight="700" fill="#ea580c" text-anchor="middle">?!</text>'
    # Step 2 art: storm cloud + resentment
    b1 += '<path d="M214 82 q12 -18 28 -6 q14 -14 26 2 q10 8 -4 18 h-50 q-10 -8 0 -14 Z" fill="#dc2626"/>'
    b1 += '<polygon points="242,96 234,110 244,110 236,124 252,106 242,106" fill="#facc15"/>'
    # Step 3 art: handshake / shoulder pat
    b1 += '<circle cx="398" cy="84" r="26" fill="#dbeafe" stroke="#2563eb" stroke-width="2"/>'
    b1 += '<path d="M380 90 Q398 70 416 90" fill="none" stroke="#1d4ed8" stroke-width="4" stroke-linecap="round"/>'
    b1 += '<circle cx="398" cy="70" r="6" fill="#f59e0b"/>'
    # Step 4 art: crescent moon + stars
    b1 += '<circle cx="554" cy="84" r="26" fill="#1e293b"/>'
    b1 += '<circle cx="550" cy="82" r="14" fill="#fde047"/><circle cx="557" cy="78" r="12" fill="#1e293b"/>'
    b1 += '<circle cx="570" cy="72" r="2.2" fill="#ffffff"/><circle cx="536" cy="96" r="2" fill="#ffffff"/>'
    save('quarrel_arc', 640, 210, b1, '')

    # 2. Afternoon Tension vs Evening Reconciliation
    b2 = '<rect x="8" y="8" width="304" height="184" rx="14" fill="#fef2f2" stroke="#dc2626" stroke-width="2.2"/>'
    b2 += '<rect x="328" y="8" width="304" height="184" rx="14" fill="#f0fdf4" stroke="#16a34a" stroke-width="2.2"/>'
    b2 += pill(160, 32, 'AFTERNOON: Pride & Blame', 208, '#991b1b', '#dc2626', '#ffffff', 12)
    b2 += pill(480, 32, 'EVENING: Humility & Love', 206, '#166534', '#16a34a', '#ffffff', 12)
    b2 += pill(160, 76, '"I am in the right!"', 166, '#b4232c', '#ef4444', '#fff1f1', 12)
    b2 += pill(160, 118, 'Resentment & Tension', 180, '#b4232c', '#ef4444', '#ffffff', 12)
    b2 += pill(160, 160, 'Uncomfortable & Cold', 180, '#7f1d1d', '#dc2626', '#fee2e2', 12)
    b2 += pill(480, 76, '"I made the mistake."', 176, '#15803d', '#22c55e', '#f0fdf4', 12)
    b2 += pill(480, 118, 'Poet Realized Truth', 176, '#15803d', '#22c55e', '#ffffff', 12)
    b2 += pill(480, 160, 'Brother Was Right!', 176, '#166534', '#16a34a', '#dcfce7', 12)
    save('afternoon_vs_evening', 640, 200, b2, '')


def build_icons() -> None:
    # 1. small_spark
    save('small_spark', 120, 120,
         shadow() + '<polygon points="60,22 68,48 94,48 72,64 80,90 60,74 40,90 48,64 26,48 52,48" fill="#fb923c" stroke="#9a3412" stroke-width="2.5"/>')

    # 2. argument
    save('argument', 120, 120,
         shadow() + '<rect x="18" y="28" width="42" height="32" rx="10" fill="#fee2e2" stroke="#dc2626" stroke-width="2.5"/>'
         '<text x="39" y="50" font-size="18" font-weight="700" fill="#dc2626" text-anchor="middle">!</text>'
         '<rect x="60" y="54" width="42" height="32" rx="10" fill="#dbeafe" stroke="#2563eb" stroke-width="2.5"/>'
         '<text x="81" y="76" font-size="18" font-weight="700" fill="#2563eb" text-anchor="middle">?</text>')

    # 3. resentment
    save('resentment', 120, 120,
         shadow() + '<path d="M28 62 q12 -22 30 -8 q18 -16 32 4 q12 10 -6 22 h-54 q-12 -10 -2 -18 Z" fill="#64748b" stroke="#334155" stroke-width="2.5"/>'
         '<polygon points="62,76 52,92 64,92 54,104 74,84 62,84" fill="#facc15" stroke="#b45309" stroke-width="1.5"/>')

    # 4. tense_afternoon
    save('tense_afternoon', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="34" fill="#fef3c7" stroke="#b45309" stroke-width="3"/>'
         '<line x1="60" y1="60" x2="60" y2="38" stroke="#dc2626" stroke-width="3.5" stroke-linecap="round"/>'
         '<line x1="60" y1="60" x2="80" y2="68" stroke="#1e293b" stroke-width="3" stroke-linecap="round"/>'
         '<circle cx="60" cy="60" r="3.5" fill="#1e293b"/>')

    # 5. friendly_pat
    save('friendly_pat', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="32" fill="#dcfce7" stroke="#16a34a" stroke-width="2.5"/>'
         '<path d="M36 66 Q50 48 64 58 Q74 44 86 58" fill="none" stroke="#15803d" stroke-width="5" stroke-linecap="round"/>'
         '<path d="M60 32 C56 26 48 28 48 34 C48 40 60 47 60 47 C60 47 72 40 72 34 C72 28 64 26 60 32 Z" fill="#f43f5e"/>')

    # 6. night_sky
    save('night_sky', 120, 120,
         shadow() + '<circle cx="60" cy="60" r="34" fill="#1e293b" stroke="#0f172a" stroke-width="2.5"/>'
         '<circle cx="56" cy="58" r="18" fill="#fde047"/><circle cx="65" cy="52" r="16" fill="#1e293b"/>'
         '<circle cx="78" cy="42" r="2.8" fill="#ffffff"/><circle cx="42" cy="80" r="2.2" fill="#ffffff"/>')

    # 7. mistake_admit
    save('mistake_admit', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="32" fill="#dcfce7" stroke="#16a34a" stroke-width="3"/>'
         '<polyline points="42,58 55,72 80,44" fill="none" stroke="#15803d" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')

    # 8. brotherhood
    save('brotherhood', 120, 120,
         shadow() + sibling(42, 62, '#16a34a', 1, False, 0.72) + sibling(78, 62, '#2563eb', -1, False, 0.72))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
