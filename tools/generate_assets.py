"""Light-theme (green & white) SVG assets for the Madush4 profile README."""
import base64, textwrap, html, os, sys, glob

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(os.path.join(OUT, "*.svg")):
    os.remove(f)
FACE = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "face_portrait.jpg"), "rb").read()).decode()

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Inter, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SF Mono', Consolas, 'Liberation Mono', 'Courier New', monospace"

T = dict(bg="#FFFFFF", panel="#F7FBF8", border="#DCEBE1", line="#E7F1EA", ink="#0B1F15", body="#33443A",
         muted="#62756A", green="#16A34A", deep="#166534", mint="#DCFCE7", mint2="#F0FDF4", track="#E5EFE8",
         dot="#C4E3CF")

def esc(s): return html.escape(s, quote=True)
def W_(s, size, k=0.53): return len(s) * size * k
def write(name, svg):
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)

SHADOW = f'''<filter id="sh" x="-20%" y="-30%" width="140%" height="170%">
  <feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#14532D" flood-opacity="0.10"/>
</filter>'''

def svg(w, h, label, body, extra_defs="", style=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(label)}">
<defs>{SHADOW}{extra_defs}</defs>
<style>{style}</style>
{body}
</svg>'''

def panel(x, y, w, h, r=22, fill=None, shadow=True):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or T["bg"]}" stroke="{T["border"]}" stroke-width="1.5"'
            + (' filter="url(#sh)"' if shadow else '') + '/>')

# ═════════════════════════════ HERO ═════════════════════════════
def hero():
    W, H = 1200, 470
    cx, cy, r = 940, 228, 124
    px, py, pw, ph = 818, 86, 244, 284
    chip_specs = [("React", 1070, 104, 0.0), ("FastAPI", 1056, 214, 0.8), ("PyTorch", 680, 150, 1.6), ("ESP32", 1070, 318, 2.4)]
    chips = ""
    for i, (lbl, x, y, d) in enumerate(chip_specs):
        w = W_(lbl, 16, 0.6) + 46
        chips += (f'<g class="float" style="animation-delay:{d}s"><g transform="translate({x},{y})">'
                  f'<rect width="{w:.0f}" height="40" rx="20" fill="{T["bg"]}" stroke="{T["border"]}" stroke-width="1.5" filter="url(#sh)"/>'
                  f'<circle cx="20" cy="20" r="5" fill="{T["green"]}"/>'
                  f'<text x="33" y="25.5" font-family="{MONO}" font-size="16" font-weight="600" fill="{T["ink"]}">{esc(lbl)}</text></g></g>')
    roles = ""
    x = 64
    for lbl, primary in [("Full-Stack", True), ("AI/ML Learner", False), ("IoT", False)]:
        w = W_(lbl, 17, 0.56) + 40
        fill, tc, sc = (T["green"], "#FFFFFF", T["green"]) if primary else (T["mint2"], T["deep"], "#BBE5C8")
        roles += (f'<rect x="{x}" y="314" width="{w:.0f}" height="38" rx="10" fill="{fill}" stroke="{sc}" stroke-width="1.5"/>'
                  f'<text x="{x + w/2:.0f}" y="339" text-anchor="middle" font-family="{SANS}" font-size="17" font-weight="700" fill="{tc}">{esc(lbl)}</text>')
        x += w + 10
    defs = f'''<radialGradient id="blobA" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#BBF7D0" stop-opacity=".75"/><stop offset="1" stop-color="#BBF7D0" stop-opacity="0"/></radialGradient>
<radialGradient id="blobB" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#DCFCE7" stop-opacity=".9"/><stop offset="1" stop-color="#DCFCE7" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="{T['dot']}"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".45" stop-color="#fff" stop-opacity=".9"/></linearGradient>
<mask id="dm"><rect x="520" width="680" height="{H}" fill="url(#fade)"/></mask>
<clipPath id="card"><rect x="10" y="6" width="{W-20}" height="{H-22}" rx="28"/></clipPath>
<clipPath id="face"><rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="24"/></clipPath>
<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4ADE80" stop-opacity="0"/><stop offset="1" stop-color="#4ADE80" stop-opacity=".45"/></linearGradient>
<pattern id="dots2" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="{T['green']}" fill-opacity=".35"/></pattern>
<filter id="sh2" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#14532D" flood-opacity="0.18"/></filter>'''
    style = f'''.scan {{ animation: sc 4.5s cubic-bezier(.45,0,.55,1) infinite; }}
.blink {{ animation: bl 1.1s steps(1) infinite; }}
.tilt {{ transform-origin: {cx}px {cy}px; animation: tl 7s ease-in-out infinite; }}
.float {{ animation: fl 5s ease-in-out infinite; }}
.pulse {{ animation: pu 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }}
.tw {{ animation: tw 3.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
@keyframes sc {{ 0% {{ transform: translateY(-40px); opacity: 0; }} 10% {{ opacity: 1; }} 90% {{ opacity: 1; }} 100% {{ transform: translateY({ph}px); opacity: 0; }} }}
@keyframes bl {{ 50% {{ opacity: 0; }} }}
@keyframes tl {{ 0%,100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(2.5deg); }} }}
@keyframes fl {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
@keyframes pu {{ 0% {{ opacity: .7; transform: scale(1); }} 100% {{ opacity: 0; transform: scale(2.6); }} }}
@keyframes tw {{ 0%,100% {{ opacity: .35; transform: scale(.8); }} 50% {{ opacity: 1; transform: scale(1.1); }} }}'''
    body = f'''<rect x="10" y="6" width="{W-20}" height="{H-22}" rx="28" fill="{T['bg']}" filter="url(#sh)"/>
<g clip-path="url(#card)">
  <circle cx="{cx}" cy="{cy}" r="330" fill="url(#blobA)"/>
  <circle cx="90" cy="460" r="260" fill="url(#blobB)"/>
  <rect x="520" width="680" height="{H}" fill="url(#dots)" mask="url(#dm)"/>
</g>
<rect x="10" y="6" width="{W-20}" height="{H-22}" rx="28" fill="none" stroke="{T['border']}" stroke-width="1.5"/>

<text x="64" y="84" font-family="{MONO}" font-size="20" fill="{T['muted']}"><tspan fill="{T['green']}">~/</tspan>Madush4</text>
<g transform="translate(200,60)">
  <rect width="270" height="34" rx="17" fill="{T['mint']}" stroke="#86EFAC" stroke-width="1"/>
  <circle class="pulse" cx="20" cy="17" r="5" fill="{T['green']}"/><circle cx="20" cy="17" r="5" fill="{T['green']}"/>
  <text x="34" y="22.5" font-family="{SANS}" font-size="15" font-weight="700" fill="{T['deep']}">Currently exploring AI/ML</text>
</g>
<text x="58" y="186" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-3" fill="{T['ink']}">Madusha</text>
<text x="58" y="282" font-family="{SANS}" font-size="96" font-weight="800" letter-spacing="-3" fill="{T['green']}">Damith<tspan fill="{T['ink']}">.</tspan></text>
{roles}
<text x="64" y="404" font-family="{SANS}" font-size="21" fill="{T['body']}">From sensors to servers to smart systems —</text>
<text x="64" y="432" font-family="{SANS}" font-size="21" fill="{T['body']}">I build the <tspan font-weight="700" fill="{T['ink']}">whole stack</tspan>.</text>

<!-- layered portrait card -->
<g transform="rotate(7 {cx} {cy})"><g class="tilt"><rect x="{px+16}" y="{py+12}" width="{pw}" height="{ph}" rx="28" fill="{T['green']}"/></g></g>
<g transform="rotate(-8 {cx} {cy})"><rect x="{px-22}" y="{py+4}" width="{pw}" height="{ph}" rx="28" fill="#C7F5D6" stroke="#86EFAC" stroke-width="1.5"/>
<rect x="{px-22}" y="{py+4}" width="{pw}" height="{ph}" rx="28" fill="url(#dots2)"/></g>
<rect x="{px-8}" y="{py-8}" width="{pw+16}" height="{ph+16}" rx="30" fill="{T['bg']}" filter="url(#sh2)"/>
<image x="{px}" y="{py}" width="{pw}" height="{ph}" clip-path="url(#face)" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{FACE}" xlink:href="data:image/jpeg;base64,{FACE}"/>
<g clip-path="url(#face)"><rect class="scan" x="{px}" y="{py-1}" width="{pw}" height="2" fill="#4ADE80" fill-opacity=".55"/></g>
<g fill="none" stroke="{T['green']}" stroke-width="4" stroke-linecap="round">
  <path d="M{px-26} {py+14} V{py-26} H{px+14}"/>
  <path d="M{px+pw-14} {py-26} H{px+pw+26} V{py+14}"/>
  <path d="M{px+pw+26} {py+ph-14} V{py+ph+26} H{px+pw-14}"/>
  <path d="M{px+14} {py+ph+26} H{px-26} V{py+ph-14}"/>
</g>
<g transform="translate({px+pw-86},{py+16})">
  <rect width="72" height="26" rx="13" fill="#0B1F15" fill-opacity=".78"/>
  <circle cx="15" cy="13" r="4.5" fill="#4ADE80"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>
  <text x="26" y="18" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1" fill="#fff">LIVE</text>
</g>
<!-- terminal card -->
<g transform="translate(676,296)" filter="url(#sh)">
  <rect width="250" height="98" rx="14" fill="#0B1F15"/>
  <circle cx="18" cy="17" r="4" fill="#4ADE80"/><circle cx="31" cy="17" r="4" fill="#33443A"/><circle cx="44" cy="17" r="4" fill="#33443A"/>
  <text x="18" y="52" font-family="{MONO}" font-size="15" fill="#4ADE80">$ <tspan fill="#ECFDF3">whoami</tspan></text>
  <text x="18" y="78" font-family="{MONO}" font-size="14" fill="#A7F3D0">full-stack · iot · ai/ml<tspan class="blink" fill="#4ADE80">▍</tspan></text>
</g>
<g fill="{T['green']}">
  <path class="tw" d="M1140 48 l5 14 14 5 -14 5 -5 14 -5 -14 -14 -5 14 -5z"/>
  <path class="tw" style="animation-delay:1.2s" d="M660 92 l4 10 10 4 -10 4 -4 10 -4 -10 -10 -4 10 -4z"/>
  <circle class="tw" style="animation-delay:2s" cx="1160" cy="330" r="4"/>
</g>
{chips}'''
    return svg(W, H, "Madusha Damith — Full-Stack, AI/ML Learner, IoT.", body, defs, style)

# ═════════════════════════ SECTION HEADERS ═════════════════════════
def header(num, title, sub):
    W, H = 1200, 104
    tw = W_(title, 30, 0.56)
    sw = len(sub) * (14 * 0.6 + 1.5)
    return svg(W, H, f"{num} {title}", f'''{panel(10, 12, W-20, 76, r=20)}
<rect x="10" y="12" width="7" height="76" rx="3.5" fill="{T['green']}" clip-path="url(#hc)"/>
<rect x="34" y="28" width="44" height="44" rx="12" fill="{T['mint']}"/>
<text x="56" y="56" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{T['deep']}">{num}</text>
<text x="96" y="61" font-family="{SANS}" font-size="30" font-weight="800" letter-spacing="-0.5" fill="{T['ink']}">{esc(title)}</text>
<line x1="{96+tw+24:.0f}" y1="50" x2="{W-34-sw-46:.0f}" y2="50" stroke="{T['border']}" stroke-width="1.5" stroke-dasharray="3 6"/>
<rect x="{W-34-sw-28:.0f}" y="36" width="{sw+28:.0f}" height="28" rx="14" fill="{T['mint2']}" stroke="#CBEBD5" stroke-width="1.2"/>
<text x="{W-34-14:.0f}" y="55" text-anchor="end" font-family="{MONO}" font-size="14" letter-spacing="1.5" fill="{T['deep']}">{esc(sub.upper())}</text>''', extra_defs='<clipPath id="hc"><rect x="10" y="12" width="1180" height="76" rx="20"/></clipPath>')

HEADERS = [("01", "At a glance", "who I am"), ("02", "Selected work", "things I've built"),
           ("03", "Tech stack", "what I build with"), ("04", "Skills", "levels & learning"),
           ("05", "Journey", "where I'm heading"), ("06", "GitHub activity", "live stats")]

# ═════════════════════════════ ICONS ═════════════════════════════
def icon(kind, c):
    s = f'fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"'
    return {
        "cap": f'<path {s} d="M-14 -3 L0 -10 L14 -3 L0 4 Z M-8 0 V7 C-4 11 4 11 8 7 V0 M14 -3 V6"/>',
        "code": f'<path {s} d="M-6 -8 L-13 0 L-6 8 M6 -8 L13 0 L6 8 M3 -11 L-3 11"/>',
        "team": f'<circle {s} cx="-5" cy="-5" r="4.5"/><circle {s} cx="7" cy="-3" r="3.5"/><path {s} d="M-14 10 C-13 2 3 2 4 10 M6 3 C11 3 14 6 14 10"/>',
        "target": f'<circle {s} cx="0" cy="0" r="11"/><circle {s} cx="0" cy="0" r="5.5"/><circle cx="0" cy="0" r="2" fill="{c}"/>',
        "layout": f'<rect {s} x="-12" y="-10" width="24" height="20" rx="3"/><path {s} d="M-12 -4 H12 M-4 -4 V10"/>',
        "server": f'<rect {s} x="-12" y="-11" width="24" height="9" rx="2.5"/><rect {s} x="-12" y="2" width="24" height="9" rx="2.5"/><circle cx="-7" cy="-6.5" r="1.4" fill="{c}"/><circle cx="-7" cy="6.5" r="1.4" fill="{c}"/>',
        "db": f'<ellipse {s} cx="0" cy="-7" rx="11" ry="4"/><path {s} d="M-11 -7 V7 C-11 12 11 12 11 7 V-7 M-11 0 C-11 5 11 5 11 0"/>',
        "chip": f'<rect {s} x="-8" y="-8" width="16" height="16" rx="2.5"/><path {s} d="M-4 -12 V-8 M4 -12 V-8 M-4 8 V12 M4 8 V12 M-12 -4 H-8 M-12 4 H-8 M8 -4 H12 M8 4 H12"/>',
        "spark": f'<path fill="{c}" d="M0 -12 L3 -3 L12 0 L3 3 L0 12 L-3 3 L-12 0 L-3 -3 Z"/>',
    }[kind]

# ═════════════════════════════ AT A GLANCE ═════════════════════════════
def glance():
    W, H = 1200, 214
    tiles = [("cap", "STUDYING", "IT Undergraduate", "University of Moratuwa"),
             ("code", "BUILDING", "Full-stack + IoT", "Web, mobile & ESP32/LoRa"),
             ("team", "COLLABORATING", "Team Nexus", "IN2901 logistics platform"),
             ("spark", "EXPLORING", "AI / ML", "Python, PyTorch & models")]
    tw, gap = 283, 16
    out = ""
    for i, (ic, k, t, s) in enumerate(tiles):
        x = 10 + i * (tw + gap)
        hl = i == 3
        out += panel(x, 14, tw, 182, fill=T["mint2"] if hl else T["bg"])
        if hl:
            out += f'<rect x="{x}" y="14" width="{tw}" height="182" rx="22" fill="none" stroke="#86EFAC" stroke-width="1.5"/>'
        out += f'<rect x="{x+24}" y="38" width="48" height="48" rx="14" fill="{T["green"] if hl else T["mint"]}"/>'
        out += f'<g transform="translate({x+48},62)">{icon(ic, "#FFFFFF" if hl else T["deep"])}</g>'
        out += f'<text x="{x+24}" y="118" font-family="{MONO}" font-size="13" letter-spacing="1.6" fill="{T["green"]}">{k}</text>'
        out += f'<text x="{x+24}" y="146" font-family="{SANS}" font-size="22" font-weight="800" fill="{T["ink"]}">{esc(t)}</text>'
        out += f'<text x="{x+24}" y="169" font-family="{SANS}" font-size="15.5" fill="{T["muted"]}">{esc(s)}</text>'
    return svg(W, H, "At a glance: IT undergraduate at University of Moratuwa; building full-stack and IoT; collaborating on Team Nexus; exploring AI/ML.", out)

# ═════════════════════════════ PROJECT ILLUSTRATIONS ═════════════════════════════
def frame(inner, w=170, h=150):
    return f'''<rect width="{w}" height="{h}" rx="14" fill="{T['bg']}" stroke="{T['border']}" stroke-width="1.5" filter="url(#sh)"/>
<line x1="0" y1="30" x2="{w}" y2="30" stroke="{T['line']}" stroke-width="1.5"/>
<circle cx="18" cy="15" r="4" fill="{T['green']}"/><circle cx="32" cy="15" r="4" fill="{T['border']}"/><circle cx="46" cy="15" r="4" fill="{T['border']}"/>
{inner}'''

def ill_flashgig():
    return frame(f'''<rect x="18" y="46" width="64" height="38" rx="7" fill="{T['mint']}"/><rect x="18" y="92" width="64" height="38" rx="7" fill="{T['mint']}"/>
<rect x="26" y="56" width="34" height="5" rx="2.5" fill="{T['green']}"/><rect x="26" y="67" width="22" height="5" rx="2.5" fill="{T['muted']}" fill-opacity=".35"/>
<rect x="26" y="102" width="40" height="5" rx="2.5" fill="{T['green']}"/><rect x="26" y="113" width="18" height="5" rx="2.5" fill="{T['muted']}" fill-opacity=".35"/>
<path class="zap" d="M128 44 L100 94 H122 L110 136 L148 80 H124 L138 44 Z" fill="{T['green']}"/>''')

def ill_devpulse():
    bars = "".join(f'<rect x="{22+i*22}" y="{132-h}" width="14" height="{h}" rx="3" fill="{T["mint"]}"/>' for i, h in enumerate([30, 52, 40, 70, 48, 82]))
    return frame(f'''{bars}<polyline class="draw" points="16,104 40,104 52,78 66,122 80,60 94,110 108,92 124,92 136,70 156,70" fill="none" stroke="{T['green']}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>''')

def ill_elephant():
    return frame(f'''<g stroke="{T['green']}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M85 74 L66 136 M85 74 L104 136 M72 116 L98 116 M76 98 L94 98"/><circle cx="85" cy="70" r="6" fill="{T['green']}"/>
<path class="w1" d="M68 56 A24 24 0 0 1 102 56"/><path class="w2" d="M56 46 A40 40 0 0 1 114 46"/><path class="w3" d="M44 38 A56 56 0 0 1 126 38" stroke-opacity=".6"/></g>
<rect x="18" y="128" width="40" height="8" rx="4" fill="{T['mint']}"/><rect x="112" y="128" width="40" height="8" rx="4" fill="{T['mint']}"/>''')

def ill_smartgov():
    cols = "".join(f'<rect x="{42+i*22}" y="80" width="10" height="42" rx="2" fill="{T["green"]}" fill-opacity=".85"/>' for i in range(4))
    return frame(f'''<path d="M30 74 L85 44 L140 74 Z" fill="{T['mint']}" stroke="{T['green']}" stroke-width="3" stroke-linejoin="round"/>{cols}
<rect x="30" y="122" width="110" height="10" rx="3" fill="{T['green']}"/>
<circle class="ping" cx="140" cy="48" r="9" fill="{T['bg']}" stroke="{T['green']}" stroke-width="2.5"/><circle cx="140" cy="48" r="3.5" fill="{T['green']}"/>''')

def ill_logistics():
    return frame(f'''<path class="route" d="M18 132 C 60 132, 60 112, 104 112 S 160 80, 212 76" fill="none" stroke="{T['green']}" stroke-width="2.5" stroke-dasharray="6 7" stroke-linecap="round"/>
<circle cx="18" cy="132" r="6" fill="{T['green']}"/>
<path d="M212 50 c-9 0 -15 7 -15 15 c0 11 15 24 15 24 s15 -13 15 -24 c0 -8 -6 -15 -15 -15z" fill="{T['green']}"/><circle cx="212" cy="65" r="5" fill="{T['bg']}"/>
<g transform="translate(62,46)">
  <rect x="0" y="0" width="58" height="34" rx="4" fill="{T['mint']}" stroke="{T['green']}" stroke-width="2.5"/>
  <path d="M58 10 H78 L90 22 V34 H58 Z" fill="{T['green']}"/>
  <circle cx="16" cy="38" r="7" fill="{T['bg']}" stroke="{T['ink']}" stroke-width="3"/><circle cx="74" cy="38" r="7" fill="{T['bg']}" stroke="{T['ink']}" stroke-width="3"/>
</g>''', 236, 150)

ANIM = '''.zap { animation: zp 2.4s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
.draw { stroke-dasharray: 320; animation: dr 3.5s ease-in-out infinite; }
.w1,.w2,.w3 { animation: wv 2.4s ease-in-out infinite; } .w2 { animation-delay: .3s; } .w3 { animation-delay: .6s; }
.ping { animation: pg 2s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }
.route { animation: rt 1.6s linear infinite; }
.arrow { animation: ar 2.4s ease-in-out infinite; }
@keyframes zp { 0%,100% { transform: scale(1); opacity: 1; } 50% { transform: scale(1.08); opacity: .8; } }
@keyframes dr { 0% { stroke-dashoffset: 320; } 55%,100% { stroke-dashoffset: 0; } }
@keyframes wv { 0%,100% { opacity: .25; } 50% { opacity: 1; } }
@keyframes pg { 0%,100% { transform: scale(1); } 50% { transform: scale(1.15); } }
@keyframes rt { to { stroke-dashoffset: -26; } }
@keyframes ar { 0%,100% { transform: translateX(0); } 50% { transform: translateX(4px); } }'''

def chips(items, x, y, maxw):
    out, cx = [], x
    for it in items:
        w = W_(it, 14, 0.6) + 22
        if cx + w > x + maxw:
            break
        out.append(f'<rect x="{cx:.0f}" y="{y}" width="{w:.0f}" height="30" rx="8" fill="{T["mint2"]}" stroke="#CBEBD5" stroke-width="1.2"/>'
                   f'<text x="{cx + w/2:.0f}" y="{y+20}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{T["deep"]}">{esc(it)}</text>')
        cx += w + 8
    return "".join(out)

def card(num, kicker, title, desc, tech, ill, cta="View repo", W=590, H=300, wrap=34, badge=None, ill_w=170, private=False):
    if private:
        cta = "Private repo"
    lines = textwrap.wrap(desc, wrap)[:3]
    d = "".join(f'<text x="32" y="{140 + i*25}" font-family="{SANS}" font-size="17.5" fill="{T["muted"]}">{esc(l)}</text>' for i, l in enumerate(lines))
    ctaw = W_(cta, 15, 0.6) + 30
    ctac = T["muted"] if private else T["green"]
    if private:
        mark = (f'<g transform="translate({ctaw-14:.0f},15)"><rect x="-7" y="-2" width="14" height="11" rx="2.5" fill="{ctac}"/>'
                f'<path d="M-4 -2 V-5 a4 4 0 0 1 8 0 V-2" fill="none" stroke="{ctac}" stroke-width="2.2"/></g>')
    else:
        mark = (f'<g class="arrow"><path d="M{ctaw-22:.0f} 15 h12 M{ctaw-15:.0f} 9 l6 6 -6 6" fill="none" stroke="{T["green"]}" '
                f'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    b = ""
    if badge:
        bw = W_(badge, 12, 0.62) + 40
        b = (f'<g transform="translate({32 + W_(kicker.upper(), 14, 0.6) + 2.0*len(kicker) + 14:.0f},34)"><rect width="{bw:.0f}" height="26" rx="13" fill="{T["green"]}"/>'
             f'<path transform="translate(16,13)" d="{"M0 -6 L1.8 -1.8 L6 0 L1.8 1.8 L0 6 L-1.8 1.8 L-6 0 L-1.8 -1.8 Z"}" fill="#fff"/>'
             f'<text x="28" y="17.5" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1" fill="#fff">{esc(badge)}</text></g>')
    body = f'''{panel(10, 10, W-20, H-24)}
<text x="32" y="52" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{T['green']}">{esc(kicker.upper())}</text>{b}
<text x="30" y="98" font-family="{SANS}" font-size="35" font-weight="800" letter-spacing="-0.8" fill="{T['ink']}">{esc(title)}</text>
{d}
<line x1="32" y1="{H-82}" x2="{W-32}" y2="{H-82}" stroke="{T['line']}" stroke-width="1.5"/>
{chips(tech, 32, H-66, W-64-ctaw-20)}
<g transform="translate({W-32-ctaw:.0f},{H-66})">
  <text x="0" y="20" font-family="{MONO}" font-size="15" font-weight="700" fill="{ctac}">{esc(cta)}</text>
  {mark}
</g>
<text x="{W-32}" y="{H-96}" text-anchor="end" font-family="{MONO}" font-size="13" fill="{T['muted']}" fill-opacity=".7">{num}</text>
<g transform="translate({W-ill_w-32},30)">{ill}</g>'''
    return svg(W, H, f"{title} — {desc}", body, style=ANIM)

PRIVATE = {"elephant-guard", "smartgov"}   # no public repo: the card says so and the README does not link it
PROJECTS = [
    ("flashgig", "02", "Full-stack · Gig platform", "FlashGig",
     "A microwork marketplace where providers post short gigs and workers apply in minutes.",
     ["React", "FastAPI", "Firebase"], ill_flashgig),
    ("devpulse", "03", "Analytics · AI insights", "DevPulse",
     "Enter any GitHub username for a live dashboard of repos, languages and coding patterns.",
     ["React", "Express", "SQLite"], ill_devpulse),
    ("elephant-guard", "04", "IoT · Wildlife safety", "Elephant Guard",
     "ESP32 + LoRa nodes detect elephant movement and alert nearby villages in real time.",
     ["ESP32", "LoRa", "Expo"], ill_elephant),
    ("smartgov", "05", "Civic tech · Mobile + web", "SmartGov",
     "Connects citizens with local institutions: a mobile app plus a role-based admin panel.",
     ["RN", "React", "Firebase"], ill_smartgov),
]

# ═════════════════════════════ TECH STACK ═════════════════════════════
STACK = [
    ("layout", "Frontend", ["React", "React Native", "TypeScript", "Tailwind CSS", "Vite", "Expo"], []),
    ("server", "Backend", ["Node.js", "Express", "FastAPI", "Spring Boot", "REST APIs"], []),
    ("db", "Data & infra", ["PostgreSQL", "Firebase", "SQLite", "Redis", "RabbitMQ"], []),
    ("chip", "IoT & hardware", ["ESP32", "LoRa", "Arduino", "C"], []),
    ("spark", "AI & APIs", ["Gemini API", "Claude API", "GitHub API"], ["Python", "PyTorch"]),
]
def stack():
    W, rowh = 1200, 66
    H = 40 + rowh * len(STACK) + 18
    out = panel(10, 10, W-20, H-24)
    for i, (ic, cat, items, learning) in enumerate(STACK):
        y = 34 + i * rowh
        if i:
            out += f'<line x1="34" y1="{y-6}" x2="{W-34}" y2="{y-6}" stroke="{T["line"]}" stroke-width="1.5"/>'
        out += f'<rect x="34" y="{y+6}" width="40" height="40" rx="11" fill="{T["mint"]}"/><g transform="translate(54,{y+26}) scale(.85)">{icon(ic, T["deep"])}</g>'
        out += f'<text x="90" y="{y+33}" font-family="{SANS}" font-size="19" font-weight="800" fill="{T["ink"]}">{esc(cat)}</text>'
        x = 290
        for it in items:
            w = W_(it, 15, 0.6) + 28
            out += (f'<rect x="{x:.0f}" y="{y+9}" width="{w:.0f}" height="34" rx="9" fill="{T["bg"]}" stroke="{T["border"]}" stroke-width="1.5"/>'
                    f'<text x="{x + w/2:.0f}" y="{y+31}" text-anchor="middle" font-family="{MONO}" font-size="15" fill="{T["ink"]}">{esc(it)}</text>')
            x += w + 10
        for it in learning:
            w = W_(it, 15, 0.6) + 28 + 84
            out += (f'<rect x="{x:.0f}" y="{y+9}" width="{w:.0f}" height="34" rx="9" fill="{T["mint2"]}" stroke="{T["green"]}" stroke-width="1.5" stroke-dasharray="4 4"/>'
                    f'<text x="{x + 14:.0f}" y="{y+31}" font-family="{MONO}" font-size="15" fill="{T["deep"]}">{esc(it)}</text>'
                    f'<rect x="{x + w - 82:.0f}" y="{y+16}" width="70" height="20" rx="10" fill="{T["green"]}"/>'
                    f'<text x="{x + w - 47:.0f}" y="{y+30}" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="#fff">LEARNING</text>')
            x += w + 10
    return svg(W, H, "Tech stack: " + "; ".join(f"{c}: {', '.join(a+b)}" for _, c, a, b in STACK), out)

# ═════════════════════════════ SKILL BARS ═════════════════════════════
# Steps out of 4. Languages and learning topics each have their own names for the steps.
LANG_STEPS = ["Learning", "Intermediate", "Proficient", "Advanced"]
LEARN_STEPS = ["Exploring", "Building basics", "Practising", "Comfortable"]
LANGS = [("JavaScript", 4), ("TypeScript", 3), ("SQL", 3), ("Java", 3), ("C", 2), ("Python", 2)]
LEARN = [("Python · NumPy · Pandas", 3), ("Machine Learning fundamentals", 2), ("PyTorch", 2), ("Deep Learning", 1)]
def bars():
    W, H = 1200, 496
    colw = 582
    def col(x, title, sub, items, steps, step, fill):
        o = panel(x, 10, colw, H-24)
        o += f'<text x="{x+32}" y="54" font-family="{MONO}" font-size="14" letter-spacing="2" fill="{T["green"]}">{esc(sub)}</text>'
        o += f'<text x="{x+32}" y="90" font-family="{SANS}" font-size="28" font-weight="800" fill="{T["ink"]}">{esc(title)}</text>'
        gap = 8
        seg = (colw - 64 - 3 * gap) / 4
        for i, (lbl, n) in enumerate(items):
            y = 138 + i * step
            o += f'<text x="{x+32}" y="{y}" font-family="{SANS}" font-size="17.5" font-weight="700" fill="{T["ink"]}">{esc(lbl)}</text>'
            o += f'<text x="{x+colw-32}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{T["deep"]}">{esc(steps[n-1])}</text>'
            for j in range(4):
                bar = f'x="{x+32+j*(seg+gap):.1f}" y="{y+11}" width="{seg:.1f}" height="10" rx="5"'
                o += f'<rect {bar} fill="{T["track"]}"/>'
                if j < n:
                    o += f'<rect class="bar" style="animation-delay:{0.12*i + 0.1*j:.2f}s" {bar} fill="{fill}"/>'
        return o
    defs = f'''<pattern id="stripe" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="10" height="10" fill="#4ADE80"/><rect width="4" height="10" fill="{T['green']}"/></pattern>'''
    style = '''.bar { animation: in .9s cubic-bezier(.2,.8,.2,1) both; }
@keyframes in { from { opacity: 0; transform: translateX(-16px); } to { opacity: 1; transform: translateX(0); } }'''
    body = (col(10, "Languages", "WHAT I SHIP WITH", LANGS, LANG_STEPS, 58, T["green"])
            + col(608, "Learning now", "THE AI/ML PATH", LEARN, LEARN_STEPS, 96, "url(#stripe)"))
    say = lambda items, steps: ", ".join(f"{a} ({steps[n-1].lower()})" for a, n in items)
    return svg(W, H, f"Languages: {say(LANGS, LANG_STEPS)}. Learning now: {say(LEARN, LEARN_STEPS)}", body, defs, style)

# ═════════════════════════════ JOURNEY ═════════════════════════════
STEPS = [("FOUNDATION", "IT @ UoM", "Programming, systems", "and databases", "done"),
         ("FULL-STACK", "Web & mobile apps", "React, Node, FastAPI", "and Firebase", "done"),
         ("IOT", "Full-stack + hardware", "ESP32 + LoRa", "real-time alert systems", "done"),
         ("NOW", "Team Nexus · IN2901", "Dispatch & fleet module", "in Spring Boot", "now"),
         ("NEXT", "AI/ML engineering", "Python, PyTorch and", "real-world models", "goal")]
def journey():
    W, H = 1200, 270
    out = panel(10, 10, W-20, H-24)
    colw = (W - 80) / 5
    y = 92
    x0, x4 = 40 + colw/2, 40 + colw*4.5
    xnow = 40 + colw*([st for *_, st in STEPS].index("now") + .5)
    out += f'<line x1="{x0:.0f}" y1="{y}" x2="{xnow:.0f}" y2="{y}" stroke="{T["green"]}" stroke-width="3"/>'
    out += f'<line class="flow" x1="{xnow:.0f}" y1="{y}" x2="{x4:.0f}" y2="{y}" stroke="{T["green"]}" stroke-opacity=".55" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
    for i, (k, t, s1, s2, st) in enumerate(STEPS):
        cx = 40 + colw*(i + .5)
        if st == "done":
            out += f'<circle cx="{cx:.0f}" cy="{y}" r="13" fill="{T["green"]}"/><path d="M{cx-5:.0f} {y} l4 4 7 -8" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        elif st == "now":
            out += f'<circle class="pulse" cx="{cx:.0f}" cy="{y}" r="13" fill="{T["green"]}"/><circle cx="{cx:.0f}" cy="{y}" r="16" fill="{T["bg"]}" stroke="{T["green"]}" stroke-width="3"/><circle cx="{cx:.0f}" cy="{y}" r="8" fill="{T["green"]}"/>'
        elif st == "next":
            out += f'<circle cx="{cx:.0f}" cy="{y}" r="13" fill="{T["mint"]}" stroke="{T["green"]}" stroke-width="2.5"/>'
        else:
            out += f'<circle cx="{cx:.0f}" cy="{y}" r="13" fill="{T["bg"]}" stroke="{T["green"]}" stroke-width="2.5" stroke-dasharray="4 4"/><g transform="translate({cx:.0f},{y}) scale(.55)">{icon("spark", T["green"])}</g>'
        kc = T["bg"] if st == "now" else T["green"]
        kw = W_(k, 13, 0.62) + 22
        if st == "now":
            out += f'<rect x="{cx - kw/2:.0f}" y="40" width="{kw:.0f}" height="24" rx="12" fill="{T["green"]}"/>'
        out += f'<text x="{cx:.0f}" y="57" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" letter-spacing="1.6" fill="{kc}">{k}</text>'
        out += f'<text x="{cx:.0f}" y="146" text-anchor="middle" font-family="{SANS}" font-size="19" font-weight="800" fill="{T["ink"]}">{esc(t)}</text>'
        out += f'<text x="{cx:.0f}" y="174" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{T["muted"]}">{esc(s1)}</text>'
        out += f'<text x="{cx:.0f}" y="196" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{T["muted"]}">{esc(s2)}</text>'
    style = '''.flow { animation: fw 1.4s linear infinite; } @keyframes fw { to { stroke-dashoffset: -22; } }
.pulse { animation: pu 2s ease-out infinite; transform-box: fill-box; transform-origin: center; }
@keyframes pu { 0% { opacity: .6; transform: scale(1); } 100% { opacity: 0; transform: scale(2.4); } }'''
    return svg(W, H, "Journey: " + " → ".join(f"{k.title()}: {t}" for k, t, *_ in STEPS), out, style=style)

# ═════════════════════════════ FOOTER CTA ═════════════════════════════
def footer():
    W, H = 1200, 220
    defs = f'''<linearGradient id="fg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{T['green']}"/><stop offset="1" stop-color="{T['deep']}"/></linearGradient>
<pattern id="fd" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.5" fill="#fff" fill-opacity=".14"/></pattern>
<clipPath id="fc"><rect x="10" y="10" width="{W-20}" height="{H-28}" rx="26"/></clipPath>'''
    body = f'''<rect x="10" y="10" width="{W-20}" height="{H-28}" rx="26" fill="url(#fg)" filter="url(#sh)"/>
<g clip-path="url(#fc)"><rect x="700" width="500" height="{H}" fill="url(#fd)"/><circle cx="1110" cy="40" r="140" fill="#fff" fill-opacity=".06"/><circle cx="1150" cy="200" r="90" fill="#fff" fill-opacity=".05"/></g>
<text x="56" y="72" font-family="{MONO}" font-size="15" letter-spacing="2" fill="#BBF7D0">LET'S CONNECT</text>
<text x="54" y="122" font-family="{SANS}" font-size="40" font-weight="800" letter-spacing="-1" fill="#fff">Have an idea or a project in mind?</text>
<text x="56" y="160" font-family="{SANS}" font-size="20" fill="#DCFCE7">I'd love to hear about it. Drop me a message.</text>
<g transform="translate(860,86)">
  <rect width="290" height="56" rx="14" fill="#fff"/>
  <g transform="translate(34,28)">{BTN_ICONS["email"](T["green"])}</g>
  <text x="62" y="35" font-family="{MONO}" font-size="16" font-weight="700" fill="{T['deep']}">Say hello</text>
  <g class="arrow"><path d="M232 28 h18 M243 20 l8 8 -8 8" fill="none" stroke="{T['green']}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>
</g>'''
    style = '.arrow { animation: ar 2.2s ease-in-out infinite; } @keyframes ar { 0%,100% { transform: translateX(0); } 50% { transform: translateX(5px); } }'
    return svg(W, H, "Let's connect — email Madusha", body, defs, style)

# ═════════════════════════════ BUTTONS ═════════════════════════════
BTN_ICONS = {
    "portfolio": lambda c: f'<circle r="9" fill="none" stroke="{c}" stroke-width="2"/><ellipse rx="4" ry="9" fill="none" stroke="{c}" stroke-width="2"/><line x1="-9" x2="9" stroke="{c}" stroke-width="2"/>',
    "linkedin": lambda c, b: f'<rect x="-9" y="-9" width="18" height="18" rx="4" fill="{c}"/><text y="5" text-anchor="middle" font-family="Arial, sans-serif" font-weight="800" font-size="12" fill="{b}">in</text>',
    "youtube": lambda c, b: f'<rect x="-11" y="-8" width="22" height="16" rx="5" fill="{c}"/><path d="M-3 -4 L5 0 L-3 4 Z" fill="{b}"/>',
    "email": lambda c: f'<rect x="-10" y="-7" width="20" height="14" rx="2.5" fill="none" stroke="{c}" stroke-width="2"/><path d="M-9 -6 L0 1 L9 -6" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>',
}
def button(key, label, primary):
    w = 50 + W_(label, 15, 0.62) + 28
    fill, txt, ic = (T["green"], "#FFFFFF", "#FFFFFF") if primary else (T["bg"], T["ink"], T["green"])
    f = BTN_ICONS[key]
    icn = f(ic, fill) if key in ("linkedin", "youtube") else f(ic)
    body = (f'<rect x="4" y="2" width="{w-8:.0f}" height="46" rx="12" fill="{fill}" stroke="{T["green"] if primary else T["border"]}" stroke-width="1.5" filter="url(#sh)"/>'
            f'<g transform="translate(30,25)">{icn}</g>'
            f'<text x="50" y="30.5" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="1.5" fill="{txt}">{label}</text>')
    return svg(int(w), 58, label.title(), body)

# ═════════════════════════════ WRITE ═════════════════════════════
write("hero.svg", hero())
for n, t, s in HEADERS:
    write(f"section-{n}.svg", header(n, t, s))
write("glance.svg", glance())
for f, num, k, t, d, tech, ill in PROJECTS:
    write(f"card-{f}.svg", card(num, k, t, d, tech, ill(), private=f in PRIVATE))
write("card-logistics.svg", card("01", "Team project · IN2901 · UoM", "Smart Logistics & Delivery Platform",
      "Built with Team Nexus. I own the Dispatch & Fleet Management module, including its cross-module API contract with shipments, with supervisor and industry-mentor guidance.",
      ["Spring Boot 3", "Java 21", "React + TS", "React Native", "PostgreSQL", "Redis", "RabbitMQ"],
      ill_logistics(), cta="View organisation", W=1200, H=300, wrap=72, badge="IN PROGRESS", ill_w=236))
write("stack.svg", stack())
write("skills.svg", bars())
write("journey.svg", journey())
write("footer.svg", footer())
for i, (k, lbl) in enumerate([("portfolio", "PORTFOLIO"), ("linkedin", "LINKEDIN"), ("youtube", "YOUTUBE"), ("email", "EMAIL")]):
    write(f"btn-{k}.svg", button(k, lbl, i == 0))
print("ok", len(os.listdir(OUT)))
