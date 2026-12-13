"""Reusable icon library (assets/icons/*.svg). Koi emoji nahi: har icon SVG drawing hai. Naya icon yahin add karein."""
import math, random, re
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets" / "icons"; OUT.mkdir(parents=True, exist_ok=True)
random.seed(7)

def save(name, body):
    for i in set(re.findall(r'id="([^"]+)"', body)):  # har file mein unique gradient id
        body = body.replace(f'id="{i}"', f'id="{name}-{i}"').replace(f"url(#{i})", f"url(#{name}-{i})")
    (OUT / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120">{body}</svg>', encoding="utf-8")
def G(i, a, b):  # soft 3D gradient, returns def
    return f'<radialGradient id="{i}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'
def E(x, y, rx, ry, f, r=0, s="none", w=1.5):
    return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx}" ry="{ry}" fill="{f}" stroke="{s}" stroke-width="{w}" transform="rotate({r:.0f} {x:.1f} {y:.1f})"/>'
def P(d, f="none", s="none", w=2):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
def eye(x, y, r=4.5): return E(x, y, r, r*1.15, "#1b1b1b") + E(x-1.3, y-1.8, 1.5, 1.5, "#fff")
def both(fn): return fn(1) + f'<g transform="translate(120 0) scale(-1 1)">{fn(-1)}</g>'  # mirror
SHADOW = E(60, 112, 42, 5, "#00000018")

# ---- khana
def vegetables():
    b = SHADOW + P("M62 55 C58 35 68 20 80 16 M70 40 q16 -10 26 -4", s="#37b24d", w=5)
    b += P("M22 30 C40 20 56 44 66 98 C50 90 18 54 22 30Z", "url(#car)", "#c25700") + P("M28 46 l12 -4 M36 62 l11 -4 M46 76 l9 -3", s="#b35200")
    b += P("M24 30 q-10 -16 2 -22 q4 10 4 18 q8 -18 18 -14 q-4 14 -18 20", "#40c057")
    b += E(84, 80, 27, 25, "url(#tm)") + P("M72 58 l12 6 l12 -7 l-5 11 l-15 1z", "#2b8a3e") + E(74, 70, 6, 4, "#ffffff99", -30)
    b += E(48, 92, 15, 34, "url(#bg)", 68) + P("M76 82 q10 -8 14 -2 q-2 10 -14 8", "#2f9e44")
    save("vegetables", G("car","#ffc078","#e8590c") + G("tm","#ff8787","#c92a2a") + G("bg","#b197fc","#5f3dc4") + b)

def salt():
    b = SHADOW + P("M38 38 H82 L90 104 Q90 110 82 110 H38 Q30 110 30 104Z", "url(#gl)", "#6c8fb0", 2.5)
    b += P("M34 68 Q60 58 86 68 L88 104 Q60 112 32 104Z", "#fff") + "".join(E(random.uniform(38,82), random.uniform(72,103), 1.6, 1.6, "#ced4da") for _ in range(40))
    b += P("M36 38 Q36 14 60 14 Q84 14 84 38Z", "url(#mt)", "#6c757d") + "".join(E(x, y, 2.2, 2.2, "#495057") for x, y in ((50,24),(60,21),(70,24),(55,31),(65,31)))
    b += P("M40 46 L37 96", s="#ffffffcc", w=4)
    save("salt", G("gl","#ffffff","#cfe3f5") + G("mt","#f1f3f5","#868e96") + b)

def bowl(c1, c2): return P("M14 62 Q20 106 60 108 Q100 106 106 62Z", "url(#bw)", c2, 2.5) + E(60, 62, 46, 14, c1, 0, c2, 2.5)
def heap(colors, n, rx, ry, spread=36, top=30, edge="none"):
    s = ""
    for _ in range(n):
        u = random.uniform(-1, 1); x = 60 + u*spread
        y = random.uniform(62 - top*(1-u*u), 66)
        s += E(x, y, rx, ry, random.choice(colors), random.uniform(0,180), edge, .7)
    return s

def spice():
    b = SHADOW + bowl("#8d5524","#5c3310") + P("M22 62 Q40 24 60 22 Q82 26 98 62 Q60 74 22 62Z", "url(#mir)")
    b += heap(["#ff6b4a","#a61e1e"], 60, 1.5, 1.5, 28, 30)
    b += P("M62 34 C80 30 98 22 108 6 C106 30 88 46 66 42Z", "url(#mir)", "#8a1c1c") + P("M62 34 q-8 0 -10 -8", s="#2b8a3e", w=4)
    save("spice", G("bw","#d9a066","#8d5524") + G("mir","#ff6b4a","#b02a1a") + b)

def bottle(name, oil1, oil2, sunflower):
    b = SHADOW + P("M50 30 V18 H70 V30 Q88 40 88 58 V104 Q88 110 80 110 H40 Q32 110 32 104 V58 Q32 40 50 30Z", "url(#oil)", "#b07a00", 2.5)
    b += P("M48 8 H72 V20 H48Z", "#2f9e44" if sunflower else "#e03131") + P("M40 56 V100", s="#ffffff99", w=5)
    b += P("M36 66 H84 V94 H36Z", "#fff8e1", "#d9a400")
    if sunflower: b += "".join(E(60, 70, 4, 9, "#fcc419", a) .replace(f"rotate({a} 60.0 70.0)", f"rotate({a} 60 80)") for a in range(0,360,36)) + E(60,80,7,7,"#7c4a03")
    else: b += P("M60 69 C68 80 69 90 60 90 C51 90 52 80 60 69Z", "url(#oil)", "#b07a00")
    save(name, G("oil",oil1,oil2) + b)

def water():
    b = SHADOW + P("M30 22 H90 L82 106 Q81 110 74 110 H46 Q39 110 38 106Z", "#e7f5ff", "#4a90c2", 2.5)
    b += P("M34 52 Q48 44 60 52 T86 52 L81 103 Q60 110 39 103Z", "url(#wt)") + E(60, 22, 30, 6, "none", 0, "#4a90c2", 2.5)
    b += P("M41 34 L47 96", s="#ffffffdd", w=4) + "".join(E(x, y, r, r, "#ffffff88") for x, y, r in ((68,70,4),(58,86,3),(72,92,2)))
    save("water", G("wt","#a5d8ff","#228be6") + b)

def wheat():
    b = SHADOW
    for x, a in ((40,-16),(60,0),(80,16)):
        g = P("M60 112 Q58 80 60 40", s="#c49a28", w=3.5)
        for k in range(5):
            y = 26 + k*11
            for s in (-1, 1):
                g += E(60+s*7, y+4, 5.5, 11, "url(#wh)", s*28, "#a9791a", 1) + P(f"M{60+s*10} {y-4} l{s*7} -16", s="#c49a28", w=1)
        g += E(60, 18, 5, 11, "url(#wh)", 0, "#a9791a", 1)
        b += f'<g transform="rotate({a} 60 112)">{g}</g>'
    b += P("M48 92 Q60 98 72 92 L71 100 Q60 105 49 100Z", "#c92a2a")
    save("wheat", G("wh","#ffe58f","#dca11d") + b)

def dal():
    b = SHADOW + bowl("#c25700","#8a3d00") + heap(["#f8a01b","#ffc53d","#f08c00","#ffd666"], 190, 5.5, 4.5, 37, 34, "#b86500")
    save("dal", G("bw","#ff922b","#c25700") + b)

def rice():
    b = SHADOW + bowl("#1864ab","#0b4a85") + P("M18 62 Q32 26 60 24 Q90 27 102 62 Q60 76 18 62Z", "#fffdf5", "#d8d3bd") + heap(["#ffffff","#fdf8e4"], 170, 4.8, 1.9, 36, 33, "#cbc5a8")
    b += P("M30 90 Q60 100 90 90", s="#a5d8ff", w=4)
    save("rice", G("bw","#74c0fc","#1864ab") + b)

def maize():
    ear = E(60, 56, 22, 48, "url(#mz)", 0, "#d99a00", 2)
    for r in range(11):
        y = 17 + r*7.8; half = 20*math.sqrt(max(0, 1-((y-56)/48)**2))
        for c in range(-2, 3):
            x = 60 + c*8.2
            if abs(x-60) <= half: ear += E(x, y, 3.9, 3.7, "url(#kr)", 0, "#d18f00", .8)
    leaves = P("M60 112 C24 104 24 66 34 40 C40 74 50 86 62 100Z", "url(#lf)", "#2b7a2b") + P("M60 112 C96 104 96 66 86 40 C80 74 70 86 58 100Z", "url(#lf)", "#2b7a2b")
    save("maize", G("mz","#ffe066","#f59f00") + G("kr","#fff3a3","#fcc419") + G("lf","#a9e34b","#37862b") + SHADOW + f'<g transform="rotate(14 60 60)">{ear}{leaves}</g>')

def egg():
    b = SHADOW + E(42, 66, 27, 38, "url(#eg)", -8, "#b98a5a", 2) + E(34, 50, 7, 11, "#ffffff66", 25)
    b += P("M60 92 C56 70 78 70 86 66 C106 62 118 84 108 98 C100 112 82 104 74 108 C60 112 58 104 60 92Z", "#fff", "#ced4da", 2) + E(86, 88, 14, 12, "url(#yk)") + E(81, 83, 4, 3, "#ffffffaa")
    save("egg", G("eg","#ffe8cc","#d9a066") + G("yk","#ffd43b","#f08c00") + b)

def meat():
    b = SHADOW + P("M72 62 L98 92", s="#e9dcc0", w=14) + E(102, 90, 8, 8, "#f8f0dc", 0, "#c9b993") + E(95, 100, 8, 8, "#f8f0dc", 0, "#c9b993")
    b += P("M22 30 C36 8 70 12 82 34 C94 56 84 78 72 78 C56 78 52 68 36 64 C14 58 10 46 22 30Z", "url(#mtm)", "#7a3014", 2.5) + P("M28 34 C38 22 56 20 66 28", s="#ffc9a3", w=6) + P("M40 50 q12 8 28 6 M50 62 q8 4 16 2", s="#7a3014", w=2)
    save("meat", G("mtm","#f08c5a","#a03d18") + b)

def milk():
    b = SHADOW + P("M32 18 H88 L80 106 Q79 110 72 110 H48 Q41 110 40 106Z", "#e7f5ff", "#4a90c2", 2.5)
    b += P("M35 32 H85 L79 104 Q60 111 41 104Z", "url(#mk)") + E(60, 32, 25, 6, "#fff", 0, "#ced4da") + E(60, 18, 28, 6, "none", 0, "#4a90c2", 2.5) + P("M43 40 L49 96", s="#d0ebff", w=4)
    save("milk", G("mk","#ffffff","#e3e8ee") + b)

def curd():
    b = SHADOW + P("M16 54 Q18 108 60 110 Q102 108 104 54Z", "url(#pot)", "#7a2e0e", 2.5) + E(60, 54, 44, 14, "#8f3d18", 0, "#7a2e0e", 2.5) + E(60, 55, 38, 10, "#fffdf2")
    b += P("M40 55 Q50 44 62 52 Q74 58 80 50", s="#e9e4cf", w=4) + P("M22 72 Q60 86 98 72", s="#ffe8cc", w=3) + "".join(E(x, y, 2.5, 2.5, "#ffe8cc") for x, y in ((34,90),(47,94),(60,95),(73,94),(86,90)))
    b += P("M72 52 L104 14", s="#adb5bd", w=6) + E(72, 52, 9, 6, "#ced4da", -48)
    save("curd", G("pot","#e8804a","#9c3d12") + b)

def fish():
    b = SHADOW + P("M82 60 L114 32 Q104 60 114 88Z", "url(#fs2)", "#0b5c8c") + P("M44 36 Q62 12 78 36Z", "url(#fs2)", "#0b5c8c") + P("M48 82 Q60 102 72 82Z", "url(#fs2)", "#0b5c8c")
    b += P("M8 60 C24 26 68 28 90 60 C68 92 24 94 8 60Z", "url(#fs)", "#0b5c8c", 2.5)
    for x in (48, 60, 72):
        for y in (48, 60, 72): b += P(f"M{x} {y-6} q9 6 0 12", s="#ffffff99", w=1.8)
    b += P("M36 42 Q46 60 36 78", s="#0b5c8c") + E(24, 52, 6, 6, "#fff") + eye(24, 52, 3.5) + P("M9 62 q7 3 12 0", s="#0b5c8c")
    save("fish", G("fs","#a5e3ff","#1c7ed6") + G("fs2","#74c0fc","#1864ab") + b)

def paneer():
    b = SHADOW
    for x, y in ((12,62),(58,66),(34,30)):
        b += f'<g transform="translate({x} {y})">' + P("M0 12 L24 0 L50 10 L26 22Z", "#fffdf0", "#c9bd8a") + P("M0 12 L26 22 V46 L0 36Z", "#f8efc8", "#c9bd8a") + P("M26 22 L50 10 V34 L26 46Z", "#eadc9f", "#c9bd8a")
        b += "".join(E(a, c, 1.6, 1.2, "#d9ca88") for a, c in ((8,24),(17,34),(36,30),(42,22),(24,10))) + "</g>"
    save("paneer", b)

# ---- jantu (chehre)
def cow():
    b = SHADOW + both(lambda s: P("M42 30 C30 24 26 12 32 6 C34 16 42 20 50 24Z", "url(#hn)", "#a08050") + E(22, 42, 18, 9, "#fdfbf7", 22, "#495057") + E(23, 43, 10, 4, "#f7b2b2", 22))
    b += P("M32 40 C34 20 86 20 88 40 C90 64 80 74 80 88 H40 C40 74 30 64 32 40Z", "#fdfbf7", "#495057", 2.5) + P("M34 34 C42 24 56 28 52 42 C50 54 36 58 33 46Z", "#343a40") + P("M80 62 q8 -2 6 8 q-6 6 -10 0z", "#343a40")
    b += eye(45, 48) + eye(75, 48) + E(60, 90, 31, 21, "url(#mz)", 0, "#b05a6a", 2) + E(49, 88, 4.5, 6, "#8a3b4b") + E(71, 88, 4.5, 6, "#8a3b4b") + P("M48 101 q12 7 24 0", s="#8a3b4b")
    save("cow", G("hn","#fff3bf","#c9a35b") + G("mz","#ffd6dd","#e8919f") + b)

def deer():
    ant = lambda s: P("M48 36 C40 26 34 18 34 4 M41 24 L24 18 M36 14 L24 4", s="#8a5a2b", w=5) + E(24, 46, 19, 9, "url(#dr)", 28, "#7a4a1c") + E(25, 47, 11, 4, "#f8d7b0", 28)
    b = SHADOW + both(ant) + P("M36 46 C38 26 82 26 84 46 C86 66 74 82 70 100 C66 112 54 112 50 100 C46 82 34 66 36 46Z", "url(#dr)", "#7a4a1c", 2.5)
    b += P("M50 72 C54 66 66 66 70 72 C72 90 68 108 60 108 C52 108 48 90 50 72Z", "#fbe9d0") + E(60, 100, 9, 6.5, "#2b1b10") + eye(46, 56, 5) + eye(74, 56, 5)
    b += "".join(E(x, y, 2.6, 2.6, "#fff4e0") for x, y in ((54,38),(66,38),(60,45)))
    save("deer", G("dr","#e0a15e","#a5682a") + b)

def buffalo():
    b = SHADOW + both(lambda s: P("M42 34 C22 36 6 28 6 8 C16 20 30 20 48 24Z", "url(#hn)", "#343a40", 2) + P("M16 22 l5 5 M26 24 l3 6", s="#343a40", w=1.5) + E(22, 52, 17, 8, "url(#bf)", 14, "#16191d") + E(23, 52, 9, 3.5, "#8d6e73", 14))
    b += P("M32 38 C36 20 84 20 88 38 C90 62 80 74 80 90 H40 C40 74 30 62 32 38Z", "url(#bf)", "#16191d", 2.5) + eye(45, 50) + eye(75, 50) + E(45, 50, 8, 8, "none", 0, "#868e96", 1.2) + E(75, 50, 8, 8, "none", 0, "#868e96", 1.2)
    b += E(60, 92, 30, 19, "url(#bm)", 0, "#16191d", 2) + E(49, 90, 4.5, 6, "#111") + E(71, 90, 4.5, 6, "#111") + P("M48 102 q12 6 24 0", s="#212529") + P("M54 26 q4 -10 6 0 q4 -10 7 1", s="#212529", w=2.5)
    save("buffalo", G("bf","#6c737c","#2b2f35") + G("bm","#adb5bd","#6c757d") + G("hn","#dee2e6","#6c757d") + b)

def rabbit():
    b = SHADOW + both(lambda s: E(44, 32, 11, 30, "url(#rb)", -12, "#8d8478", 2) + E(44, 34, 5, 21, "#f8b4c0", -12))
    b += E(60, 74, 36, 33, "url(#rb)", 0, "#8d8478", 2.5) + eye(46, 68, 5.5) + eye(74, 68, 5.5) + E(46, 90, 16, 12, "#fff") + E(74, 90, 16, 12, "#fff")
    b += P("M54 80 Q60 76 66 80 Q62 87 60 87 Q58 87 54 80Z", "#f06595") + P("M60 87 V93 M60 93 q-6 5 -10 0 M60 93 q6 5 10 0", s="#6b5d52") + P("M55 96 h10 v8 h-10z M60 96 v8", "#fff", "#adb5bd", 1)
    b += both(lambda s: P("M38 86 L12 82 M38 92 L12 96", s="#8d8478", w=1.3))
    save("rabbit", G("rb","#ffffff","#cfc6b8") + b)

def lion():
    b = SHADOW
    for r, c, n, off in ((48,"#8a4b0f",18,0), (41,"#b86a14",16,11)):
        for i in range(n):
            a = math.radians(off + i*360/n); x, y = 60+math.cos(a)*r*.82, 60+math.sin(a)*r*.82
            b += E(x, y, 16, 9, c, math.degrees(a))
    b += E(60, 60, 38, 38, "#a85d10") + both(lambda s: E(36, 32, 10, 10, "url(#ln)", 0, "#8a4b0f", 2) + E(36, 33, 5, 5, "#8a4b0f"))
    b += E(60, 63, 30, 33, "url(#ln)") + eye(48, 55) + eye(72, 55) + P("M40 46 l14 3 M80 46 l-14 3", s="#8a4b0f", w=3)
    b += E(52, 78, 11, 9, "#fff1cc") + E(68, 78, 11, 9, "#fff1cc") + P("M52 68 H68 L60 76Z", "#4a2506") + P("M60 76 V82 M60 82 q-6 6 -12 1 M60 82 q6 6 12 1", s="#4a2506") + E(60, 91, 8, 5, "#fff1cc")
    b += both(lambda s: "".join(E(x, y, .9, .9, "#4a2506") for x, y in ((47,76),(50,80),(45,81))))
    save("lion", G("ln","#ffd975","#e8a027") + b)

def tiger():
    b = SHADOW + both(lambda s: E(28, 28, 14, 14, "url(#tg)", 0, "#1b1b1b", 2) + E(29, 29, 7, 7, "#fff0e0"))
    b += P("M60 18 C92 18 106 40 104 62 L112 76 L98 76 C92 100 76 110 60 110 C44 110 28 100 22 76 L8 76 L16 62 C14 40 28 18 60 18Z", "url(#tg)", "#8a3b00", 2.5)
    b += both(lambda s: P("M18 56 L36 60 L18 64Z M17 70 L34 76 L22 80Z M28 36 L44 46 L26 44Z M38 90 L46 90 L34 96Z", "#1b1b1b"))
    b += P("M56 20 L60 40 L64 20Z M45 24 L52 36 L51 22Z M75 24 L68 36 L69 22Z", "#1b1b1b") + both(lambda s: E(46, 60, 11, 9, "#fff6ea"))
    b += eye(46, 60, 5) + eye(74, 60, 5) + E(49, 87, 15, 12, "#fff6ea") + E(71, 87, 15, 12, "#fff6ea") + E(60, 101, 11, 7, "#fff6ea") + P("M51 74 H69 L60 84Z", "#e0607a", "#1b1b1b", 1.5) + P("M60 84 V91 M60 91 q-7 7 -13 1 M60 91 q7 7 13 1", s="#1b1b1b")
    b += both(lambda s: P("M42 87 L18 90 M42 92 L22 100", s="#495057", w=1))
    save("tiger", G("tg","#ffb14a","#e8630c") + b)

def human():
    b = SHADOW + P("M22 114 Q26 82 60 82 Q94 82 98 114Z", "url(#sh)", "#1558b0") + P("M50 72 H70 V86 Q60 94 50 86Z", "#d99a6c")
    b += E(27, 52, 6, 9, "#e8ad7c") + E(93, 52, 6, 9, "#e8ad7c") + E(60, 50, 32, 34, "url(#sk)")
    b += P("M27 50 C18 14 52 4 72 12 C92 14 100 30 93 52 C90 38 84 32 76 28 C62 40 42 36 32 38 C30 42 28 46 27 50Z", "#2b1b12")
    b += eye(48, 52, 4) + eye(72, 52, 4) + P("M41 43 q7 -4 13 0 M66 43 q7 -4 13 0", s="#3b2416", w=2.5) + P("M60 56 q-4 9 2 9", s="#b97a4e") + P("M49 71 q11 10 22 0", s="#9c3d2e", w=3) + E(41, 64, 5, 3, "#f0876d88") + E(79, 64, 5, 3, "#f0876d88")
    save("human", G("sk","#ffd9b3","#dd9a68") + G("sh","#74c0fc","#1971c2") + b)

def crow():
    b = SHADOW + P("M48 90 L44 110 M44 110 l-9 2 M44 110 l8 3 M68 90 L70 110 M70 110 l-8 3 M70 110 l9 2", s="#495057", w=3.5)
    b += P("M78 66 L116 92 L104 96 L110 104 L70 86Z", "#15181c") + P("M24 40 C24 20 52 14 60 36 C86 42 96 66 92 82 C76 98 44 96 34 76 C28 64 28 54 24 40Z", "url(#cr)", "#0b0d10")
    b += P("M32 52 Q46 62 56 48 Q50 70 34 66Z", "#6c737c") + P("M50 56 C74 52 92 66 100 88 C80 86 58 80 50 56Z", "#23272e", "#5c6370", 1.5) + P("M62 66 Q76 72 86 82 M58 72 Q68 78 76 82", s="#5c6370", w=1.5)
    b += P("M27 30 L4 40 L27 45Z", "#3d434b", "#0b0d10") + P("M8 40 L27 39", s="#0b0d10", w=1) + E(38, 33, 5, 5, "#fff") + eye(38, 33, 3)
    save("crow", G("cr","#59616c","#15181c") + b)

vegetables(); salt(); spice(); bottle("oil","#ffe680","#f0a500",False); bottle("vegoil","#fff0a0","#e8a800",True); water()
wheat(); dal(); rice(); maize(); egg(); meat(); milk(); curd(); fish(); paneer()
cow(); deer(); buffalo(); rabbit(); lion(); tiger(); human(); crow()
