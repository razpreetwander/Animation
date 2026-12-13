#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Itihas Ch 10 (Naye Samrajya aur Rajya)."""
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
        lg('ih_ch10_bg', '#fff7ed', '#f5f3ff', 1, 1)
        + lg('ih_ch10_c1', '#ffffff', '#ffedd5', 0, 1)
        + lg('ih_ch10_c2', '#ffffff', '#e0e7ff', 0, 1)
        + lg('ih_ch10_c3', '#ffffff', '#fce7f3', 0, 1)
    )
    b = '<rect width="720" height="230" fill="url(#ih_ch10_bg)"/>'
    b += '<rect x="135" y="18" width="450" height="32" rx="16" fill="#ffffff" stroke="#b45309" stroke-width="2"/>'
    b += '<text x="360" y="39" font-size="13" font-weight="700" fill="#b45309" text-anchor="middle">नए साम्राज्य व प्रशस्तियाँ: गुप्त वंश · हर्षवर्धन · पल्लव व चालुक्य</text>'
    cards = [
        (36, 'समुद्रगुप्त की प्रशस्ति', 'हरिषेण · 4 नीतियाँ\nविक्रम संवत (58 ई.पू.)', 'ih_ch10_c1', '#ea580c'),
        (256, 'हर्षवर्धन व पुलकेशिन II', 'बाणभट्ट (हर्षचरित) · ह्वेन त्सांग\nरविकीर्ति की ऐहोल प्रशस्ति', 'ih_ch10_c2', '#4f46e5'),
        (476, 'प्रशासन, सेना व सभाएँ', 'सामंत कर · सभा (ब्राह्मण)\nनगरम (व्यापारी) · कालिदास', 'ih_ch10_c3', '#db2777'),
    ]
    for x, t, sub, gid, col in cards:
        b += f'<rect x="{x}" y="68" width="208" height="136" rx="14" fill="url(#{gid})" stroke="{col}" stroke-width="2.2"/>'
        b += f'<rect x="{x+14}" y="82" width="180" height="28" rx="8" fill="{col}"/>'
        b += f'<text x="{x+104}" y="101" font-size="12" font-weight="700" fill="#ffffff" text-anchor="middle">{t}</text>'
        lines = sub.split('\n')
        b += f'<text x="{x+104}" y="138" font-size="11.2" font-weight="600" fill="#1e293b" text-anchor="middle">{lines[0]}</text>'
        b += f'<text x="{x+104}" y="164" font-size="11" fill="#475569" text-anchor="middle">{lines[1]}</text>'
    save('hero', 720, 230, b, defs)

    save(
        'prashasti_pillar', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<rect x="44" y="26" width="32" height="76" rx="4" fill="#cbd5e1" stroke="#334155" stroke-width="2.5"/>'
        '<rect x="34" y="96" width="52" height="12" rx="3" fill="#64748b" stroke="#334155" stroke-width="2"/>'
        '<line x1="50" y1="42" x2="70" y2="42" stroke="#b45309" stroke-width="2.5"/>'
        '<line x1="50" y1="54" x2="70" y2="54" stroke="#b45309" stroke-width="2.5"/>'
        '<line x1="50" y1="66" x2="70" y2="66" stroke="#b45309" stroke-width="2.5"/>', ''
    )
    save(
        'royal_crown', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<path d="M24 84 L32 38 L48 60 L60 28 L72 60 L88 38 L96 84 Z" fill="#f59e0b" stroke="#92400e" stroke-width="2.5" stroke-linejoin="round"/>'
        '<rect x="24" y="84" width="72" height="14" rx="4" fill="#d97706" stroke="#92400e" stroke-width="2"/>'
        '<circle cx="60" cy="64" r="5" fill="#dc2626"/>', ''
    )
    save(
        'sabha_scroll', 120, 120,
        '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
        '<rect x="28" y="24" width="64" height="76" rx="8" fill="#ede9fe" stroke="#6d28d9" stroke-width="2.5"/>'
        '<circle cx="60" cy="48" r="10" fill="#7c3aed"/>'
        '<line x1="40" y1="70" x2="80" y2="70" stroke="#5b21b6" stroke-width="2.5"/>'
        '<line x1="40" y1="82" x2="80" y2="82" stroke="#5b21b6" stroke-width="2.5"/>', ''
    )

    b2 = '<rect width="660" height="196" rx="12" fill="#fff7ed" stroke="#fdba74" stroke-width="2"/>'
    b2 += '<text x="330" y="28" font-size="13.5" font-weight="700" fill="#9a3412" text-anchor="middle">हरिषेण द्वारा वर्णित समुद्रगुप्त की चार नीतियाँ</text>'
    quads = [
        (170, 74, '1. आर्यावर्त (9 शासक)', 'हराकर साम्राज्य में विलय', '#dc2626', '#fee2e2'),
        (490, 74, '2. दक्षिणापथ (12 शासक)', 'हार के बाद समर्पण व शासन वापसी', '#2563eb', '#eff6ff'),
        (170, 146, '3. सीमांत गण / संघ', 'असम, बंगाल, नेपाल — उपहार व आज्ञा पालन', '#15803d', '#ecfdf5'),
        (490, 146, '4. बाहरी क्षेत्र (कुषाण-शक-लंका)', 'अधीनता स्वीकार व पुत्री विवाह', '#7c3aed', '#f3e8ff'),
    ]
    for cx, cy, t, sub, col, bg in quads:
        b2 += f'<rect x="{cx-144}" y="{cy-28}" width="288" height="58" rx="10" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        b2 += f'<text x="{cx}" y="{cy-6}" font-size="12" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="{cy+16}" font-size="10.8" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('samudragupta_policies', 660, 196, b2, '')

    b3 = '<rect width="660" height="186" rx="12" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2"/>'
    b3 += '<rect x="18" y="18" width="302" height="150" rx="12" fill="#eef2ff" stroke="#4f46e5" stroke-width="2.2"/>'
    b3 += '<text x="169" y="46" font-size="13.5" font-weight="700" fill="#3730a3" text-anchor="middle">उत्तर भारत: हर्षवर्धन</text>'
    b3 += '<text x="169" y="78" font-size="11" fill="#1e293b" text-anchor="middle">• थानेसर, मगध व बंगाल विजय (1400 साल पहले)</text>'
    b3 += '<text x="169" y="104" font-size="11" fill="#1e293b" text-anchor="middle">• बाणभट्ट: हर्षचरित · यात्री: ह्वेन त्सांग</text>'
    b3 += '<text x="169" y="130" font-size="11" fill="#475569" text-anchor="middle">• दक्कन में पुलकेशिन द्वितीय ने रोका</text>'
    b3 += '<rect x="340" y="18" width="302" height="150" rx="12" fill="#fdf2f8" stroke="#db2777" stroke-width="2.2"/>'
    b3 += '<text x="491" y="46" font-size="13.5" font-weight="700" fill="#9d174d" text-anchor="middle">दक्षिण भारत: पल्लव व चालुक्य</text>'
    b3 += '<text x="491" y="78" font-size="11" fill="#1e293b" text-anchor="middle">• पल्लव: काँचीपुरम से कावेरी डेल्टा · सभा व नगरम</text>'
    b3 += '<text x="491" y="104" font-size="11" fill="#1e293b" text-anchor="middle">• चालुक्य: कृष्णा-तुंगभद्रा · राजधानी ऐहोल</text>'
    b3 += '<text x="491" y="130" font-size="11" fill="#475569" text-anchor="middle">• पुलकेशिन II प्रशस्ति लेखक: रविकीर्ति</text>'
    save('harsha_chalukya', 660, 186, b3, '')


if __name__ == '__main__':
    build()
