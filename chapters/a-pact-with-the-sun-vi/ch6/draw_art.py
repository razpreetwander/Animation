#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG artwork for A Pact With The Sun (VI) Ch 6: The Wonder Called Sleep."""
from pathlib import Path
import html

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PREFIX = 'pact_ch6_'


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
        f'<linearGradient id="{PREFIX}{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def draw_star(cx: float, cy: float, r: float = 5, col: str = '#fde047') -> str:
    return (
        f'<polygon points="{cx},{cy-r} {cx+r*0.35},{cy-r*0.35} {cx+r},{cy} '
        f'{cx+r*0.35},{cy+r*0.35} {cx},{cy+r} {cx-r*0.35},{cy+r*0.35} '
        f'{cx-r},{cy} {cx-r*0.35},{cy-r*0.35}" fill="{col}"/>'
    )


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#1e1b4b', '#4c1d95')
        + lgrad('hero_bed', '#c4b5fd', '#7c3aed')
    )
    b = f'<rect width="720" height="230" fill="url(#{PREFIX}hero_sky)"/>'
    # Crescent moon + stars
    b += '<circle cx="96" cy="64" r="28" fill="#fde047"/><circle cx="108" cy="58" r="24" fill="#2e1065"/>'
    for sx, sy, sr in ((170, 52, 6), (240, 38, 5), (470, 46, 6), (550, 74, 5), (650, 56, 7), (610, 34, 4.5)):
        b += draw_star(sx, sy, sr)
    # Soft night hills
    b += '<path d="M0 176 Q190 144 380 172 T720 156 V230 H0Z" fill="#312e81"/>'
    # Cozy bed with sleeping child in center
    b += '<rect x="218" y="138" width="284" height="58" rx="12" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
    b += '<rect x="230" y="122" width="66" height="28" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
    b += '<circle cx="264" cy="126" r="16" fill="#fed7aa"/><path d="M256 126 q6 5 12 0" stroke="#78350f" stroke-width="2" fill="none"/>'
    b += f'<path d="M294 126 h196 a14 14 0 0 1 14 14 v34 h-210Z" fill="url(#{PREFIX}hero_bed)" stroke="#5b21b6" stroke-width="2"/>'
    b += '<text x="312" y="106" font-size="16" font-weight="700" fill="#fde047">Z z z ...</text>'
    # Floating dream cloud on right
    b += '<path d="M510 116 Q522 86 556 92 Q584 74 612 94 Q640 94 636 118 Q640 138 606 138 H530 Q502 138 510 116Z" fill="#eef5ff" stroke="#93c5fd" stroke-width="2"/>'
    b += '<circle cx="574" cy="112" r="12" fill="#facc15"/><rect x="569" y="124" width="10" height="6" rx="2" fill="#64748b"/>'
    # Pills
    b += pill(175, 28, 'Body & Mind Recover', 164, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b += pill(375, 28, 'Deep Restful Sleep', 164, '#1558b0', '#1558b0', '#eef5ff', 13)
    b += pill(575, 28, 'Healing Dreams', 150, '#1f7a3a', '#1f7a3a', '#ebfbee', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Body recovery (figure 640x190)
    d1 = lgrad('br_bg', '#f6f0ff', '#ede9fe')
    b1 = f'<rect x="6" y="6" width="628" height="178" rx="14" fill="url(#{PREFIX}br_bg)" stroke="#6b3fa0" stroke-width="2"/>'
    # Tired state -> Sleep -> Recharged state
    b1 += '<rect x="28" y="34" width="170" height="122" rx="12" fill="#fff1f1" stroke="#b4232c" stroke-width="2"/>'
    b1 += '<text x="113" y="64" font-size="14" font-weight="700" fill="#b4232c" text-anchor="middle">1. Hard Day Work</text>'
    b1 += '<rect x="78" y="84" width="70" height="28" rx="5" fill="#ffffff" stroke="#b4232c" stroke-width="2"/>'
    b1 += '<rect x="82" y="88" width="16" height="20" rx="3" fill="#ef4444"/>'
    b1 += '<text x="113" y="136" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">Tired &amp; Low Energy</text>'
    b1 += '<path d="M206 95 H238" stroke="#6b3fa0" stroke-width="3.5" stroke-dasharray="4 3"/>'
    b1 += '<rect x="244" y="34" width="152" height="122" rx="12" fill="#eef5ff" stroke="#1558b0" stroke-width="2"/>'
    b1 += '<text x="320" y="64" font-size="14" font-weight="700" fill="#1558b0" text-anchor="middle">2. Sound Sleep</text>'
    b1 += '<circle cx="320" cy="100" r="20" fill="#1e1b4b"/><circle cx="326" cy="96" r="16" fill="#eef5ff"/>'
    b1 += '<text x="320" y="136" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">Unaware &amp; Resting</text>'
    b1 += '<path d="M404 95 H436" stroke="#1f7a3a" stroke-width="3.5" stroke-dasharray="4 3"/>'
    b1 += '<rect x="442" y="34" width="170" height="122" rx="12" fill="#eefaf0" stroke="#1f7a3a" stroke-width="2"/>'
    b1 += '<text x="527" y="64" font-size="14" font-weight="700" fill="#1f7a3a" text-anchor="middle">3. Full Recovery</text>'
    b1 += '<rect x="492" y="84" width="70" height="28" rx="5" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b1 += '<rect x="496" y="88" width="62" height="20" rx="3" fill="#22c55e"/>'
    b1 += '<text x="527" y="136" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">Body &amp; Mind Fresh</text>'
    save('body_recovery', 640, 190, b1, d1)

    # 2. Deep sleep physiological changes (figure 640x230)
    d2 = lgrad('ds_bg', '#eef5ff', '#dbeafe')
    b2 = f'<rect x="6" y="6" width="628" height="218" rx="14" fill="url(#{PREFIX}ds_bg)" stroke="#1558b0" stroke-width="2"/>'
    b2 += pill(320, 30, 'What Happens During Deep Sleep', 274, '#1558b0', '#1558b0', '#ffffff', 13.5)
    nodes = [
        (134, 84, 'Muscles Relax', '#1f7a3a', '#eefaf0'),
        (320, 84, 'Heartbeat Slows Down', '#b4232c', '#fff1f1'),
        (506, 84, 'Blood Pressure Drops', '#b85c00', '#fff6e8'),
        (196, 150, 'Body Temp Lowers', '#6b3fa0', '#f6f0ff'),
        (444, 150, 'Brain Activity Slows', '#1558b0', '#ffffff'),
    ]
    for nx, ny, lbl, col, bg in nodes:
        b2 += pill(nx, ny, lbl, 174, col, col, bg, 12)
    b2 += pill(320, 198, 'On Waking Up: Everything Returns to Normal', 330, '#1f7a3a', '#1f7a3a', '#ebfbee', 12)
    save('deep_sleep_changes', 640, 230, b2, d2)

    # 3. Dreams role (card 280x150)
    d3 = lgrad('dr_bg', '#eefaf0', '#dcfce7')
    b3 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}dr_bg)"/>'
    # Dream cloud + problem-solving bulb
    b3 += '<path d="M48 92 Q58 58 98 66 Q132 44 166 66 Q204 64 198 94 Q204 116 168 116 H72 Q42 116 48 92Z" fill="#ffffff" stroke="#1f7a3a" stroke-width="2"/>'
    b3 += '<circle cx="102" cy="84" r="12" fill="#facc15" stroke="#a16207" stroke-width="1.5"/>'
    b3 += '<text x="154" y="88" font-size="11" font-weight="700" fill="#1558b0" text-anchor="middle">Ideas!</text>'
    b3 += '<text x="140" y="136" font-size="11.5" font-weight="700" fill="#b4232c" text-anchor="middle">Cannot tell the future</text>'
    b3 += pill(140, 22, 'Dreams Block Noise &amp; Aid Ideas', 236, '#1f7a3a', '#1f7a3a', '#ffffff', 11)
    save('dreams_role', 280, 150, b3, d3)

    # 4. Sweet world (card 280x150)
    d4 = lgrad('sw_bg', '#312e81', '#4c1d95')
    b4 = f'<rect width="280" height="150" rx="10" fill="url(#{PREFIX}sw_bg)"/>'
    b4 += draw_star(46, 52, 6) + draw_star(224, 54, 6) + draw_star(190, 96, 5)
    b4 += '<circle cx="78" cy="96" r="16" fill="#fde047"/><circle cx="84" cy="92" r="13" fill="#3b266d"/>'
    b4 += '<path d="M108 118 Q138 90 170 108 Q198 92 224 114 Q236 128 214 134 H122 Q98 134 108 118Z" fill="#c4b5fd"/>'
    b4 += pill(140, 24, 'Sweetest Common Experience', 216, '#6b3fa0', '#6b3fa0', '#ffffff', 11.5)
    save('sweet_world', 280, 150, b4, d4)


def build_icons() -> None:
    # 1. crescent_moon
    save('crescent_moon', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#1e1b4b" stroke="#4c1d95" stroke-width="2.5"/>'
         '<circle cx="56" cy="58" r="22" fill="#fde047"/><circle cx="65" cy="53" r="19" fill="#1e1b4b"/>'
         + draw_star(78, 42, 5))
    # 2. resting_body
    save('resting_body', 120, 120,
         shadow() + '<rect x="18" y="64" width="84" height="28" rx="6" fill="#92400e"/>'
         '<rect x="22" y="52" width="22" height="14" rx="5" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
         '<circle cx="34" cy="48" r="10" fill="#fed7aa"/>'
         '<rect x="44" y="54" width="54" height="20" rx="6" fill="#7c3aed"/>')
    # 3. slow_heart
    save('slow_heart', 120, 120,
         shadow() + '<path d="M60 90 c-28 -20 -34 -46 -14 -46 c9 0 14 9 14 9 c0 0 5 -9 14 -9 c20 0 14 26 -14 46Z" fill="#ef4444" stroke="#7f1d1d" stroke-width="2.5"/>'
         '<polyline points="32,62 46,62 52,48 60,74 68,56 74,62 88,62" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round"/>')
    # 4. thermometer
    save('thermometer', 120, 120,
         shadow() + '<rect x="52" y="22" width="16" height="58" rx="8" fill="#e2e8f0" stroke="#475569" stroke-width="2.5"/>'
         '<circle cx="60" cy="84" r="14" fill="#3b82f6" stroke="#1d4ed8" stroke-width="2.5"/>'
         '<rect x="56" y="46" width="8" height="36" fill="#3b82f6"/>')
    # 5. dream_cloud
    save('dream_cloud', 120, 120,
         shadow() + '<path d="M26 70 Q34 40 60 46 Q84 30 96 54 Q108 66 94 78 H34 Q20 78 26 70Z" fill="#eef5ff" stroke="#2563eb" stroke-width="2.5"/>'
         '<circle cx="42" cy="90" r="5" fill="#bfdbfe" stroke="#2563eb" stroke-width="1.5"/>'
         '<circle cx="32" cy="100" r="3" fill="#bfdbfe" stroke="#2563eb" stroke-width="1.5"/>'
         + draw_star(60, 58, 7, '#f59e0b'))
    # 6. sunrise_wake
    save('sunrise_wake', 120, 120,
         shadow() + '<path d="M20 82 H100" stroke="#16a34a" stroke-width="4" stroke-linecap="round"/>'
         '<path d="M34 82 a26 26 0 0 1 52 0Z" fill="#fbbf24" stroke="#d97706" stroke-width="2.5"/>'
         '<line x1="60" y1="36" x2="60" y2="48" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="36" y1="46" x2="44" y2="54" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>'
         '<line x1="84" y1="46" x2="76" y2="54" stroke="#f59e0b" stroke-width="3" stroke-linecap="round"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
