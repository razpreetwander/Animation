#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG illustrations and icons for Malhar VI Ch 7 (जलाते चलो)."""
from pathlib import Path
import math
import unicodedata

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)
PFX = 'mal_ch7_'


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


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{PFX}{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 160, fg: str = '#1d2330',
         stroke: str = '#b85c00', bg: str = '#ffffff', size: int = 13) -> str:
    w = max(w, text_len(text) * (size * 0.72) + 28)
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w:.1f}" height="28" rx="14" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{esc(text)}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def draw_diya(cx: float, cy: float, scale: float = 1.0, glow_id: str = '') -> str:
    s = scale
    g = f'<circle cx="{cx}" cy="{cy - 22*s:.1f}" r="{34*s:.1f}" fill="url(#{PFX}{glow_id})" opacity="0.55"/>' if glow_id else ''
    bowl = (
        f'<path d="M{cx-32*s:.1f} {cy:.1f} Q{cx} {cy+26*s:.1f} {cx+32*s:.1f} {cy:.1f} '
        f'Q{cx} {cy+8*s:.1f} {cx-32*s:.1f} {cy:.1f}Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
        f'<ellipse cx="{cx}" cy="{cy:.1f}" rx="{31*s:.1f}" ry="{7*s:.1f}" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
        f'<path d="M{cx-4*s:.1f} {cy-2*s:.1f} Q{cx} {cy-14*s:.1f} {cx+4*s:.1f} {cy-2*s:.1f}" stroke="#78350f" stroke-width="2.5" fill="none"/>'
        f'<path d="M{cx} {cy-4*s:.1f} C{cx-12*s:.1f} {cy-18*s:.1f} {cx-6*s:.1f} {cy-38*s:.1f} {cx} {cy-46*s:.1f} '
        f'C{cx+6*s:.1f} {cy-38*s:.1f} {cx+12*s:.1f} {cy-18*s:.1f} {cx} {cy-4*s:.1f}Z" fill="#fb923c" stroke="#ea580c" stroke-width="1.5"/>'
        f'<path d="M{cx} {cy-8*s:.1f} C{cx-6*s:.1f} {cy-18*s:.1f} {cx-3*s:.1f} {cy-30*s:.1f} {cx} {cy-36*s:.1f} '
        f'C{cx+3*s:.1f} {cy-30*s:.1f} {cx+6*s:.1f} {cy-18*s:.1f} {cx} {cy-8*s:.1f}Z" fill="#fef08a"/>'
    )
    return g + bowl


def build_hero() -> None:
    defs = (
        lgrad('hero_sky', '#1e1b4b', '#f59e0b', 1, 0)
        + lgrad('hero_water', '#1e3a8a', '#0f172a')
        + rgrad('hero_glow', '#fef08a', '#f9731600')
        + rgrad('hero_sun', '#fffbeb', '#f59e0b')
    )
    b = f'<rect width="720" height="230" rx="12" fill="url(#{PFX}hero_sky)"/>'
    for sx, sy, sr in ((48, 36, 2), (96, 54, 1.8), (138, 28, 2.2), (186, 46, 1.5), (65, 82, 1.6), (225, 32, 1.8)):
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fef9c3" opacity="0.9"/>'
    b += '<circle cx="82" cy="58" r="18" fill="#fef08a"/><circle cx="89" cy="54" r="15" fill="#2c2463"/>'
    b += f'<circle cx="628" cy="128" r="56" fill="url(#{PFX}hero_sun)" opacity="0.88"/>'
    for k in range(9):
        ang = math.pi + k * math.pi / 8
        b += (f'<line x1="{628+math.cos(ang)*62:.0f}" y1="{128+math.sin(ang)*62:.0f}" '
              f'x2="{628+math.cos(ang)*80:.0f}" y2="{128+math.sin(ang)*80:.0f}" '
              f'stroke="#fde047" stroke-width="3" stroke-linecap="round" opacity="0.85"/>')
    b += '<path d="M470 156 Q560 112 720 138 V170 H470Z" fill="#7c2d12" opacity="0.75"/>'
    b += f'<path d="M0 154 Q180 138 360 156 T720 148 V230 H0Z" fill="url(#{PFX}hero_water)"/>'
    for wx in range(24, 700, 72):
        b += f'<path d="M{wx} 184 q18 -7 36 0 t36 0" stroke="#93c5fd" stroke-width="2" fill="none" opacity="0.5"/>'
    for wx in range(56, 680, 90):
        b += f'<path d="M{wx} 206 q20 -6 40 0" stroke="#fde68a" stroke-width="2" fill="none" opacity="0.45"/>'
    b += '<path d="M235 164 L270 190 H375 L415 164 Q325 174 235 164Z" fill="#78350f" stroke="#451a03" stroke-width="2.5"/>'
    b += '<path d="M250 165 H400" stroke="#d97706" stroke-width="3"/>'
    b += draw_diya(325, 152, 0.92, 'hero_glow')
    b += draw_diya(152, 166, 0.52, 'hero_glow')
    b += draw_diya(475, 162, 0.56, 'hero_glow')
    b += pill(155, 44, 'स्नेह (प्रेम + तेल)', 170, '#7c2d12', '#f59e0b', '#fffbeb', 13)
    b += pill(365, 36, 'जलाते चलो · आशा का दीप', 205, '#1e3a8a', '#3b82f6', '#eff6ff', 13)
    b += pill(580, 46, 'निरंतर प्रयास → सवेरा', 195, '#14532d', '#16a34a', '#f0fdf4', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    d1 = rgrad('ds_glow', '#fef08a', '#fb923c00') + lgrad('ds_bg', '#fffbeb', '#fff7ed')
    b1 = f'<rect x="8" y="8" width="624" height="194" rx="14" fill="url(#{PFX}ds_bg)" stroke="#fdba74" stroke-width="2"/>'
    b1 += '<rect x="24" y="24" width="276" height="162" rx="12" fill="#ffffff" stroke="#b85c00" stroke-width="2.2"/>'
    b1 += draw_diya(162, 118, 1.05, 'ds_glow')
    b1 += '<path d="M92 66 Q84 80 92 88 Q100 80 92 66Z" fill="#f59e0b" stroke="#b45309" stroke-width="1.5"/>'
    b1 += leader(92, 88, 134, 114, '#b85c00')
    b1 += pill(162, 46, 'स्नेहयुक्त दीप (तेल + प्रेम)', 218, '#b85c00', '#b85c00', '#fff7ed', 13)
    b1 += pill(162, 165, 'दूसरों तक आशा और अपनापन', 230, '#1f7a3a', '#1f7a3a', '#eefaf0', 12)
    b1 += '<rect x="336" y="24" width="280" height="162" rx="12" fill="#ffffff" stroke="#1558b0" stroke-width="2.2"/>'
    b1 += '<circle cx="476" cy="84" r="22" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
    b1 += '<path d="M466 104 h20 v12 h-20 z" fill="#94a3b8" stroke="#475569" stroke-width="2"/>'
    b1 += '<path d="M469 84 q7 -10 14 0" stroke="#0369a1" stroke-width="2" fill="none"/>'
    b1 += pill(476, 46, 'केवल बाहरी रोशनी (बिना स्नेह)', 240, '#b4232c', '#b4232c', '#fff1f1', 12.5)
    b1 += pill(476, 136, 'विज्ञान की शक्ति + मानवीय संवेदना', 252, '#1558b0', '#1558b0', '#eef5ff', 12)
    b1 += pill(476, 168, 'तभी जीवन का अँधेरा मिटेगा', 226, '#6b3fa0', '#6b3fa0', '#f6f0ff', 12)
    save('deep_and_sneh', 640, 210, b1, d1)

    d2 = lgrad('rb_sky', '#1e293b', '#334155') + lgrad('rb_dawn', '#fde68a', '#f97316') + rgrad('rb_glow', '#fef08a', '#f59e0b00')
    b2 = f'<rect x="8" y="8" width="624" height="204" rx="14" fill="url(#{PFX}rb_sky)" stroke="#475569" stroke-width="2"/>'
    b2 += f'<path d="M450 8 H618 A14 14 0 0 1 632 22 V155 H450 Z" fill="url(#{PFX}rb_dawn)" opacity="0.35"/>'
    b2 += '<circle cx="572" cy="96" r="34" fill="#fde047" opacity="0.88"/>'
    b2 += '<path d="M44 64 Q90 48 122 64 T168 60" stroke="#cbd5e1" stroke-width="3" fill="none" stroke-linecap="round"/>'
    b2 += '<path d="M36 88 Q82 74 114 88 T152 84" stroke="#94a3b8" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    b2 += '<path d="M8 148 Q160 132 320 150 T632 142 V198 A14 14 0 0 1 618 212 H22 A14 14 0 0 1 8 198 Z" fill="#1e3a8a"/>'
    b2 += '<path d="M242 152 L272 178 H366 L396 152 Q320 162 242 152Z" fill="#92400e" stroke="#451a03" stroke-width="2.5"/>'
    b2 += draw_diya(319, 142, 0.85, 'rb_glow')
    b2 += pill(116, 40, 'तूफान = बाधाएँ व संकट', 184, '#b4232c', '#ef4444', '#fff1f1', 12)
    b2 += pill(325, 40, 'दीप की नाव = ज्ञान, प्रेम, साहस', 228, '#b85c00', '#f59e0b', '#fffbeb', 12)
    b2 += leader(319, 98, 325, 54, '#fde047')
    b2 += pill(532, 40, 'सवेरा / किनारा = लक्ष्य', 178, '#1f7a3a', '#22c55e', '#f0fdf4', 12)
    b2 += pill(146, 186, 'अँधेरी सरित (कठिनाइयों की नदी)', 242, '#1e3a8a', '#60a5fa', '#eff6ff', 12)
    b2 += pill(498, 186, 'एक दीप भी आशा बचाता है', 216, '#7c2d12', '#f97316', '#fff7ed', 12)
    save('river_boat_storm', 640, 220, b2, d2)

    b3 = '<rect x="8" y="8" width="644" height="190" rx="14" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    pairs = [
        (30, 24, 'अमावस / तिमिर', 'भय, निराशा, संकट', '#b4232c', '#fff1f1',
         'पूर्णिमा / सवेरा', 'परिवर्तन व बेहतर भविष्य', '#1f7a3a', '#eefaf0'),
        (30, 112, 'बुझी हुई ज्योतियाँ', 'पहले दिया प्रकाश व्यर्थ नहीं', '#6b3fa0', '#f6f0ff',
         'आगे की राह का आधार', 'युगों की परंपरा व प्रेरणा', '#1558b0', '#eef5ff'),
    ]
    for x, y, l1, d1t, c1, bg1, l2, d2t, c2, bg2 in pairs:
        b3 += f'<rect x="{x}" y="{y}" width="256" height="66" rx="12" fill="{bg1}" stroke="{c1}" stroke-width="2.2"/>'
        b3 += f'<text x="{x+128}" y="{y+26}" font-size="14" font-weight="700" fill="{c1}" text-anchor="middle">{esc(l1)}</text>'
        b3 += f'<text x="{x+128}" y="{y+49}" font-size="12.5" fill="#1e293b" text-anchor="middle">{esc(d1t)}</text>'
        b3 += f'<path d="M{x+266} {y+33} h64" stroke="#475569" stroke-width="2.5" stroke-dasharray="5 3"/>'
        b3 += f'<polygon points="{x+336},{y+33} {x+326},{y+27} {x+326},{y+39}" fill="#475569"/>'
        b3 += f'<rect x="{x+346}" y="{y}" width="256" height="66" rx="12" fill="{bg2}" stroke="{c2}" stroke-width="2.2"/>'
        b3 += f'<text x="{x+474}" y="{y+26}" font-size="14" font-weight="700" fill="{c2}" text-anchor="middle">{esc(l2)}</text>'
        b3 += f'<text x="{x+474}" y="{y+49}" font-size="12.5" fill="#1e293b" text-anchor="middle">{esc(d2t)}</text>'
    save('symbols_pairs', 660, 206, b3, '')


def build_cards() -> None:
    dg = rgrad('c_glow', '#fef08a', '#fb923c00')
    save('card_deep', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#fffbeb" stroke="#fcd34d" stroke-width="2"/>'
         + draw_diya(110, 76, 0.95, 'c_glow'), dg)

    save('card_dark', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#1e1b4b" stroke="#4338ca" stroke-width="2"/>'
         '<path d="M26 52 Q65 34 106 50 T194 46" stroke="#94a3b8" stroke-width="3" fill="none"/>'
         '<path d="M36 74 Q75 56 116 72 T184 68" stroke="#64748b" stroke-width="3" fill="none"/>'
         '<circle cx="170" cy="30" r="10" fill="#fef08a"/><circle cx="175" cy="27" r="9" fill="#1e1b4b"/>')

    dg2 = rgrad('c_glow_boat', '#fef08a', '#fb923c00')
    save('card_boat', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#eff6ff" stroke="#93c5fd" stroke-width="2"/>'
         '<path d="M6 76 Q60 66 110 78 T214 74 V102 A12 12 0 0 1 202 114 H18 A12 12 0 0 1 6 102 Z" fill="#2563eb"/>'
         '<path d="M58 78 L76 96 H144 L162 78 Q110 86 58 78Z" fill="#92400e" stroke="#451a03" stroke-width="2"/>'
         + draw_diya(110, 72, 0.65, 'c_glow_boat'), dg2)

    save('card_dawn', 220, 120,
         '<rect x="6" y="6" width="208" height="108" rx="12" fill="#fef3c7" stroke="#f59e0b" stroke-width="2"/>'
         '<circle cx="110" cy="76" r="28" fill="#f59e0b"/>'
         '<path d="M6 82 Q60 60 110 78 T214 74 V102 A12 12 0 0 1 202 114 H18 A12 12 0 0 1 6 102 Z" fill="#15803d"/>'
         '<path d="M110 38 V22 M76 52 L64 40 M144 52 L156 40" stroke="#d97706" stroke-width="3" stroke-linecap="round"/>')


def build_icons() -> None:
    save('ic_sneh', 120, 120,
         shadow() + '<path d="M40 76 C22 54 30 32 48 36 C56 38 60 46 60 46 C60 46 64 38 72 36 C90 32 98 54 80 76 L60 94Z" fill="#ef4444" stroke="#991b1b" stroke-width="2.5"/>'
         '<path d="M60 22 Q70 36 60 44 Q50 36 60 22Z" fill="#f59e0b" stroke="#b45309" stroke-width="2"/>')

    save('ic_amavas', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#1e1b4b" stroke="#312e81" stroke-width="3"/>'
         '<circle cx="38" cy="44" r="2.5" fill="#fef08a"/><circle cx="74" cy="40" r="2.2" fill="#fef08a"/><circle cx="66" cy="74" r="2.5" fill="#fef08a"/>')

    save('ic_purnima', 120, 120,
         shadow() + '<circle cx="60" cy="58" r="34" fill="#fef9c3" stroke="#eab308" stroke-width="3"/>'
         '<circle cx="48" cy="48" r="5" fill="#fde047"/><circle cx="72" cy="64" r="7" fill="#fde047"/>')

    save('ic_sarit', 120, 120,
         shadow() + '<path d="M18 48 Q40 34 60 48 T102 48" stroke="#2563eb" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M18 66 Q40 52 60 66 T102 66" stroke="#3b82f6" stroke-width="6" fill="none" stroke-linecap="round"/>'
         '<path d="M18 84 Q40 70 60 84 T102 84" stroke="#60a5fa" stroke-width="6" fill="none" stroke-linecap="round"/>')

    save('ic_jyoti', 120, 120,
         shadow() + '<path d="M26 76 Q60 100 94 76 Q60 84 26 76Z" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<path d="M60 72 C44 54 52 30 60 20 C68 30 76 54 60 72Z" fill="#f97316" stroke="#c2410c" stroke-width="2"/>'
         '<path d="M60 68 C52 56 56 40 60 32 C64 40 68 56 60 68Z" fill="#fef08a"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_cards()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
