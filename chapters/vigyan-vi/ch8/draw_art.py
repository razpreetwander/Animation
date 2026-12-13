#!/usr/bin/env python3
"""Generate detailed AceYourExaam-style SVG diagrams & icons for Vigyan VI Chapter 8 (शरीर मे गति)."""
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
        f'<radialGradient id="{gid}" cx=".35" cy=".3" r=".75">'
        f'<stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></radialGradient>'
    )


def pill(x: float, y: float, text: str, w: float = 150, fg: str = '#1d2330', stroke: str = '#1558b0', size: int = 13) -> str:
    return (
        f'<g><rect x="{x - w/2:.1f}" y="{y - 14:.1f}" width="{w}" height="28" rx="14" '
        f'fill="#ffffff" stroke="{stroke}" stroke-width="2.2"/>'
        f'<text x="{x:.1f}" y="{y + 4.5:.1f}" font-size="{size}" font-weight="700" '
        f'fill="{fg}" text-anchor="middle">{text}</text></g>'
    )


def leader(x1: float, y1: float, x2: float, y2: float, col: str = '#374151') -> str:
    return (
        f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="2.2" '
        f'stroke-dasharray="4 3"/><circle cx="{x1}" cy="{y1}" r="3.5" fill="{col}"/>'
    )


def shadow(cx: float = 60, cy: float = 108, rx: float = 34) -> str:
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="5.5" fill="#00000018"/>'


def build_hero() -> None:
    defs = (
        lgrad('ch8_hero_sky', '#dbeafe', '#93c5fd')
        + lgrad('ch8_hero_water', '#60a5fa', '#2563eb')
        + lgrad('ch8_hero_bone', '#fffbeb', '#fde68a')
    )
    b = '<rect width="720" height="230" fill="url(#ch8_hero_sky)"/>'
    # Ground + water split
    b += '<path d="M0 175 Q220 156 440 175 L440 230 H0Z" fill="#86efac"/>'
    b += '<path d="M440 172 Q520 162 590 174 T720 168 V230 H440Z" fill="url(#ch8_hero_water)"/>'
    # Running person (left)
    b += '<circle cx="115" cy="84" r="14" fill="#1e3a8a"/>'
    b += '<path d="M115 98 L108 134 L82 168 M108 134 L132 162 M112 108 L138 118 M112 108 L88 122" stroke="#1e3a8a" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    b += '<path d="M62 110 H80 M54 126 H76 M60 142 H82" stroke="#3b82f6" stroke-width="2.5" stroke-linecap="round"/>'
    # Center circular Skeleton & Joint Spotlight
    b += '<circle cx="290" cy="136" r="56" fill="#ffffff" stroke="#1558b0" stroke-width="3.5"/>'
    # Skull + spine + ribcage mini
    b += '<circle cx="290" cy="103" r="13" fill="url(#ch8_hero_bone)" stroke="#78350f" stroke-width="2"/>'
    b += '<circle cx="285" cy="102" r="2.2" fill="#334155"/><circle cx="295" cy="102" r="2.2" fill="#334155"/>'
    b += '<line x1="290" y1="116" x2="290" y2="165" stroke="#78350f" stroke-width="3.5" stroke-linecap="round"/>'
    for ry in (125, 134, 143):
        b += f'<ellipse cx="290" cy="{ry}" rx="17" ry="4" fill="none" stroke="#b45309" stroke-width="2.3"/>'
    b += '<path d="M270 124 L254 148 M310 124 L326 148 M278 165 L270 185 M302 165 L310 185" stroke="#b45309" stroke-width="3" stroke-linecap="round"/>'
    # Joint spotlight (ball & socket)
    b += '<circle cx="430" cy="128" r="38" fill="#fff7ed" stroke="#b85c00" stroke-width="3"/>'
    b += '<path d="M412 114 C402 128 408 144 422 146" fill="none" stroke="#92400e" stroke-width="6" stroke-linecap="round"/>'
    b += '<circle cx="424" cy="129" r="10" fill="#fde68a" stroke="#92400e" stroke-width="2.2"/>'
    b += '<path d="M432 132 L454 146" stroke="#fde68a" stroke-width="8" stroke-linecap="round"/>'
    b += '<path d="M432 132 L454 146" stroke="#92400e" stroke-width="2.2" stroke-linecap="round"/>'
    # Earthworm on grass + Fish in water (right)
    b += '<path d="M356 184 Q374 176 392 184 T428 182" stroke="#be185d" stroke-width="8" fill="none" stroke-linecap="round"/>'
    b += '<path d="M530 198 Q565 180 605 198 Q565 216 530 198Z" fill="#f97316" stroke="#9a3412" stroke-width="2"/>'
    b += '<polygon points="605,198 626,184 622,212" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
    b += '<circle cx="544" cy="195" r="3" fill="#1e293b"/>'
    # Flying bird top right
    b += '<path d="M560 92 Q578 74 595 90 Q612 74 630 92" fill="none" stroke="#1e3a8a" stroke-width="3.5" stroke-linecap="round"/>'

    badges = [
        (88, 30, 'संधियाँ', 100, '#1558b0', '#eef5ff'),
        (230, 30, 'कंकाल व पसली-पिंजर', 176, '#6b3fa0', '#f6f0ff'),
        (415, 30, 'पेशियों का संकुचन', 156, '#b4232c', '#fff1f1'),
        (595, 30, 'जीवों में गति', 140, '#1f7a3a', '#ebfbee'),
    ]
    for bx, by, lbl, bw, st, bg in badges:
        b += f'<rect x="{bx-bw/2:.1f}" y="{by-15}" width="{bw:.1f}" height="30" rx="15" fill="{bg}" stroke="{st}" stroke-width="2.2"/>'
        b += f'<text x="{bx}" y="{by+5}" font-size="13" font-weight="700" fill="{st}" text-anchor="middle">{lbl}</text>'
    save('hero', 720, 230, b, defs)


def build_diagrams() -> None:
    # 1. joints_types.svg: कंदुक-खल्लिका, हिंज, अचल संधि
    defs1 = lgrad('ch8_jt_bg', '#fff7ed', '#ffedd5') + lgrad('ch8_jt_bone', '#fef3c7', '#f59e0b')
    b1 = '<rect x="6" y="6" width="668" height="218" rx="14" fill="url(#ch8_jt_bg)" stroke="#fdba74" stroke-width="2"/>'
    b1 += '<line x1="226" y1="20" x2="226" y2="210" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'
    b1 += '<line x1="452" y1="20" x2="452" y2="210" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'

    # Panel 1: कंदुक-खल्लिका
    b1 += '<path d="M72 82 C54 102 60 132 82 140" fill="none" stroke="#92400e" stroke-width="11" stroke-linecap="round"/>'
    b1 += '<circle cx="88" cy="112" r="16" fill="url(#ch8_jt_bone)" stroke="#78350f" stroke-width="2.5"/>'
    b1 += '<path d="M100 116 L154 148" stroke="#fde68a" stroke-width="15" stroke-linecap="round"/>'
    b1 += '<path d="M100 116 L154 148" stroke="#78350f" stroke-width="2.5" stroke-linecap="round"/>'
    # Circular arrows showing all-direction motion
    b1 += '<path d="M148 92 A34 34 0 1 1 124 156" fill="none" stroke="#ea580c" stroke-width="2.5" stroke-dasharray="4 3"/>'
    b1 += '<polygon points="148,92 140,86 144,98" fill="#ea580c"/>'
    b1 += pill(116, 36, 'कंदुक-खल्लिका संधि', 176, '#b85c00', '#b85c00', 13)
    b1 += pill(116, 198, 'सभी दिशाओं में गति (कंधा)', 194, '#b85c00', '#f59f00', 12)

    # Panel 2: हिंज संधि (घुटना/कोहनी)
    b1 += '<path d="M312 66 L328 110" stroke="#fde68a" stroke-width="16" stroke-linecap="round"/>'
    b1 += '<path d="M312 66 L328 110" stroke="#78350f" stroke-width="2.5"/>'
    b1 += '<circle cx="332" cy="116" r="12" fill="#fed7aa" stroke="#78350f" stroke-width="2.5"/>'
    b1 += '<path d="M336 122 L380 150" stroke="#fde68a" stroke-width="15" stroke-linecap="round"/>'
    b1 += '<path d="M336 122 L380 150" stroke="#78350f" stroke-width="2.5"/>'
    b1 += '<path d="M388 112 A42 42 0 0 1 364 166" fill="none" stroke="#1558b0" stroke-width="3"/>'
    b1 += '<polygon points="388,112 380,116 392,122" fill="#1558b0"/><polygon points="364,166 373,162 365,154" fill="#1558b0"/>'
    b1 += pill(339, 36, 'हिंज संधि (घुटना)', 166, '#1558b0', '#1558b0', 13)
    b1 += pill(339, 198, 'आगे और पीछे एक दिशा', 184, '#1558b0', '#3b82f6', 12)

    # Panel 3: अचल संधि (खोपड़ी)
    b1 += '<path d="M522 132 C516 82 562 64 598 76 C622 86 626 118 612 138 L598 158 H544 L540 140 Z" fill="#fef3c7" stroke="#78350f" stroke-width="2.8"/>'
    # Cranial suture line
    b1 += '<path d="M535 102 l8 -6 l6 8 l8 -6 l6 8 l8 -6 l8 6" fill="none" stroke="#b4232c" stroke-width="2.5"/>'
    b1 += '<circle cx="585" cy="114" r="6" fill="#475569"/><circle cx="604" cy="114" r="5" fill="#475569"/>'
    b1 += leader(568, 102, 568, 66, '#b4232c')
    b1 += pill(566, 36, 'अचल संधि (खोपड़ी)', 168, '#b4232c', '#b4232c', 13)
    b1 += pill(566, 198, 'अस्थि हिल नहीं सकती', 180, '#b4232c', '#e03131', 12)
    save('joints_types', 680, 230, b1, defs1)

    # 2. skeleton_ribcage.svg: कंकाल + पसली-पिंजर
    defs2 = lgrad('ch8_sk_bg', '#f3f0ff', '#eef2ff') + lgrad('ch8_sk_bone', '#ffffff', '#fde68a')
    b2 = '<rect x="6" y="6" width="668" height="238" rx="14" fill="url(#ch8_sk_bg)" stroke="#c4b5fd" stroke-width="2"/>'
    b2 += '<line x1="310" y1="22" x2="310" y2="228" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'

    # Left: Full Skeleton
    b2 += '<circle cx="135" cy="52" r="18" fill="url(#ch8_sk_bone)" stroke="#78350f" stroke-width="2.5"/>'
    b2 += '<circle cx="129" cy="50" r="3" fill="#334155"/><circle cx="141" cy="50" r="3" fill="#334155"/>'
    b2 += '<line x1="135" y1="70" x2="135" y2="148" stroke="#78350f" stroke-width="4.5" stroke-linecap="round"/>'
    for ry in (86, 97, 108, 119):
        b2 += f'<ellipse cx="135" cy="{ry}" rx="24" ry="5.5" fill="none" stroke="#92400e" stroke-width="2.5"/>'
    b2 += '<path d="M104 82 H166 M104 82 L88 128 M166 82 L182 128" stroke="#b45309" stroke-width="4" stroke-linecap="round"/>'
    b2 += '<path d="M114 148 Q135 162 156 148 L148 166 H122Z" fill="#fde68a" stroke="#78350f" stroke-width="2"/>'
    b2 += '<path d="M122 162 L114 202 M148 162 L156 202" stroke="#b45309" stroke-width="5" stroke-linecap="round"/>'
    b2 += leader(152, 46, 224, 42, '#6b3fa0') + pill(236, 42, 'खोपड़ी', 92, '#6b3fa0', '#6b3fa0', 12)
    b2 += leader(180, 118, 224, 112, '#6b3fa0') + pill(236, 112, 'अस्थियाँ', 96, '#6b3fa0', '#6b3fa0', 12)
    b2 += pill(135, 226, 'मानव कंकाल', 140, '#6b3fa0', '#6b3fa0', 13)

    # Right: Detailed Ribcage (पसली-पिंजर)
    # Spine back
    for vy in range(52, 192, 13):
        b2 += f'<rect x="444" y="{vy}" width="16" height="9" rx="3" fill="#e2e8f0" stroke="#475569" stroke-width="1.6"/>'
    # Curved ribs
    for idx, (ry, rx) in enumerate(((62, 36), (78, 48), (94, 56), (110, 60), (126, 58), (142, 52), (158, 42))):
        b2 += f'<path d="M444 {ry} C{444-rx} {ry-4} {444-rx} {ry+20} 446 {ry+18}" fill="none" stroke="#fef3c7" stroke-width="7" stroke-linecap="round"/>'
        b2 += f'<path d="M444 {ry} C{444-rx} {ry-4} {444-rx} {ry+20} 446 {ry+18}" fill="none" stroke="#92400e" stroke-width="2" stroke-linecap="round"/>'
        b2 += f'<path d="M460 {ry} C{460+rx} {ry-4} {460+rx} {ry+20} 458 {ry+18}" fill="none" stroke="#fef3c7" stroke-width="7" stroke-linecap="round"/>'
        b2 += f'<path d="M460 {ry} C{460+rx} {ry-4} {460+rx} {ry+20} 458 {ry+18}" fill="none" stroke="#92400e" stroke-width="2" stroke-linecap="round"/>'
    # Sternum (वक्ष की अस्थि)
    b2 += '<rect x="446" y="60" width="12" height="92" rx="6" fill="#fde68a" stroke="#78350f" stroke-width="2.5"/>'
    b2 += leader(452, 70, 578, 54, '#1f7a3a') + pill(586, 54, 'वक्ष की अस्थि', 132, '#1f7a3a', '#1f7a3a', 12)
    b2 += leader(510, 110, 580, 110, '#1f7a3a') + pill(588, 110, 'पसलियाँ', 112, '#1f7a3a', '#1f7a3a', 12)
    b2 += leader(452, 182, 578, 170, '#1f7a3a') + pill(586, 170, 'मेरुदंड', 112, '#1f7a3a', '#1f7a3a', 12)
    b2 += pill(452, 226, 'पसली-पिंजर (शंकुरूपी बक्सा)', 220, '#1f7a3a', '#1f7a3a', 12)
    save('skeleton_ribcage', 680, 250, b2, defs2)

    # 3. muscle_pull.svg: पेशियों के संकुचन से अस्थियाँ खिंचती हैं
    defs3 = lgrad('ch8_mp_bg', '#fff1f2', '#ffe4e6') + lgrad('ch8_mp_mus', '#ef4444', '#b91c1c')
    b3 = '<rect x="6" y="6" width="628" height="178" rx="14" fill="url(#ch8_mp_bg)" stroke="#fda4af" stroke-width="2"/>'
    # Upper bone + forearm bone hinged
    b3 += '<path d="M120 42 L134 128" stroke="#fde68a" stroke-width="20" stroke-linecap="round"/>'
    b3 += '<path d="M120 42 L134 128" stroke="#78350f" stroke-width="2.5"/>'
    b3 += '<path d="M138 134 L268 110" stroke="#fde68a" stroke-width="17" stroke-linecap="round"/>'
    b3 += '<path d="M138 134 L268 110" stroke="#78350f" stroke-width="2.5"/>'
    # Bulging biceps muscle pulling forearm up
    b3 += '<path d="M130 56 C168 62 174 102 152 126 C138 112 132 82 130 56Z" fill="url(#ch8_mp_mus)" stroke="#7f1d1d" stroke-width="2.5"/>'
    b3 += '<path d="M152 126 L186 125" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
    # Upward pull arrow
    b3 += '<path d="M258 145 Q282 125 272 86" fill="none" stroke="#b4232c" stroke-width="3.5"/>'
    b3 += '<polygon points="272,82 264,95 279,95" fill="#b4232c"/>'
    b3 += leader(158, 92, 410, 56, '#b4232c') + pill(456, 56, 'पेशी का संकुचन (फूलना)', 208, '#b4232c', '#b4232c', 13)
    b3 += leader(232, 118, 410, 128, '#1558b0') + pill(456, 128, 'खिंचने से अस्थि ऊपर उठती है', 220, '#1558b0', '#1558b0', 12)
    save('muscle_pull', 640, 190, b3, defs3)

    # 4. hinge_joint.svg: हिंज संधि (दरवाजे का कब्जा vs कोहनी/घुटना)
    defs4 = lgrad('ch8_hj_bg', '#eef5ff', '#dbeafe')
    b4 = '<rect x="6" y="6" width="628" height="173" rx="14" fill="url(#ch8_hj_bg)" stroke="#93c5fd" stroke-width="2"/>'
    # Door hinge analogy on left
    b4 += '<rect x="64" y="42" width="38" height="86" rx="4" fill="#94a3b8" stroke="#334155" stroke-width="2"/>'
    b4 += '<rect x="112" y="42" width="54" height="86" rx="4" fill="#cbd5e1" stroke="#334155" stroke-width="2"/>'
    b4 += '<rect x="98" y="54" width="16" height="22" rx="4" fill="#475569"/><rect x="98" y="92" width="16" height="22" rx="4" fill="#475569"/>'
    b4 += '<path d="M138 140 A45 45 0 0 0 184 96" fill="none" stroke="#1558b0" stroke-width="2.8" stroke-dasharray="4 3"/>'
    b4 += pill(120, 158, 'दरवाजे के कब्जे जैसा', 176, '#1558b0', '#1558b0', 12)
    # Arrow
    b4 += '<text x="234" y="98" font-size="28" font-weight="700" fill="#1558b0" text-anchor="middle">=</text>'
    # Knee joint on right
    b4 += '<path d="M320 42 L344 102" stroke="#fde68a" stroke-width="18" stroke-linecap="round"/><path d="M320 42 L344 102" stroke="#78350f" stroke-width="2.5"/>'
    b4 += '<circle cx="348" cy="108" r="13" fill="#fed7aa" stroke="#78350f" stroke-width="2.5"/>'
    b4 += '<path d="M352 114 L344 156" stroke="#fde68a" stroke-width="16" stroke-linecap="round"/><path d="M352 114 L344 156" stroke="#78350f" stroke-width="2.5"/>'
    b4 += '<path d="M352 114 L394 140" stroke="#fde68a" stroke-width="14" stroke-dasharray="5 4" stroke-linecap="round"/>'
    b4 += '<path d="M366 146 A38 38 0 0 0 398 118" fill="none" stroke="#b4232c" stroke-width="2.5"/>'
    b4 += pill(504, 62, 'केवल एक ही दिशा में', 178, '#1558b0', '#1558b0', 13)
    b4 += pill(504, 118, 'आगे व पीछे की गति', 178, '#b4232c', '#b4232c', 13)
    save('hinge_joint', 640, 185, b4, defs4)

    # 5. earthworm_motion.svg: केंचुए में गति (विस्तरण व संकुचन)
    defs5 = lgrad('ch8_ew_bg', '#ecfdf5', '#d1fae5') + lgrad('ch8_ew_soil', '#a47148', '#6f4522')
    b5 = '<rect x="6" y="6" width="628" height="178" rx="14" fill="url(#ch8_ew_bg)" stroke="#6ee7b7" stroke-width="2"/>'
    b5 += '<rect x="18" y="128" width="604" height="44" rx="8" fill="url(#ch8_ew_soil)"/>'
    # Step 1: Front stretches (विस्तरण)
    b5 += '<ellipse cx="115" cy="116" rx="40" ry="15" fill="#db2777" stroke="#831843" stroke-width="2.5"/>'
    b5 += '<ellipse cx="185" cy="119" rx="52" ry="9" fill="#f472b6" stroke="#831843" stroke-width="2.5"/>'
    for rx in range(86, 226, 12):
        b5 += f'<line x1="{rx}" y1="108" x2="{rx}" y2="128" stroke="#831843" stroke-width="1.5"/>'
    b5 += '<path d="M242 118 H274" stroke="#15803d" stroke-width="3.5"/><polygon points="278,118 268,112 268,124" fill="#15803d"/>'
    b5 += pill(150, 48, '1. अगला भाग आगे फैलना (विस्तरण)', 250, '#1f7a3a', '#1f7a3a', 12)
    # Step 2: Rear contracts forward (संकुचन)
    b5 += '<ellipse cx="426" cy="119" rx="46" ry="9" fill="#f472b6" stroke="#831843" stroke-width="2.5"/>'
    b5 += '<ellipse cx="496" cy="115" rx="42" ry="16" fill="#db2777" stroke="#831843" stroke-width="2.5"/>'
    for rx in range(392, 530, 12):
        b5 += f'<line x1="{rx}" y1="106" x2="{rx}" y2="128" stroke="#831843" stroke-width="1.5"/>'
    b5 += '<path d="M546 118 H578" stroke="#15803d" stroke-width="3.5"/><polygon points="582,118 572,112 572,124" fill="#15803d"/>'
    b5 += pill(474, 48, '2. पिछला भाग सिकुड़ना (संकुचन)', 244, '#b4232c', '#b4232c', 12)
    b5 += pill(320, 152, 'बारी-बारी से विस्तरण एवं संकुचन द्वारा गति', 310, '#78350f', '#92400e', 12)
    save('earthworm_motion', 640, 190, b5, defs5)

    # 6. muscle_pair.svg: पेशियों के जोड़े का एकांतर क्रम
    defs6 = lgrad('ch8_pr_bg', '#fff7ed', '#fef3c7')
    b6 = '<rect x="6" y="6" width="628" height="178" rx="14" fill="url(#ch8_pr_bg)" stroke="#fcd34d" stroke-width="2"/>'
    b6 += '<line x1="320" y1="20" x2="320" y2="170" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'
    # Left arm bent up
    b6 += '<path d="M88 52 L98 124 L182 100" fill="none" stroke="#fde68a" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    b6 += '<path d="M88 52 L98 124 L182 100" fill="none" stroke="#78350f" stroke-width="2"/>'
    b6 += '<ellipse cx="106" cy="88" rx="14" ry="26" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b6 += '<ellipse cx="82" cy="88" rx="6" ry="26" fill="#fca5a5" stroke="#991b1b" stroke-width="2"/>'
    b6 += pill(186, 46, 'ऊपरी पेशी : सिकुड़ी', 150, '#b4232c', '#b4232c', 12)
    b6 += pill(186, 152, 'निचली पेशी : फैली', 150, '#1f7a3a', '#1f7a3a', 12)
    # Right arm straightened
    b6 += '<path d="M402 48 L412 118 L478 148" fill="none" stroke="#fde68a" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
    b6 += '<path d="M402 48 L412 118 L478 148" fill="none" stroke="#78350f" stroke-width="2"/>'
    b6 += '<ellipse cx="418" cy="84" rx="7" ry="26" fill="#fca5a5" stroke="#991b1b" stroke-width="2"/>'
    b6 += '<ellipse cx="394" cy="84" rx="13" ry="24" fill="#dc2626" stroke="#7f1d1d" stroke-width="2"/>'
    b6 += pill(504, 46, 'ऊपरी पेशी : फैली', 150, '#1f7a3a', '#1f7a3a', 12)
    b6 += pill(504, 152, 'निचली पेशी : सिकुड़ी', 150, '#b4232c', '#b4232c', 12)
    save('muscle_pair', 640, 190, b6, defs6)

    # 7. fish_swimming.svg: मछली के पंख — संतुलन व दिशा निर्धारण
    defs7 = lgrad('ch8_fs_bg', '#e0f2fe', '#bae6fd') + lgrad('ch8_fs_body', '#fb923c', '#ea580c')
    b7 = '<rect x="6" y="6" width="628" height="178" rx="14" fill="url(#ch8_fs_bg)" stroke="#7dd3fc" stroke-width="2"/>'
    # Water ripples
    for wy in (48, 98, 146):
        b7 += f'<path d="M24 {wy} Q80 {wy-8} 136 {wy} T248 {wy}" fill="none" stroke="#38bdf8" stroke-width="2" opacity="0.5"/>'
    # Fish body + dorsal, pectoral, tail fins
    b7 += '<path d="M180 46 Q216 26 248 64 L196 72Z" fill="#fdba74" stroke="#9a3412" stroke-width="2"/>'  # dorsal
    b7 += '<path d="M196 126 Q218 152 240 132 L212 118Z" fill="#fdba74" stroke="#9a3412" stroke-width="2"/>'  # pelvic
    b7 += '<path d="M130 96 C168 54 268 54 316 96 C268 138 168 138 130 96Z" fill="url(#ch8_fs_body)" stroke="#9a3412" stroke-width="2.8"/>'
    b7 += '<path d="M312 96 L362 62 Q350 96 362 130 Z" fill="#fdba74" stroke="#9a3412" stroke-width="2.5"/>'  # tail fin
    b7 += '<path d="M174 102 Q196 122 214 114 Q198 98 174 102Z" fill="#fed7aa" stroke="#9a3412" stroke-width="2"/>'  # pectoral fin
    b7 += '<path d="M164 78 Q174 96 164 114" fill="none" stroke="#7c2d12" stroke-width="2.5"/>'
    b7 += '<circle cx="148" cy="88" r="5" fill="#ffffff"/><circle cx="147" cy="88" r="2.6" fill="#0f172a"/>'
    # Labels
    b7 += leader(214, 48, 444, 48, '#1558b0') + pill(490, 48, 'पंख : जल में संतुलन', 184, '#1558b0', '#1558b0', 13)
    b7 += leader(346, 96, 444, 100, '#b85c00') + pill(490, 100, 'पूंछ पंख : दिशा निर्धारण', 194, '#b85c00', '#b85c00', 13)
    b7 += leader(212, 134, 444, 148, '#1f7a3a') + pill(490, 148, 'धारा रेखीय शरीर', 164, '#1f7a3a', '#1f7a3a', 13)
    save('fish_swimming', 640, 190, b7, defs7)


def build_icons() -> None:
    # 120x120 custom icons for ch8
    # walk
    save('walk', 120, 120,
         shadow() + '<circle cx="60" cy="24" r="11" fill="url(#ch8_ic_wk)" stroke="#1e3a8a" stroke-width="2.5"/>'
         '<path d="M60 35 L58 64 L40 100 M58 64 L78 98 M58 44 L40 66 M58 44 L78 62" stroke="#1d4ed8" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
         lgrad('ch8_ic_wk', '#93c5fd', '#2563eb'))
    # stroll
    save('stroll', 120, 120,
         shadow() + '<circle cx="58" cy="24" r="11" fill="url(#ch8_ic_st)" stroke="#0f766e" stroke-width="2.5"/>'
         '<path d="M58 35 L56 66 L46 100 M56 66 L68 100 M56 44 L44 70 M56 44 L70 68" stroke="#0d9488" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M22 104 H98" stroke="#14b8a6" stroke-width="2.5" stroke-dasharray="5 4"/>',
         lgrad('ch8_ic_st', '#5eead4', '#0f766e'))
    # run
    save('run', 120, 120,
         shadow() + '<circle cx="68" cy="22" r="11" fill="url(#ch8_ic_rn)" stroke="#b4232c" stroke-width="2.5"/>'
         '<path d="M64 33 L54 62 L30 88 M54 62 L84 74 L74 102 M60 42 L86 48 M60 42 L36 52" stroke="#dc2626" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M18 44 H36 M14 60 H32" stroke="#f87171" stroke-width="3" stroke-linecap="round"/>',
         lgrad('ch8_ic_rn', '#fca5a5', '#dc2626'))
    # fly
    save('fly', 120, 120,
         shadow(60, 106, 26) + '<path d="M22 52 Q42 22 60 56 Q78 22 98 52 Q76 74 60 66 Q44 74 22 52Z" fill="url(#ch8_ic_fl)" stroke="#0369a1" stroke-width="2.5"/>'
         '<ellipse cx="60" cy="64" rx="12" ry="16" fill="#38bdf8" stroke="#0369a1" stroke-width="2"/>'
         '<circle cx="60" cy="48" r="7" fill="#0284c7"/><polygon points="60,41 64,34 56,34" fill="#f59e0b"/>',
         lgrad('ch8_ic_fl', '#bae6fd', '#0284c7'))
    # jump
    save('jump', 120, 120,
         shadow(60, 110, 28) + '<circle cx="60" cy="20" r="10" fill="url(#ch8_ic_jp)" stroke="#15803d" stroke-width="2.5"/>'
         '<path d="M60 30 L60 56 L42 74 L46 92 M60 56 L78 74 L74 92 M60 38 L36 22 M60 38 L84 22" stroke="#16a34a" stroke-width="6.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M60 104 V86" stroke="#22c55e" stroke-width="3"/><polygon points="60,82 54,90 66,90" fill="#22c55e"/>',
         lgrad('ch8_ic_jp', '#86efac', '#16a34a'))
    # crawl
    save('crawl', 120, 120,
         shadow() + '<path d="M18 82 Q44 64 68 80 T104 76" stroke="url(#ch8_ic_cw)" stroke-width="14" fill="none" stroke-linecap="round"/>'
         '<circle cx="98" cy="74" r="2.5" fill="#fff"/>'
         '<path d="M26 78 l4 8 M42 71 l4 8 M60 76 l4 8 M78 82 l4 8" stroke="#831843" stroke-width="1.8"/>',
         lgrad('ch8_ic_cw', '#f472b6', '#be185d'))
    # swim
    save('swim', 120, 120,
         '<path d="M16 74 Q38 62 60 74 T104 74" fill="none" stroke="#38bdf8" stroke-width="4" stroke-linecap="round"/>'
         '<path d="M16 90 Q38 78 60 90 T104 90" fill="none" stroke="#0284c7" stroke-width="4" stroke-linecap="round"/>'
         '<path d="M24 52 C42 28 74 28 92 52 C74 74 42 74 24 52Z" fill="url(#ch8_ic_sw)" stroke="#9a3412" stroke-width="2.5"/>'
         '<polygon points="90,52 108,36 105,68" fill="#fb923c" stroke="#9a3412" stroke-width="2"/>'
         '<circle cx="38" cy="48" r="3.5" fill="#1e293b"/>',
         lgrad('ch8_ic_sw', '#fdba74', '#ea580c'))
    # elbow
    save('elbow', 120, 120,
         shadow() + '<path d="M34 26 L44 74 L92 60" stroke="#fde68a" stroke-width="18" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M34 26 L44 74 L92 60" stroke="#92400e" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<circle cx="44" cy="74" r="12" fill="url(#ch8_ic_eb)" stroke="#6b3fa0" stroke-width="2.5"/>',
         rgrad('ch8_ic_eb', '#e9d5ff', '#7e22ce'))
    # shoulder
    save('shoulder', 120, 120,
         shadow() + '<path d="M32 38 C20 56 26 84 48 88" fill="none" stroke="#78350f" stroke-width="8" stroke-linecap="round"/>'
         '<circle cx="50" cy="60" r="16" fill="url(#ch8_ic_sh)" stroke="#6b3fa0" stroke-width="2.5"/>'
         '<path d="M62 66 L98 92" stroke="#fde68a" stroke-width="16" stroke-linecap="round"/><path d="M62 66 L98 92" stroke="#92400e" stroke-width="2.5" stroke-linecap="round"/>',
         rgrad('ch8_ic_sh', '#e9d5ff', '#7e22ce'))
    # neck
    save('neck', 120, 120,
         shadow() + '<circle cx="60" cy="34" r="18" fill="url(#ch8_ic_nk)" stroke="#6b3fa0" stroke-width="2.5"/>'
         '<rect x="51" y="52" width="18" height="24" rx="5" fill="#fde68a" stroke="#92400e" stroke-width="2.5"/>'
         '<path d="M26 98 C26 78 94 78 94 98Z" fill="#c4b5fd" stroke="#6b3fa0" stroke-width="2.5"/>'
         '<path d="M34 64 A28 10 0 0 0 86 64" fill="none" stroke="#6b3fa0" stroke-width="2.2" stroke-dasharray="3 2"/>',
         lgrad('ch8_ic_nk', '#fef3c7', '#f59e0b'))


def main() -> None:
    build_hero()
    build_diagrams()
    build_icons()
    print(f'Generated {len(list(OUT.glob("*.svg")))} SVGs in {OUT}')


if __name__ == '__main__':
    main()
