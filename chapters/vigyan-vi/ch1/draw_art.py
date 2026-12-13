"""Chapter-1 ke diagrams (SVG). Naye chapter ke liye isi style mein naye diagrams banayein."""
import math, random
from pathlib import Path
OUT = Path(__file__).parent / "art"; OUT.mkdir(exist_ok=True)
random.seed(3)

def save(name, w, h, body, defs=""):
    (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" font-family="P"><defs>{defs}</defs>{body}</svg>', encoding="utf-8")

def grad(i, a, b):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'

def text(x, y, s, size=18, color="#1d2330", anchor="middle", weight=700):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>'

def leaf(x, y, ang, L, fill, vein="#d9f2c4"):
    W = L * .34
    veins = "".join(f'<path d="M{L*f} 0 q{L*.1} {-W*.3} {L*.17} {-W*.55} M{L*f} 0 q{L*.1} {W*.3} {L*.17} {W*.55}" />' for f in (.2,.4,.6))
    return (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M0 0 C{L*.25} {-W*1.3} {L*.75} {-W} {L} 0 C{L*.75} {W} {L*.25} {W*1.3} 0 0Z" fill="{fill}"/>'
            f'<g stroke="{vein}" stroke-width="1.3" fill="none"><path d="M0 0 H{L*.92}"/>{veins}</g></g>')

def roots(x, y, depth, spread, color="#c9a36b"):
    s = f'<path d="M{x} {y} q6 {depth*.5} -2 {depth}" stroke="{color}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    for i in range(1, 6):
        yy = y + depth*i/7
        for side in (-1, 1):
            d = spread*(1-i/8)*random.uniform(.7, 1.1)
            s += f'<path d="M{x} {yy} q{side*d*.5} 2 {side*d} {depth*.22}" stroke="{color}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    return s

# ---- hero: khet + thali
def hero():
    b = '<circle cx="640" cy="52" r="30" fill="#ffd43b"/>'
    b += '<path d="M0 120 Q180 60 360 115 T720 100 V230 H0Z" fill="#8fd16a"/><path d="M0 155 Q200 110 420 150 T720 140 V230 H0Z" fill="#5fb04a"/>'
    for x in list(range(20, 180, 26)) + list(range(560, 710, 26)):
        b += f'<path d="M{x} 195 q4 -35 0 -70" stroke="#e9b949" stroke-width="3" fill="none"/>'
        for k in range(5):
            y = 125 + k*9
            b += f'<ellipse cx="{x-5}" cy="{y}" rx="3.5" ry="8" transform="rotate(-30 {x-5} {y})" fill="#f6c945"/><ellipse cx="{x+5}" cy="{y}" rx="3.5" ry="8" transform="rotate(30 {x+5} {y})" fill="#f6c945"/>'
    b += '<ellipse cx="360" cy="155" rx="175" ry="66" fill="url(#steel)" stroke="#8a93a0" stroke-width="3"/><ellipse cx="360" cy="152" rx="155" ry="54" fill="#e9edf2"/>'
    for cx, c in ((270, "#f2b01e"), (335, "#d9480f"), (400, "#fffaf0")):
        b += f'<ellipse cx="{cx}" cy="128" rx="30" ry="18" fill="#aab3bf"/><ellipse cx="{cx}" cy="126" rx="25" ry="13" fill="{c}"/>'
    for i in range(3):
        b += f'<ellipse cx="{305+i*7}" cy="{175-i*5}" rx="55" ry="22" fill="#e3b46a" stroke="#b9853c" stroke-width="2"/>'
    for _ in range(14):
        b += f'<circle cx="{random.randint(285,350)}" cy="{random.randint(155,178)}" r="{random.randint(2,4)}" fill="#9c6426"/>'
    for _ in range(170):
        a, r = random.uniform(0, 6.28), random.random()**.5
        x, y = 430+math.cos(a)*48*r, 170+math.sin(a)*20*r
        b += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="5" ry="2" fill="#fff" stroke="#d6d3c4" stroke-width=".6" transform="rotate({random.randint(0,180)} {x:.0f} {y:.0f})"/>'
    b += '<circle cx="468" cy="140" r="13" fill="#e03131"/><circle cx="468" cy="140" r="8" fill="#ff8787"/><path d="M455 120 q22 -18 30 4 q-18 10 -30 -4Z" fill="#2b8a3e"/>'
    save("hero", 720, 230, b, grad("steel", "#f8f9fa", "#b6bfca"))

# ---- labelled plant (tamatar)
def plant():
    b = '<rect x="0" y="270" width="640" height="150" rx="12" fill="url(#soil)"/>'
    for _ in range(90):
        b += f'<circle cx="{random.randint(8,632)}" cy="{random.randint(280,412)}" r="{random.randint(1,4)}" fill="#5c3a1e" opacity=".6"/>'
    b += roots(320, 270, 130, 95, "#f0d9a8")
    b += '<path d="M320 272 C312 200 330 140 320 62" stroke="#3f8f29" stroke-width="11" fill="none" stroke-linecap="round"/>'
    b += '<g stroke="#3f8f29" stroke-width="5" fill="none"><path d="M319 215 Q290 205 265 190"/><path d="M320 180 Q355 170 380 150"/><path d="M322 125 Q290 112 270 92"/><path d="M322 105 Q350 90 375 85"/></g>'
    b += leaf(265,190,195,95,"#4caf3a") + leaf(270,92,215,85,"#5cbf45") + leaf(375,85,-15,85,"#4caf3a") + leaf(322,240,-10,80,"#5cbf45")
    for x, y, r in ((385,165,24),(362,188,18)):
        b += f'<path d="M380 150 L{x} {y-r}" stroke="#3f8f29" stroke-width="3"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#tom)"/><ellipse cx="{x-r*.35}" cy="{y-r*.35}" rx="{r*.22}" ry="{r*.14}" fill="#fff" opacity=".7"/><path d="M{x-11} {y-r+2} l11 -7 l11 7 l-11 2z" fill="#2f7d20"/>'
    for a in range(0, 360, 60):
        b += f'<ellipse cx="320" cy="36" rx="11" ry="21" fill="#ffd43b" stroke="#e8a100" transform="rotate({a} 320 56)"/>'
    b += '<circle cx="320" cy="56" r="11" fill="#e8590c"/>'
    for label, tx, ty, px, py in (("फूल",520,40,340,45),("पत्ता",90,70,215,60),("फल",540,170,410,166),("तना",90,245,313,240),("जड़",540,360,345,345)):
        b += f'<path d="M{tx} {ty-7} L{px} {py}" stroke="#222" stroke-width="2" stroke-dasharray="5 4"/><circle cx="{px}" cy="{py}" r="4" fill="#222"/><rect x="{tx-48}" y="{ty-30}" width="96" height="42" rx="21" fill="#fff" stroke="#1f7a3a" stroke-width="3"/>' + text(tx, ty, label, 22, "#1f7a3a")
    save("plant", 640, 420, b, grad("soil","#a8713f","#6f4522") + '<radialGradient id="tom" cx=".35" cy=".3"><stop offset="0" stop-color="#ff8a75"/><stop offset="1" stop-color="#c92a2a"/></radialGradient>')

# ---- edible parts
def ground(y): return f'<rect x="0" y="{y}" width="300" height="{200-y}" fill="#b98455"/><path d="M0 {y} H300" stroke="#7a4e2a" stroke-width="4"/>'
def tag(s, x=232, y=178): return f'<rect x="{x-55}" y="{y-22}" width="110" height="30" rx="15" fill="#fff" stroke="#c92a2a" stroke-width="2.5"/>' + text(x, y, s, 16, "#c92a2a")

def potato():
    b = ground(100) + '<g stroke="#3f8f29" stroke-width="5" fill="none"><path d="M140 102 V30 M140 80 L105 50 M140 65 L178 38"/></g>'
    b += leaf(140,32,-90,30,"#4caf3a")+leaf(105,50,200,45,"#5cbf45")+leaf(178,38,-25,45,"#4caf3a")+leaf(140,55,160,40,"#4caf3a")
    b += roots(140,102,60,45,"#f0d9a8")
    for x,y,rx,ry in ((80,148,34,23),(188,132,32,22),(130,175,28,18)):
        b += f'<path d="M140 108 Q{(140+x)/2} {y} {x} {y}" stroke="#e8d3a0" stroke-width="3" fill="none"/><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e0b266" stroke="#94692c" stroke-width="2"/>'
        b += "".join(f'<circle cx="{x+dx}" cy="{y+dy}" r="2.4" fill="#7c5420"/>' for dx,dy in ((-14,-4),(6,8),(14,-8)))
    save("potato",300,200, b + tag("तना खाते हैं"))

def radish():
    b = ground(92)
    for ang,L in ((-135,80),(-105,90),(-75,88),(-45,80)):
        b += leaf(140,90,ang,L,"#46a832")
    b += '<path d="M115 90 C110 120 128 165 140 195 C152 165 170 120 165 90 Q140 80 115 90Z" fill="url(#mooli)" stroke="#adb5bd" stroke-width="2"/>'
    b += '<g stroke="#9a8c78" stroke-width="1.5" fill="none"><path d="M120 120 q-14 4 -22 14 M160 130 q14 4 20 16 M128 155 q-12 6 -14 18 M119 105 h10 M145 140 h14"/></g>'
    save("radish",300,200, b + tag("पत्ता", 232, 45) + tag("जड़"), grad("mooli","#ffffff","#e9ecef"))

def gourd():
    b = '<path d="M10 40 C80 5 150 75 290 30" stroke="#3f8f29" stroke-width="7" fill="none"/>'
    b += leaf(60,30,150,55,"#4caf3a") + leaf(215,48,20,65,"#4caf3a") + leaf(100,36,-60,42,"#5cbf45")
    b += '<path d="M140 45 q14 6 10 22" stroke="#2f7d20" stroke-width="6" fill="none"/><path d="M150 65 C132 68 138 100 130 118 C105 140 108 190 150 192 C192 190 196 140 168 118 C158 100 168 68 150 65Z" fill="url(#lauki)" stroke="#5c940d" stroke-width="2"/><path d="M128 145 q-4 20 10 34" stroke="#fff" stroke-width="7" opacity=".5" fill="none" stroke-linecap="round"/>'
    b += "".join(f'<ellipse cx="245" cy="95" rx="8" ry="15" fill="#fff" stroke="#adb5bd" transform="rotate({a} 245 108)"/>' for a in range(0,360,72)) + '<circle cx="245" cy="108" r="6" fill="#ffd43b"/>'
    save("gourd",300,200, b + tag("फल", 235, 170), grad("lauki","#c0eb75","#82c91e"))

def spinach():
    b = ground(150) + roots(150,152,45,40,"#f0d9a8")
    for ang,L,c in ((-160,100,"#2b8a3e"),(-20,100,"#2b8a3e"),(-130,120,"#37b24d"),(-50,120,"#37b24d"),(-105,135,"#40c057"),(-75,135,"#2f9e44")):
        x2, y2 = 150+math.cos(math.radians(ang))*30, 152+math.sin(math.radians(ang))*30
        b += f'<path d="M150 152 L{x2} {y2}" stroke="#8ce99a" stroke-width="7"/>' + leaf(x2,y2,ang,L-20,c)
    save("spinach",300,200, b + tag("पत्ता"))

# ---- ankuran (4 avastha)
def germination(name, seed, edge, chickpea):
    b, labels = "", ("सूखा बीज","भीगा (फूला) बीज","अंकुर निकला","शिशु पौधा")
    for i, lab in enumerate(labels):
        x = 90 + i*180
        b += f'<rect x="{x-80}" y="10" width="160" height="200" rx="14" fill="{["#fff9db","#e7f5ff","#ebfbee","#f4fce3"][i]}"/>'
        k = (1, 1.28, 1.28, 1.1)[i]; y = (125,125,120,135)[i]
        if i == 3:
            b += f'<path d="M{x} 128 C{x-6} 100 {x+8} 80 {x} 52" stroke="#66a80f" stroke-width="6" fill="none"/>' + leaf(x,55,-150,52,"#51cf66") + leaf(x,55,-30,52,"#40c057")
            b += f'<path d="M{x-70} 158 H{x+70}" stroke="#8d6036" stroke-width="5"/>' + roots(x,145,50,34,"#c9a36b")
        if i == 2:
            b += f'<path d="M{x+18} {y+12} C{x+58} {y+22} {x+50} {y+62} {x+18} {y+68}" stroke="#adb5bd" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M{x+18} {y+12} C{x+58} {y+22} {x+50} {y+62} {x+18} {y+68}" stroke="#fff" stroke-width="7" fill="none" stroke-linecap="round"/>'
        if i == 1:
            b += "".join(f'<path d="M{x+dx} {dy} q-9 14 0 18 q9 -4 0 -18Z" fill="#4dabf7"/>' for dx,dy in ((-45,45),(0,30),(45,52)))
        if chickpea:
            b += f'<g transform="translate({x} {y}) scale({k})"><path d="M-26 0 C-28 -30 8 -34 20 -18 L34 -20 L27 -6 C36 22 -22 34 -26 0Z" fill="{seed}" stroke="{edge}" stroke-width="2.5"/><path d="M-12 -12 q14 -8 30 -4 M-14 8 q10 8 24 6" stroke="{edge}" fill="none"/></g>'
        else:
            b += f'<g transform="translate({x} {y}) scale({k})"><ellipse rx="31" ry="21" fill="{seed}" stroke="{edge}" stroke-width="2.5"/><path d="M-12 7 H12" stroke="#fff" stroke-width="4" stroke-linecap="round"/><ellipse cx="-11" cy="-8" rx="9" ry="4" fill="#fff" opacity=".4"/></g>'
        b += text(x, 238, lab, 17)
        if i < 3: b += text(x+90, 118, "➜", 24, "#e8590c")
    save(name, 720, 250, b)

def sprout():
    b = '<path d="M200 90 C330 70 390 150 330 190 C300 210 260 200 250 175" stroke="#adb5bd" stroke-width="22" fill="none" stroke-linecap="round"/><path d="M200 90 C330 70 390 150 330 190 C300 210 260 200 250 175" stroke="#fff" stroke-width="17" fill="none" stroke-linecap="round"/>'
    b += '<ellipse cx="190" cy="110" rx="75" ry="52" fill="#74b816" stroke="#426a0b" stroke-width="3"/><path d="M160 135 H215" stroke="#fff" stroke-width="7" stroke-linecap="round"/><ellipse cx="165" cy="88" rx="22" ry="10" fill="#fff" opacity=".35"/>'
    b += '<path d="M120 105 H75 M352 135 H470" stroke="#222" stroke-width="2" stroke-dasharray="5 4"/>' + text(45,112,"बीज",22) + text(545,142,"अंकुर (sprout)",22,"#c92a2a")
    save("sprout", 640, 225, b)

# ---- phool -> madhumakkhi -> chhatta -> shahad
def bee(x,y,s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="-4" cy="-26" rx="15" ry="24" fill="#d0ebff" stroke="#74c0fc" transform="rotate(-25 -4 -26)"/><ellipse cx="18" cy="-24" rx="13" ry="21" fill="#d0ebff" stroke="#74c0fc" transform="rotate(25 18 -24)"/>'
            '<ellipse rx="34" ry="23" fill="#fcc419" stroke="#343a40" stroke-width="2"/><path d="M-6 -22 Q-14 0 -6 22 M10 -22 Q4 0 10 22" stroke="#343a40" stroke-width="8" fill="none"/><circle cx="34" cy="-4" r="15" fill="#343a40"/><circle cx="39" cy="-7" r="4" fill="#fff"/>'
            '<path d="M38 -17 q6 -16 16 -14 M30 -18 q-2 -16 6 -20 M-34 0 l-10 2 M-10 22 l-6 10 M8 23 l2 11" stroke="#343a40" stroke-width="2.5" fill="none"/></g>')
def honey():
    b = '<path d="M85 180 V115" stroke="#3f8f29" stroke-width="7"/>' + leaf(85,160,-30,55,"#4caf3a")
    b += "".join(f'<ellipse cx="85" cy="70" rx="17" ry="32" fill="#f783ac" stroke="#d6336c" transform="rotate({a} 85 100)"/>' for a in range(0,360,45)) + '<circle cx="85" cy="100" r="19" fill="#ffd43b" stroke="#e8a100" stroke-width="3"/>'
    b += bee(235,100)
    for row,col in [(r,c) for r in range(4) for c in range(3)]:
        cx = 370 + col*40 + (row%2)*20; cy = 55 + row*34.6
        pts = " ".join(f"{cx+23*math.sin(math.radians(a)):.1f},{cy+23*math.cos(math.radians(a)):.1f}" for a in range(0,360,60))
        b += f'<polygon points="{pts}" fill="{"#fab005" if (row+col)%3 else "#ffe066"}" stroke="#a65d00" stroke-width="3"/>'
    b += '<rect x="580" y="55" width="92" height="22" rx="7" fill="#c92a2a"/><rect x="568" y="76" width="116" height="110" rx="24" fill="#fff4cc" stroke="#e8a100" stroke-width="3"/><path d="M572 105 q28 -12 56 0 t52 0 V165 q0 18 -20 18 H592 q-20 0 -20 -18Z" fill="#f59f00"/><rect x="592" y="120" width="68" height="34" rx="8" fill="#fff"/>' + text(626,144,"शहद",19,"#a65d00")
    for x in (150, 305, 530): b += text(x, 112, "➜", 30, "#e8590c")
    for x,s in ((85,"फूल का मकरंद"),(235,"मधुमक्खी"),(420,"छत्ता"),(626,"शहद")): b += text(x, 215, s, 18)
    save("honey", 700, 230, b)

hero(); plant(); potato(); radish(); gourd(); spinach()
germination("moong","#74b816","#426a0b",False); germination("chana","#c98a4b","#7a4a1c",True)
sprout(); honey()
