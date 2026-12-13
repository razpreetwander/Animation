#!/usr/bin/env python3
"""Generate AceYourExaam-style SVG art for Malhar Ch 9 (Maiya Main Nahin Makhan Khayo - Surdas)."""
from pathlib import Path

OUT = Path(__file__).resolve().parent / 'art'
OUT.mkdir(parents=True, exist_ok=True)


def save(name: str, w: int, h: int, body: str, defs: str = '') -> None:
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>'
    (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')


def lg(gid: str, c1: str, c2: str, x2: int = 0, y2: int = 1) -> str:
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def build() -> None:
    defs = lg('mal_ch9_bg', '#fefce8', '#e0f2fe', 1, 1)
    b = '<rect width="720" height="230" fill="url(#mal_ch9_bg)"/>'
    b += '<rect x="0" y="176" width="720" height="54" fill="#fde68a"/>'
    # Earthen butter pot (Matki) + white butter + flute + peacock feather
    b += '<ellipse cx="360" cy="144" rx="54" ry="42" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
    b += '<ellipse cx="360" cy="108" rx="36" ry="12" fill="#f8fafc" stroke="#92400e" stroke-width="2.5"/>'
    b += '<ellipse cx="360" cy="106" rx="28" ry="8" fill="#fef08a"/>'
    # Golden flute across left-right
    b += '<rect x="130" y="138" width="140" height="10" rx="5" fill="#f59e0b" stroke="#92400e" stroke-width="2" transform="rotate(-14 200 143)"/>'
    # Peacock feather on right
    b += '<line x1="540" y1="168" x2="560" y2="86" stroke="#15803d" stroke-width="4" stroke-linecap="round"/>'
    b += '<ellipse cx="560" cy="84" rx="18" ry="24" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
    b += '<ellipse cx="560" cy="82" rx="9" ry="13" fill="#2563eb"/><circle cx="560" cy="80" r="4.5" fill="#1e1b4b"/>'
    for bx, t, col in [(155, 'सूरदास के भक्तिपद (ब्रजभाषा)', '#0284c7'), (360, 'माखन की मटकी व मुरली', '#b45309'), (565, 'माँ यशोदा का वात्सल्य', '#db2777')]:
        b += f'<rect x="{bx-92}" y="18" width="184" height="30" rx="15" fill="#ffffff" stroke="{col}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="38" font-size="11.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
    save('hero', 720, 230, b, defs)

    b2 = '<rect width="660" height="186" rx="12" fill="#f0f9ff" stroke="#7dd3fc" stroke-width="2"/>'
    cards = [
        (170, 56, 'सखाओं पर दोष', 'सभी सखाओं ने मिलकर मुख पर माखन लपेटा', '#0284c7', '#ffffff'),
        (490, 56, 'अपना चतुराई तर्क', 'सुबह गाय चराते हुए माखन कैसे खा सकता हूँ?', '#d97706', '#fffbeb'),
        (170, 134, 'ऊँचा छींका व छोटे हाथ', 'नानी बाहें छींके तक कैसे पहुँचेंगी?', '#7c3aed', '#f5f3ff'),
        (490, 134, 'माँ यशोदा का हँसना', 'बालक के चतुर तर्क सुनकर यशोदा मुस्कुराईं', '#15803d', '#ecfdf5'),
    ]
    for cx, cy, t, sub, col, bg in cards:
        b2 += f'<rect x="{cx-144}" y="{cy-26}" width="288" height="58" rx="10" fill="{bg}" stroke="{col}" stroke-width="2"/>'
        b2 += f'<text x="{cx}" y="{cy-4}" font-size="12.5" font-weight="700" fill="{col}" text-anchor="middle">{t}</text>'
        b2 += f'<text x="{cx}" y="{cy+16}" font-size="10.5" fill="#1e293b" text-anchor="middle">{sub}</text>'
    save('krishna_play', 660, 186, b2, '')

    save('butter_pot', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<ellipse cx="60" cy="68" rx="32" ry="26" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="44" rx="22" ry="8" fill="#fef08a" stroke="#78350f" stroke-width="2"/>', '')
    save('peacock_feather', 120, 120,
         '<ellipse cx="60" cy="108" rx="32" ry="5" fill="#00000018"/>'
         '<line x1="60" y1="98" x2="60" y2="36" stroke="#15803d" stroke-width="4"/>'
         '<ellipse cx="60" cy="46" rx="22" ry="28" fill="#22c55e" stroke="#15803d" stroke-width="2"/>'
         '<ellipse cx="60" cy="44" rx="12" ry="15" fill="#2563eb"/><circle cx="60" cy="42" r="6" fill="#0f172a"/>', '')
    save('krishna_flute', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<rect x="18" y="54" width="84" height="12" rx="6" fill="#f59e0b" stroke="#92400e" stroke-width="2" transform="rotate(-24 60 60)"/>'
         '<circle cx="48" cy="66" r="2.5" fill="#451a03"/><circle cx="60" cy="60" r="2.5" fill="#451a03"/><circle cx="72" cy="54" r="2.5" fill="#451a03"/>', '')
    save('mother_yashoda', 120, 120,
         '<ellipse cx="60" cy="108" rx="34" ry="5" fill="#00000018"/>'
         '<circle cx="60" cy="40" r="16" fill="#fed7aa"/><path d="M36 98 l6 -44 h36 l6 44Z" fill="#db2777" stroke="#831843" stroke-width="2"/>', '')


if __name__ == '__main__':
    build()
