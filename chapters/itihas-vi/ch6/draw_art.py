#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 6 (Naye Prashna Naye Vichar)."""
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
        lg('ih_ch6_bg', '#fefce8', '#ede9fe', 1, 1)
        + lg('ih_ch6_c1', '#ffffff', '#fef3c7', 0, 1)
        + lg('ih_ch6_c2', '#ffffff', '#fce7f3', 0, 1)
        + lg('ih_ch6_c3', '#ffffff', '#e0f2fe', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch6_bg)"/>'
    b += '<rect x="130" y="16" width="460" height="32" rx="16" fill="#ffffff" stroke="#7c3aed" stroke-width="2"/>'
    b += '<text x="360" y="37" font-size="13" font-weight="700" fill="#6d28d9" text-anchor="middle">नए विचार: गौतम बुद्ध · उपनिषद · वर्द्धमान महावीर · आश्रम व्यवस्था</text>'
    cards = [
        (36, 'गौतम बुद्ध (सिद्धार्थ)', 'बोधगया (पीपल) · सारनाथ\nतृष्णा त्याग · 3 बौद्ध पिटक', 'ih_ch6_c1', '#d97706'),
        (256, 'महावीर जैन (24वें)', 'कुण्डग्राम (540 ई.पू.) · त्रिरत्न\nअहिंसा व वल्लभी संकलन', 'ih_ch6_c2', '#db2777'),
        (476, 'उपनिषद, विहार व आश्रम', 'गुरु के समीप बैठना · संघ नियम\nब्रह्मचर्य, गृहस्थ, वानप्रस्थ, सन्यास', 'ih_ch6_c3', '#0284c7'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="66" width="208" height="138" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="80" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="99" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="136" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="162" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="196" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b2 += '<rect x="18" y="20" width="302" height="156" rx="12" fill="#fffbeb" stroke="#d97706" stroke-width="2.2"/>'
    b2 += '<text x="169" y="48" font-size="14" font-weight="700" fill="#92400e" text-anchor="middle">बौद्ध धर्म (गौतम बुद्ध)</text>'
    b2 += '<text x="169" y="80" font-size="11" fill="#1e293b" text-anchor="middle">• 563 ई.पू. लुम्बिनी – 483 ई.पू. कुशीनगर</text>'
    b2 += '<text x="169" y="106" font-size="11" fill="#1e293b" text-anchor="middle">• शिष्य: आनन्द, उपालि | भाषा: प्राकृत</text>'
    b2 += '<text x="169" y="132" font-size="11" fill="#1e293b" text-anchor="middle">• ग्रन्थ: विनयपिटक, सुतपिटक, अभिहम्मपिटक</text>'
    b2 += '<rect x="340" y="20" width="302" height="156" rx="12" fill="#fdf2f8" stroke="#db2777" stroke-width="2.2"/>'
    b2 += '<text x="491" y="48" font-size="14" font-weight="700" fill="#9d174d" text-anchor="middle">जैन धर्म (वर्द्धमान महावीर)</text>'
    b2 += '<text x="491" y="80" font-size="11" fill="#1e293b" text-anchor="middle">• 540 ई.पू. कुण्डग्राम – 468 ई.पू. पावापुरी</text>'
    b2 += '<text x="491" y="106" font-size="11" fill="#1e293b" text-anchor="middle">• संस्थापक ऋषभदेव, 24वें महावीर (लिच्छवि)</text>'
    b2 += '<text x="491" y="132" font-size="11" fill="#1e293b" text-anchor="middle">• त्रिरत्न व दिगम्बर-स्वेताम्बर | शिक्षाएँ: अहिंसा</text>'
    save('buddha_mahavira', 660, 196, b2, '')

    b3 = '<rect width="660" height="168" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    b3 += '<text x="330" y="28" font-size="13.5" font-weight="700" fill="#0369a1" text-anchor="middle">आश्रम व्यवस्था — जीवन के 4 चरण</text>'
    stages = [
        (90, '1. ब्रह्मचर्य', 'सादा जीवन व वेदों का अध्ययन', '#0284c7'),
        (250, '2. गृहस्थ', 'विवाह के पश्चात गृहस्थ प्रवेश', '#15803d'),
        (410, '3. वानप्रस्थ', 'जंगल में रहकर साधना करना', '#d97706'),
        (570, '4. सन्यास', 'सब त्याग कर सन्यासी बनना', '#7c3aed'),
    ]
    for i, (cx, t, sub, col) in enumerate(stages):
        b3 += f'<rect x="{cx-68}" y="46" width="136" height="100" rx="10" fill="#ffffff" stroke="{col}" stroke-width="2"/>'
        b3 += f'<text x="{cx}" y="76" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b3 += f'<text x="{cx}" y="108" font-size="9.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
        if i < 3:
            b3 += f'<line x1="{cx+70}" y1="96" x2="{cx+90}" y2="96" stroke="#64748b" stroke-width="2.5"/>'
    save('ashramas_cycle', 660, 168, b3, '')

    save('bodhi_tree', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="52" y="64" width="16" height="36" fill="#78350f"/>'
         '<circle cx="60" cy="48" r="28" fill="#22c55e" stroke="#15803d" stroke-width="2.5"/>'
         '<circle cx="42" cy="56" r="16" fill="#4ade80"/><circle cx="78" cy="56" r="16" fill="#4ade80"/>', '')
    save('stupa_dome', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<path d="M26 92 a34 34 0 0 1 68 0Z" fill="#fde68a" stroke="#b45309" stroke-width="2.5"/>'
         '<rect x="52" y="42" width="16" height="14" rx="2" fill="#d97706"/><line x1="60" y1="26" x2="60" y2="42" stroke="#92400e" stroke-width="3"/>'
         '<rect x="20" y="92" width="80" height="10" rx="3" fill="#92400e"/>', '')
    save('jain_gems', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<polygon points="60,26 76,46 60,66 44,46" fill="#ec4899" stroke="#831843" stroke-width="2"/>'
         '<polygon points="36,56 50,74 36,92 22,74" fill="#f59e0b" stroke="#92400e" stroke-width="2"/>'
         '<polygon points="84,56 98,74 84,92 70,74" fill="#3b82f6" stroke="#1e3a8a" stroke-width="2"/>', '')
    save('vihara_hall', 120, 120,
         '<ellipse cx="60" cy="108" rx="36" ry="5" fill="#00000018"/>'
         '<rect x="22" y="48" width="76" height="50" rx="6" fill="#e0f2fe" stroke="#0369a1" stroke-width="2.5"/>'
         '<polygon points="16,50 60,24 104,50" fill="#0284c7" stroke="#0c4a6e" stroke-width="2.2"/>'
         '<rect x="48" y="68" width="24" height="30" rx="12" fill="#0c4a6e"/>', '')


if __name__ == '__main__':
    build()
