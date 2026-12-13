#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG scenes, color charts, and icons for Deepakam VI Ch 8."""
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
        lgrad('deep_ch8_hero_sky', '#e0f2fe', '#fef9c3')
        + lgrad('deep_ch8_hero_lawn', '#86efac', '#16a34a')
        + lgrad('deep_ch8_hero_pond', '#7dd3fc', '#0284c7')
    )
    b = '<rect width="720" height="230" fill="url(#deep_ch8_hero_sky)"/>'
    # 7-color Rainbow arc across sky
    rb_cols = ['#ef4444', '#f97316', '#eab308', '#22c55e', '#3b82f6', '#6366f1', '#9333ea']
    for i, rc in enumerate(rb_cols):
        r = 250 - i * 8
        b += f'<path d="M{360-r} 175 A{r} {r*0.62:.1f} 0 0 1 {360+r} 175" fill="none" stroke="{rc}" stroke-width="7.5" opacity="0.72"/>'
    # Garden hills & lawn
    b += '<path d="M0 156 Q180 128 360 154 T720 144 V230 H0Z" fill="url(#deep_ch8_hero_lawn)"/>'
    # Pond with white swan
    b += '<ellipse cx="485" cy="192" rx="110" ry="26" fill="url(#deep_ch8_hero_pond)" stroke="#0369a1" stroke-width="2"/>'
    b += '<ellipse cx="482" cy="186" rx="22" ry="11" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.5"/>'
    b += '<path d="M498 184 Q510 164 500 158 Q494 160 496 168" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/>'
    b += '<polygon points="502,158 510,160 502,163" fill="#f97316"/>'
    # Left tree with green parrot
    b += '<rect x="74" y="110" width="18" height="72" rx="4" fill="#78350f"/>'
    b += '<circle cx="84" cy="96" r="40" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
    b += '<circle cx="58" cy="108" r="26" fill="#4ade80"/><circle cx="110" cy="108" r="24" fill="#16a34a"/>'
    # Green parrot on branch
    b += '<ellipse cx="122" cy="126" rx="12" ry="18" transform="rotate(-15 122 126)" fill="#16a34a" stroke="#14532d" stroke-width="1.8"/>'
    b += '<circle cx="126" cy="109" r="9" fill="#22c55e" stroke="#14532d" stroke-width="1.5"/>'
    b += '<path d="M134 108 q9 2 4 9 z" fill="#dc2626"/>'
    # Multicolor roses & hibiscus bush foreground
    roses = [(210, 186, '#ef4444'), (242, 194, '#facc15'), (274, 184, '#ffffff'),
             (306, 194, '#9333ea'), (338, 185, '#f97316'), (370, 194, '#ec4899')]
    for rx, ry, col in roses:
        b += f'<line x1="{rx}" y1="{ry+8}" x2="{rx}" y2="220" stroke="#14532d" stroke-width="3"/>'
        b += f'<circle cx="{rx}" cy="{ry}" r="12" fill="{col}" stroke="#475569" stroke-width="1.8"/>'
        b += f'<circle cx="{rx}" cy="{ry}" r="5" fill="#fef08a" opacity="0.6"/>'
    # Artist palette on right symbolizing महान चित्रकारः
    b += '<ellipse cx="645" cy="175" rx="44" ry="28" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>'
    for px, py, pc in [(624, 168, '#ef4444'), (642, 160, '#eab308'), (662, 165, '#22c55e'), (666, 182, '#2563eb'), (646, 188, '#9333ea')]:
        b += f'<circle cx="{px}" cy="{py}" r="6" fill="{pc}"/>'
    b += '<circle cx="624" cy="184" r="5" fill="#fef9c3" stroke="#92400e" stroke-width="1.5"/>'
    # Floating badges
    b += pill(175, 30, 'सः एव महान् चित्रकारः', 180, '#6b3fa0', '#6b3fa0', '#f6f0ff', 13)
    b += pill(375, 30, 'रमणीयः निसर्गः', 150, '#14532d', '#1f7a3a', '#eefaf0', 13)
    b += pill(575, 30, 'इन्द्रधनुषः · सप्तवर्णाः', 175, '#1558b0', '#1558b0', '#eef5ff', 13)
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. 10 Colors Reference Chart (रंगों का परिचय)
    defs1 = lgrad('deep_ch8_col_bg', '#f8fafc', '#f1f5f9')
    b1 = '<rect x="6" y="6" width="668" height="258" rx="16" fill="url(#deep_ch8_col_bg)" stroke="#64748b" stroke-width="2"/>'
    b1 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#1e293b" text-anchor="middle">संस्कृत रंग-परिचय (पाठ के उदाहरण सहित)</text>'
    swatches = [
        ('हरितः', 'हरा (पत्ते, तोता)', '#22c55e', '#14532d'),
        ('कृष्णः', 'काला (कौआ, कोयल)', '#1e293b', '#0f172a'),
        ('रक्तः', 'लाल (गुड़हल, चोंच)', '#ef4444', '#7f1d1d'),
        ('नीलः', 'नीला (तोते के पंख)', '#3b82f6', '#1e3a8a'),
        ('पीतः', 'पीला (पंख, गुलाब)', '#facc15', '#854d0e'),
        ('श्वेतः', 'सफेद (हंस, खरगोश)', '#ffffff', '#475569'),
        ('नीललोहितः', 'जामुनी (गुलाब)', '#9333ea', '#581c87'),
        ('केसरः', 'केसरिया (गुलाब)', '#f97316', '#9a3412'),
        ('पाटलः', 'गुलाबी (रंग)', '#f472b6', '#9d174d'),
        ('चित्रवर्णः', 'बहुरंगी (इन्द्रधनुष)', 'url(#deep_ch8_rb_sw)', '#4c1d95'),
    ]
    defs1 += lgrad('deep_ch8_rb_sw', '#ef4444', '#3b82f6', 1, 1)
    for idx, (skt, hnd, fill, stroke) in enumerate(swatches):
        r = idx // 5
        c = idx % 5
        cx = 74 + c * 133
        cy = 100 + r * 106
        b1 += f'<rect x="{cx-60}" y="{cy-46}" width="120" height="94" rx="12" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>'
        b1 += f'<circle cx="{cx}" cy="{cy-16}" r="19" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
        b1 += f'<text x="{cx}" y="{cy+19}" font-size="12.5" font-weight="700" fill="#1e293b" text-anchor="middle">{skt}</text>'
        b1 += f'<text x="{cx}" y="{cy+37}" font-size="10" font-weight="500" fill="#475569" text-anchor="middle">{hnd}</text>'
    save('color_palette_chart', 680, 270, b1, defs1)

    # 2. Adjective-Noun Agreement (विशेषण और संज्ञा का मेल)
    defs2 = lgrad('deep_ch8_agr_bg', '#eefaf0', '#dcfce7')
    b2 = '<rect x="6" y="6" width="668" height="238" rx="16" fill="url(#deep_ch8_agr_bg)" stroke="#1f7a3a" stroke-width="2.5"/>'
    b2 += '<text x="340" y="34" font-size="17" font-weight="700" fill="#14532d" text-anchor="middle">विशेषण का लिङ्ग और वचन संज्ञा के अनुसार बदलता है</text>'
    rows = [
        (72, 'शुकः हरितः', 'पुंलिङ्ग एकवचन', 'तोता हरा है।', '#15803d'),
        (108, 'चञ्चुः रक्तवर्णा', 'स्त्रीलिङ्ग एकवचन', 'चोंच लाल रंग की है।', '#b4232c'),
        (144, 'जपापुष्पं रक्तम्', 'नपुंसकलिङ्ग एकवचन', 'गुड़हल का फूल लाल है।', '#b85c00'),
        (180, 'पक्षाः नीलाः', 'पुंलिङ्ग बहुवचन', 'पंख नीले हैं।', '#1558b0'),
        (216, 'पर्णानि हरितानि', 'नपुंसकलिङ्ग बहुवचन', 'पत्ते हरे हैं।', '#6b3fa0'),
    ]
    for ry, ex, gram, mean, col in rows:
        b2 += pill(140, ry, ex, 196, col, col, '#ffffff', 12.5)
        b2 += f'<line x1="242" y1="{ry}" x2="274" y2="{ry}" stroke="{col}" stroke-width="2.2"/>'
        b2 += pill(375, ry, gram, 192, '#ffffff', col, col, 11.5)
        b2 += f'<line x1="475" y1="{ry}" x2="504" y2="{ry}" stroke="{col}" stroke-width="2.2"/>'
        b2 += pill(586, ry, mean, 154, '#1e293b', col, '#ffffff', 11.5)
    save('visheshana_visheshya', 680, 250, b2, defs2)

    # 3. Amarakosha Color Synonyms (अमरकोश रंग-पर्याय)
    defs3 = lgrad('deep_ch8_am_bg', '#fff6e8', '#ffedd5')
    b3 = '<rect x="6" y="6" width="628" height="208" rx="16" fill="url(#deep_ch8_am_bg)" stroke="#b85c00" stroke-width="2.5"/>'
    b3 += '<text x="320" y="34" font-size="17" font-weight="700" fill="#7c2d12" text-anchor="middle">अमरकोश में रंगों के प्रमुख पर्यायवाची शब्द</text>'
    groups = [
        (88, 'श्वेतः (सफेद)', 'शुक्ल · शुभ्र', 'धवल · सित', '#475569', '#ffffff'),
        (242, 'कृष्णः (काला)', 'असित · श्याम', 'काल', '#0f172a', '#e2e8f0'),
        (398, 'रक्तः (लाल)', 'लोहित · रक्त', 'शोण', '#b91c1c', '#fee2e2'),
        (552, 'चित्रवर्णः', 'चित्र · शबल', 'कर्बुर', '#6b3fa0', '#f3e8ff'),
    ]
    for cx, title, l1, l2, col, bg in groups:
        b3 += f'<rect x="{cx-70}" y="52" width="140" height="142" rx="14" fill="{bg}" stroke="{col}" stroke-width="2.5"/>'
        b3 += f'<text x="{cx}" y="84" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{title}</text>'
        b3 += f'<line x1="{cx-48}" y1="96" x2="{cx+48}" y2="96" stroke="{col}" stroke-width="1.5" opacity="0.4"/>'
        b3 += f'<text x="{cx}" y="128" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">{l1}</text>'
        b3 += f'<text x="{cx}" y="156" font-size="13" font-weight="700" fill="#1e293b" text-anchor="middle">{l2}</text>'
    save('amarakosha_synonyms', 640, 220, b3, defs3)


def build_icons() -> None:
    # 1. green_leaf
    save('green_leaf', 120, 120,
         shadow()
         + '<path d="M26 84 Q28 28 92 28 Q88 86 26 84 Z" fill="url(#deep_ch8_ic_lf)" stroke="#14532d" stroke-width="3"/>'
         + '<path d="M26 84 Q58 58 84 34" stroke="#dcfce7" stroke-width="2.5" fill="none"/>',
         lgrad('deep_ch8_ic_lf', '#4ade80', '#15803d'))

    # 2. parrot
    save('parrot', 120, 120,
         shadow()
         + '<ellipse cx="58" cy="66" rx="22" ry="26" transform="rotate(-12 58 66)" fill="#22c55e" stroke="#14532d" stroke-width="3"/>'
         + '<circle cx="64" cy="40" r="14" fill="#4ade80" stroke="#14532d" stroke-width="2.5"/>'
         + '<path d="M76 38 q14 2 8 12 z" fill="#ef4444" stroke="#7f1d1d" stroke-width="1.8"/>'
         + '<circle cx="66" cy="38" r="2.8" fill="#0f172a"/>')

    # 3. hibiscus
    save('hibiscus', 120, 120,
         shadow()
         + '<circle cx="60" cy="40" r="18" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
         + '<circle cx="40" cy="56" r="18" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
         + '<circle cx="80" cy="56" r="18" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
         + '<circle cx="48" cy="76" r="18" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
         + '<circle cx="72" cy="76" r="18" fill="#ef4444" stroke="#7f1d1d" stroke-width="2"/>'
         + '<circle cx="60" cy="58" r="8" fill="#fef08a"/>'
         + '<line x1="60" y1="58" x2="72" y2="34" stroke="#fde047" stroke-width="3" stroke-linecap="round"/>')

    # 4. rose_bloom
    save('rose_bloom', 120, 120,
         shadow()
         + '<line x1="60" y1="68" x2="60" y2="96" stroke="#15803d" stroke-width="5" stroke-linecap="round"/>'
         + '<ellipse cx="44" cy="82" rx="12" ry="6" transform="rotate(-25 44 82)" fill="#22c55e" stroke="#14532d" stroke-width="2"/>'
         + '<circle cx="60" cy="50" r="26" fill="#ec4899" stroke="#9d174d" stroke-width="3"/>'
         + '<path d="M46 50 a14 14 0 1 1 28 0 a10 10 0 1 1 -20 0" fill="none" stroke="#fbcfe8" stroke-width="2.5"/>')

    # 5. white_swan
    save('white_swan', 120, 120,
         shadow()
         + '<ellipse cx="52" cy="76" rx="28" ry="15" fill="#ffffff" stroke="#64748b" stroke-width="2.8"/>'
         + '<path d="M72 74 Q86 44 74 34 Q66 34 68 46" fill="none" stroke="#ffffff" stroke-width="9" stroke-linecap="round"/>'
         + '<path d="M72 74 Q86 44 74 34 Q66 34 68 46" fill="none" stroke="#64748b" stroke-width="2.5" stroke-linecap="round"/>'
         + '<polygon points="78,34 90,37 78,41" fill="#f97316"/>')

    # 6. rainbow_arc
    save('rainbow_arc', 120, 120,
         shadow()
         + '<path d="M20 80 A40 40 0 0 1 100 80" fill="none" stroke="#ef4444" stroke-width="6"/>'
         + '<path d="M26 80 A34 34 0 0 1 94 80" fill="none" stroke="#eab308" stroke-width="6"/>'
         + '<path d="M32 80 A28 28 0 0 1 88 80" fill="none" stroke="#22c55e" stroke-width="6"/>'
         + '<path d="M38 80 A22 22 0 0 1 82 80" fill="none" stroke="#3b82f6" stroke-width="6"/>')


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
