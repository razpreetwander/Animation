#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 7 (Ek Anokha Samrat Jisne Yuddh Ka Tyag Kiya)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = (
        lg('ih_ch7_bg', '#fff7ed', '#eff6ff', 1, 1)
        + lg('ih_ch7_c1', '#ffffff', '#ffedd5', 0, 1)
        + lg('ih_ch7_c2', '#ffffff', '#fee2e2', 0, 1)
        + lg('ih_ch7_c3', '#ffffff', '#dcfce7', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch7_bg)"/>'
    b += '<rect x="128" y="16" width="464" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">मौर्य साम्राज्य (2,300 साल पहले): चन्द्रगुप्त, चाणक्य और सम्राट अशोक</text>'
    cards = [
        (36, 'स्थापना व राजधानियाँ', 'चन्द्रगुप्त मौर्य · कौटिल्य · मैगास्थनीज\nपाटलिपुत्र · उज्जैन · तक्षिला', 'ih_ch7_c1', '#ea580c'),
        (256, 'कलिंग युद्ध से परिवर्तन', 'तटवर्ती उड़ीसा (कलिंग) विजय\nहिंसा देख भविष्य में युद्ध त्याग', 'ih_ch7_c2', '#dc2626'),
        (476, 'अशोक का धम्म व दूत', 'प्राकृत भाषा व ब्राह्मी अभिलेख\nसीरिया, मिस्र, ग्रीस, श्रीलंका दूत', 'ih_ch7_c3', '#15803d'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    boxes = [
        (114, 'पाटलिपुत्र क्षेत्र', 'सम्राट का सीधा नियंत्रण\nअधिकारी कर वसूलते थे', '#ea580c', '#fff7ed'),
        (330, 'तक्षशिला व उज्जैन', 'प्रांतों पर नियंत्रण केंद्र\nराजकुमार राज्यपाल भेजे जाते', '#2563eb', '#eff6ff'),
        (546, 'नदियाँ व मार्ग (भेंट)', 'उत्तर-पश्चिम: कंबल\nदक्षिण भारत: सोना, कीमती पत्थर', '#15803d', '#ecfdf5'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(boxes):
        b2 += f'<rect x="{cx-92}" y="28" width="184" height="130" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b2 += f'<text x="{cx}" y="60" font-size="13.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b2 += f'<text x="{cx}" y="96" font-size="11" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b2 += f'<text x="{cx}" y="122" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('maurya_admin', 660, 186, b2, '')

    b3 = '<rect width="660" height="168" rx="12" fill="#fefce8" stroke="#fde047" stroke-width="2"/>'
    flow = [
        (114, 'कलिंग युद्ध (उड़ीसा)', 'भयंकर खून-खराबा व हिंसा', '#dc2626', '#fee2e2'),
        (330, 'युद्ध से वितृष्णा', 'भविष्य में कभी युद्ध नहीं', '#d97706', '#ffffff'),
        (546, 'अशोक का धम्म संदेश', 'बिना कर्मकांड · 4 देशों में दूत', '#15803d', '#dcfce7'),
    ]
    for i, (cx, t, sub, col, bg) in enumerate(flow):
        b3 += f'<rect x="{cx-92}" y="28" width="184" height="112" rx="12" fill="{bg}" stroke="{col}" stroke-width="2.2"/>'
        b3 += f'<text x="{cx}" y="66" font-size="13" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b3 += f'<text x="{cx}" y="102" font-size="11" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 2:
            b3 += f'<line x1="{cx+94}" y1="84" x2="{cx+122}" y2="84" stroke="#64748b" stroke-width="3"/>'
    save('kalinga_dhamma', 660, 168, b3, '')

    save('ashoka_pillar', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="46" y="46" width="28" height="54" rx="4" fill="#d97706" stroke="#78350f" stroke-width="2.5"/>'
         '<rect x="38" y="34" width="44" height="14" rx="4" fill="#f59e0b" stroke="#78350f" stroke-width="2"/>'
         '<circle cx="60" cy="24" r="10" fill="#fbbf24" stroke="#78350f" stroke-width="2"/>', '')
    save('arthashastra_book', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="26" y="26" width="68" height="72" rx="6" fill="#fef3c7" stroke="#b45309" stroke-width="2.5"/>'
         '<line x1="40" y1="48" x2="80" y2="48" stroke="#92400e" stroke-width="3"/><line x1="40" y1="64" x2="80" y2="64" stroke="#92400e" stroke-width="3"/>', '')
    save('dharma_wheel', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="58" r="34" fill="none" stroke="#1d4ed8" stroke-width="5"/>'
         '<circle cx="60" cy="58" r="7" fill="#1d4ed8"/>'
         '<line x1="60" y1="24" x2="60" y2="92" stroke="#1d4ed8" stroke-width="3"/><line x1="26" y1="58" x2="94" y2="58" stroke="#1d4ed8" stroke-width="3"/>'
         '<line x1="36" y1="34" x2="84" y2="82" stroke="#1d4ed8" stroke-width="2.5"/><line x1="84" y1="34" x2="36" y2="82" stroke="#1d4ed8" stroke-width="2.5"/>', '')


if __name__ == '__main__':
    build()
