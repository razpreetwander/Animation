#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG scenes, story sequence, and Lat-lakara charts for Deepakam VI Ch 10."""
from pathlib import Path
import math

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P">'
        f'<defs>{defs}</defs>{body}</svg>'
    )
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lgrad(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return (
        f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'
    )


def rgrad(gid: str, c1: str, c2: str) -> str:
    return (
        f'<radialGradient id="{gid}" cx="50%" cy="50%" r="50%">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def shadow(cx: float = 60, cy: float = 104, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="6" fill="#00000018"/>'


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330',
         stroke: str = '#1f7a3a', bg: str = '#ffffff', size: int = 12) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 13:.1f}" width="{w}" height="26" rx="13" '
        f'fill="{bg}" stroke="{stroke}" stroke-width="2"/>'
        f'<text x="{x:.1f}" y="{y + 4:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def build_hero() -> None:
    defs = (
        lgrad('deep_ch10_hero_sky', '#0f172a', '#1e3a8a')
        + lgrad('deep_ch10_hero_lake', '#1d4ed8', '#0284c7')
        + lgrad('deep_ch10_hero_bank', '#15803d', '#14532d')
        + rgrad('deep_ch10_hero_moon', '#fef9c3', '#fde047')
    )
    b = '<rect width="720" height="230" fill="url(#deep_ch10_hero_sky)"/>'
    # Stars
    for sx, sy, sr in [(65, 36, 2), (140, 24, 1.5), (240, 48, 2.2), (480, 42, 1.8), (585, 28, 2), (665, 52, 1.6)]:
        b += f'<circle cx="{sx}" cy="{sy}" r="{sr}" fill="#fef08a"/>'
    # Moon in night sky
    b += '<circle cx="360" cy="64" r="34" fill="#fef08a" opacity="0.24"/>'
    b += '<circle cx="360" cy="64" r="24" fill="url(#deep_ch10_hero_moon)"/>'
    b += '<circle cx="354" cy="60" r="4" fill="#eab308" opacity="0.35"/><circle cx="366" cy="68" r="3" fill="#eab308" opacity="0.35"/>'
    # Forest shoreline & shimmering lake
    b += '<path d="M0 130 Q180 112 360 128 T720 122 V230 H0Z" fill="url(#deep_ch10_hero_bank)"/>'
    b += '<ellipse cx="360" cy="186" rx="220" ry="42" fill="url(#deep_ch10_hero_lake)" stroke="#7dd3fc" stroke-width="2"/>'
    # Moon reflection (प्रतिबिम्ब) in lake water
    b += '<ellipse cx="360" cy="184" rx="22" ry="15" fill="#fef08a" opacity="0.88"/>'
    b += '<line x1="334" y1="184" x2="386" y2="184" stroke="#0284c7" stroke-width="2"/>'
    b += '<line x1="340" y1="191" x2="380" y2="191" stroke="#0284c7" stroke-width="2"/>'
    # Dashed line connecting Moon to its reflection
    b += '<line x1="360" y1="90" x2="360" y2="168" stroke="#fef08a" stroke-width="1.8" stroke-dasharray="4 4" opacity="0.65"/>'
    # Rabbit King (शशकराज) on left shore pointing to water
    b += '<ellipse cx="105" cy="166" rx="16" ry="20" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
    b += '<circle cx="110" cy="140" r="12" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
    b += '<ellipse cx="104" cy="122" rx="4" ry="13" transform="rotate(-12 104 122)" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>'
    b += '<ellipse cx="114" cy="122" rx="4" ry="13" transform="rotate(10 114 122)" fill="#f8fafc" stroke="#475569" stroke-width="1.8"/>'
    b += '<polygon points="103,130 110,124 117,130" fill="#facc15" stroke="#ca8a04" stroke-width="1.5"/>'
    b += '<circle cx="114" cy="138" r="2" fill="#0f172a"/>'
    b += '<line x1="122" y1="160" x2="146" y2="168" stroke="#f8fafc" stroke-width="4" stroke-linecap="round"/>'
    # Burrows near bank
    b += '<ellipse cx="52" cy="196" rx="14" ry="8" fill="#451a03"/><ellipse cx="164" cy="204" rx="12" ry="7" fill="#451a03"/>'
    # Elephant King (गजराज) on right shore bowing in respect
    b += '<ellipse cx="606" cy="154" rx="42" ry="30" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>'
    b += '<circle cx="566" cy="144" r="22" fill="#94a3b8" stroke="#334155" stroke-width="2.5"/>'
    b += '<ellipse cx="580" cy="142" rx="13" ry="18" fill="#cbd5e1" stroke="#475569" stroke-width="1.8"/>'
    b += '<path d="M546 150 Q528 168 538 184" fill="none" stroke="#94a3b8" stroke-width="11" stroke-linecap="round"/>'
    b += '<path d="M552 156 l-10 10" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
    b += '<rect x="576" y="176" width="12" height="22" rx="4" fill="#64748b"/>'
    b += '<rect x="618" y="176" width="12" height="22" rx="4" fill="#64748b"/>'
    b += '<circle cx="558" cy="138" r="2.8" fill="#0f172a"/>'
    # Floating badges
    b += pill(145, 32, 'बुद्धिः सर्वार्थसाधिका', 176, '#b85c00', '#f59e0b', '#fffbeb', 13)
    b += pill(572, 32, 'चन्द्र-प्रतिबिम्बम् · गजराजः', 194, '#1e3a8a', '#60a5fa', '#eff6ff', 12.5)
    b += pill(360, 212, 'जल में चन्द्रमा का प्रतिबिम्ब', 190, '#1e3a8a', '#1d4ed8', '#ffffff', 12)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. Story Cause-Effect Flow (घटना का कारण-क्रम)
    defs1 = lgrad('deep_ch10_seq_bg', '#fffbeb', '#fef3c7')
    b1 = '<rect x="6" y="6" width="668" height="218" rx="16" fill="url(#deep_ch10_seq_bg)" stroke="#b85c00" stroke-width="2.5"/>'
    b1 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#78350f" text-anchor="middle">घटना का कारण-क्रम (समस्या से बुद्धिबल द्वारा समाधान)</text>'
    stages = [
        (92, '१. संकट', 'हाथियों का आगमन', 'खरगोशों के बिल नष्ट', '#b4232c', '#fff1f2'),
        (257, '२. सभा', 'खरगोशों की चिन्ता', 'शशकराज द्वारा उपाय', '#b85c00', '#fff6e8'),
        (422, '३. युक्ति', 'जल में चन्द्र-प्रतिबिम्ब', 'शशाङ्क देव का भय', '#1558b0', '#eef5ff'),
        (587, '४. रक्षा', 'हाथियों का प्रस्थान', 'खरगोश सुख से रहे', '#1f7a3a', '#eefaf0'),
    ]
    for i, (cx, t0, t1, t2, col, bg) in enumerate(stages):
        b1 += f'<rect x="{cx-72}" y="54" width="144" height="150" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b1 += f'<rect x="{cx-44}" y="42" width="88" height="24" rx="12" fill="{col}"/>'
        b1 += f'<text x="{cx}" y="59" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t0}</text>'
        b1 += f'<text x="{cx}" y="114" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{t1}</text>'
        b1 += f'<text x="{cx}" y="144" font-size="12" font-weight="500" fill="#1e293b" text-anchor="middle">{t2}</text>'
        if i < 3:
            b1 += f'<line x1="{cx+74}" y1="128" x2="{cx+91}" y2="128" stroke="#ea580c" stroke-width="3"/>'
            b1 += f'<polygon points="{cx+87},122 {cx+96},128 {cx+87},134" fill="#ea580c"/>'
    save('story_sequence', 680, 230, b1, defs1)

    # 2. Dhatu vs Pratipadika & Prefix Structure
    defs2 = lgrad('deep_ch10_dh_bg', '#eef5ff', '#dbeafe')
    b2 = '<rect x="6" y="6" width="628" height="218" rx="16" fill="url(#deep_ch10_dh_bg)" stroke="#1558b0" stroke-width="2.5"/>'
    b2 += '<text x="320" y="34" font-size="17" font-weight="700" fill="#1e3a8a" text-anchor="middle">क्रियापद का मूल धातु और उपसर्ग की पहचान</text>'
    rows = [
        (70, 'रामः (नामपद)', 'राम', 'प्रातिपदिक (पिछला पाठ)', '#6b3fa0'),
        (110, 'पठति (क्रियापद)', 'पठ्', 'मूल धातु', '#1558b0'),
        (150, 'गच्छति · तिष्ठन्ति', 'गम् (गच्छ्) · स्था (तिष्ठ्)', 'बदला हुआ वर्तमान आधार', '#1f7a3a'),
        (190, 'निवसन्ति · प्रकाशयन्ति', 'नि + वस् · प्र + काश्', 'उपसर्ग + धातु', '#b85c00'),
    ]
    for ry, left, mid, right, col in rows:
        b2 += pill(120, ry, left, 188, col, col, '#ffffff', 11.5)
        b2 += f'<line x1="218" y1="{ry}" x2="250" y2="{ry}" stroke="{col}" stroke-width="2.2"/>'
        b2 += pill(346, ry, mid, 184, '#1e293b', col, '#ffffff', 11.5)
        b2 += f'<line x1="442" y1="{ry}" x2="466" y2="{ry}" stroke="{col}" stroke-width="2.2"/>'
        b2 += pill(546, ry, right, 152, '#ffffff', col, col, 10.5)
    save('dhatu_vs_pratipadika', 640, 230, b2, defs2)

    # 3. Lat Lakara 3x3 Endings Grid
    defs3 = lgrad('deep_ch10_lat_bg', '#f6f0ff', '#ede9fe')
    b3 = '<rect x="6" y="6" width="668" height="228" rx="16" fill="url(#deep_ch10_lat_bg)" stroke="#6b3fa0" stroke-width="2.5"/>'
    b3 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#4c1d95" text-anchor="middle">लट्लकार (वर्तमानकाल) — तीन पुरुष और तीन वचन</text>'
    headers = [(240, 'एकवचनम्'), (410, 'द्विवचनम्'), (580, 'बहुवचनम्')]
    for hx, ht in headers:
        b3 += pill(hx, 62, ht, 140, '#ffffff', '#6b3fa0', '#6b3fa0', 12)
    grid = [
        (104, 'प्रथमपुरुष (वह / वे)', ['पठति (-अति)', 'पठतः (-अतः)', 'पठन्ति (-अन्ति)'], '#1558b0', '#eff6ff'),
        (148, 'मध्यमपुरुष (तुम)', ['पठसि (-असि)', 'पठथः (-अथः)', 'पठथ (-अथ)'], '#1f7a3a', '#f0fdf4'),
        (192, 'उत्तमपुरुष (मैं / हम)', ['पठामि (-आमि)', 'पठावः (-आवः)', 'पठामः (-आमः)'], '#b85c00', '#fff7ed'),
    ]
    for gy, plbl, cells, col, bg in grid:
        b3 += pill(92, gy, plbl, 154, '#ffffff', col, col, 10.5)
        for j, ctxt in enumerate(cells):
            cx = 240 + j * 170
            b3 += pill(cx, gy, ctxt, 148, col, col, bg, 11.5)
    save('lat_lakara_grid', 680, 240, b3, defs3)


def build_icons() -> None:
    # 1. elephant_king
    save('elephant_king', 120, 120,
         shadow()
         + '<ellipse cx="64" cy="64" rx="28" ry="22" fill="#94a3b8" stroke="#334155" stroke-width="2.8"/>'
         + '<circle cx="40" cy="54" r="16" fill="#94a3b8" stroke="#334155" stroke-width="2.8"/>'
         + '<ellipse cx="50" cy="54" rx="10" ry="14" fill="#cbd5e1" stroke="#475569" stroke-width="2"/>'
         + '<path d="M26 60 Q18 76 28 84" fill="none" stroke="#94a3b8" stroke-width="8" stroke-linecap="round"/>'
         + '<rect x="44" y="80" width="10" height="16" rx="3" fill="#64748b"/><rect x="72" y="80" width="10" height="16" rx="3" fill="#64748b"/>'
         + '<circle cx="35" cy="50" r="2.5" fill="#0f172a"/>')

    # 2. rabbit_king
    save('rabbit_king', 120, 120,
         shadow()
         + '<ellipse cx="60" cy="72" rx="20" ry="18" fill="#f8fafc" stroke="#475569" stroke-width="2.8"/>'
         + '<circle cx="60" cy="48" r="14" fill="#f8fafc" stroke="#475569" stroke-width="2.8"/>'
         + '<ellipse cx="52" cy="28" rx="4.5" ry="13" transform="rotate(-10 52 28)" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
         + '<ellipse cx="68" cy="28" rx="4.5" ry="13" transform="rotate(10 68 28)" fill="#f8fafc" stroke="#475569" stroke-width="2"/>'
         + '<polygon points="52,36 60,28 68,36" fill="#facc15" stroke="#ca8a04" stroke-width="1.8"/>'
         + '<circle cx="55" cy="46" r="2.2" fill="#0f172a"/><circle cx="65" cy="46" r="2.2" fill="#0f172a"/>')

    # 3. moon_lake
    save('moon_lake', 120, 120,
         shadow()
         + '<rect x="20" y="22" width="80" height="72" rx="14" fill="#1e3a8a" stroke="#0f172a" stroke-width="2.5"/>'
         + '<circle cx="60" cy="44" r="14" fill="#fef08a"/>'
         + '<ellipse cx="60" cy="78" rx="32" ry="10" fill="#38bdf8"/>'
         + '<ellipse cx="60" cy="78" rx="12" ry="5" fill="#fef08a" opacity="0.8"/>')

    # 4. reflection_wave
    save('reflection_wave', 120, 120,
         shadow()
         + '<circle cx="60" cy="42" r="18" fill="#fde047" stroke="#ca8a04" stroke-width="2.5"/>'
         + '<path d="M24 66 Q42 58 60 66 T96 66" fill="none" stroke="#0284c7" stroke-width="4" stroke-linecap="round"/>'
         + '<ellipse cx="60" cy="82" rx="18" ry="10" fill="#fef08a" stroke="#0284c7" stroke-width="2" stroke-dasharray="4 3"/>')

    # 5. wisdom_bulb
    save('wisdom_bulb', 120, 120,
         shadow()
         + '<path d="M44 68 C32 54 36 30 60 28 C84 30 88 54 76 68 L72 80 H48 Z" fill="url(#deep_ch10_ic_wb)" stroke="#b45309" stroke-width="3"/>'
         + '<rect x="50" y="80" width="20" height="12" rx="4" fill="#64748b"/>'
         + '<path d="M52 54 l6 6 l12 -14" fill="none" stroke="#b45309" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>',
         lgrad('deep_ch10_ic_wb', '#fef9c3', '#facc15'))

    # 6. dhatu_root
    save('dhatu_root', 120, 120,
         shadow()
         + '<rect x="24" y="28" width="72" height="64" rx="12" fill="#eff6ff" stroke="#1558b0" stroke-width="3"/>'
         + '<text x="60" y="56" font-size="16" font-weight="700" fill="#1558b0" text-anchor="middle">पठ्</text>'
         + '<text x="60" y="78" font-size="12" font-weight="700" fill="#1e293b" text-anchor="middle">लट्लकारः</text>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
