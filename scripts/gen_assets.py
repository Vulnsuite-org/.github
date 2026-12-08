"""Generate the VulnSuite organization profile SVGs (light and dark variants)."""
import math
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"

THEMES = {
    "dark": dict(bg0="#060A16", bg1="#101a36", text="#F1F5F9", muted="#9AA8BF", a1="#22D3EE", a2="#A78BFA",
                 a3="#34D399", a4="#F472B6", card="#0E1630", stroke="#22305A", pill="#132042", grid="#1B2850"),
    "light": dict(bg0="#F8FAFC", bg1="#EEF0FF", text="#0B1222", muted="#4A5872", a1="#0891B2", a2="#7C3AED",
                  a3="#059669", a4="#DB2777", card="#FFFFFF", stroke="#DCE3F0", pill="#FFFFFF", grid="#D9DEF2"),
}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def lattice(cx, cy, t, n=4, b1=(40, 11), b2=(13, 40), r=320):
    pts, lines = [], []
    for i in range(-n, n + 1):
        for j in range(-n, n + 1):
            x = cx + i * b1[0] + j * b2[0]
            y = cy + i * b1[1] + j * b2[1]
            d = math.hypot(x - cx, y - cy)
            if d > r * 0.55:
                continue
            op = max(0.12, 1 - d / (r * 0.55))
            pts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{t["a1"]}" opacity="{op:.2f}"/>')
            for di, dj in ((1, 0), (0, 1)):
                x2 = cx + (i + di) * b1[0] + (j + dj) * b2[0]
                y2 = cy + (i + di) * b1[1] + (j + dj) * b2[1]
                if math.hypot(x2 - cx, y2 - cy) <= r * 0.55:
                    lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                                 f'stroke="{t["grid"]}" stroke-width="1" opacity="{op:.2f}"/>')
    return "".join(lines) + "".join(pts)


def hero(t, name):
    w, h = 1280, 460
    cx, cy = 1030, 232
    # shield path around the lattice
    shield = (f"M{cx},{cy-170} L{cx+150},{cy-118} L{cx+150},{cy+6} "
              f"C{cx+150},{cy+98} {cx+86},{cy+158} {cx},{cy+192} "
              f"C{cx-86},{cy+158} {cx-150},{cy+98} {cx-150},{cy+6} L{cx-150},{cy-118} Z")
    # short lattice vector path (the "shortest vector" motif)
    path_pts = [(0, 0), (1, 0), (1, -1), (2, -1)]
    b1, b2 = (40, 11), (13, 40)
    vp = " ".join(f"{cx + i*b1[0] + j*b2[0]:.1f},{cy + i*b1[1] + j*b2[1]:.1f}" for i, j in path_pts)
    pulses = "".join(
        f'<circle cx="{cx + i*b1[0] + j*b2[0]:.1f}" cy="{cy + i*b1[1] + j*b2[1]:.1f}" r="6" fill="url(#g1)">'
        f'<animate attributeName="r" values="5;9;5" dur="3s" begin="{k*0.6}s" repeatCount="indefinite"/>'
        f'<animate attributeName="opacity" values="1;0.45;1" dur="3s" begin="{k*0.6}s" repeatCount="indefinite"/></circle>'
        for k, (i, j) in enumerate(path_pts))
    pills = ["FIPS 203 · ML-KEM", "FIPS 204 · ML-DSA", "FIPS 205 · SLH-DSA", "CycloneDX CBOM"]
    px, pill_svg = 72, ""
    for p in pills:
        pw = 26 + len(p) * 9.4
        pill_svg += (f'<g><rect x="{px}" y="338" width="{pw:.0f}" height="38" rx="19" fill="{t["pill"]}" '
                     f'stroke="url(#g1)" stroke-width="1.4"/>'
                     f'<text x="{px + pw/2:.0f}" y="363" text-anchor="middle" font-size="15" font-weight="600" '
                     f'fill="{t["text"]}">{esc(p)}</text></g>')
        px += pw + 12
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="VulnSuite: vulnerability assessment, security operations and post-quantum cryptography readiness in one suite">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>
  <linearGradient id="g1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient>
  <radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t["a2"]}" stop-opacity="0.28"/><stop offset="1" stop-color="{t["a2"]}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glow2" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{t["a1"]}" stop-opacity="0.18"/><stop offset="1" stop-color="{t["a1"]}" stop-opacity="0"/></radialGradient>
  <clipPath id="sh"><path d="{shield}"/></clipPath>
</defs>
<rect width="{w}" height="{h}" rx="22" fill="url(#bg)"/>
<circle cx="{cx}" cy="{cy}" r="300" fill="url(#glow)"/>
<circle cx="180" cy="40" r="260" fill="url(#glow2)"/>
<g font-family="{FONT}">
  <text x="72" y="104" font-size="15" font-weight="700" letter-spacing="3.2" fill="url(#g1)">POST-QUANTUM READY SECURITY OPERATIONS</text>
  <text x="68" y="196" font-size="92" font-weight="800" letter-spacing="-2" fill="{t["text"]}">Vuln<tspan fill="url(#g1)">Suite</tspan></text>
  <text x="72" y="252" font-size="24" fill="{t["muted"]}">Vulnerability assessment, security operations and</text>
  <text x="72" y="286" font-size="24" fill="{t["muted"]}">post-quantum cryptography readiness, in one suite.</text>
  {pill_svg}
</g>
<g clip-path="url(#sh)">{lattice(cx, cy, t)}</g>
<path d="{shield}" fill="none" stroke="url(#g1)" stroke-width="3" stroke-linejoin="round"/>
<path d="{shield}" fill="none" stroke="url(#g1)" stroke-width="12" stroke-linejoin="round" opacity="0.12"/>
<polyline points="{vp}" fill="none" stroke="url(#g1)" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
{pulses}
</svg>'''
    (OUT / f"hero-{name}.svg").write_text(svg)


ICONS = {
    # 56x56 icon drawn around (0,0), white strokes
    "pqc": '<circle r="7" fill="none" stroke="#fff" stroke-width="2.6"/><ellipse rx="18" ry="7" fill="none" stroke="#fff" stroke-width="2" transform="rotate(30)"/><ellipse rx="18" ry="7" fill="none" stroke="#fff" stroke-width="2" transform="rotate(-30)"/><circle cx="0" cy="-17" r="2.6" fill="#fff"/>',
    "scan": '<circle cx="-4" cy="-4" r="10" fill="none" stroke="#fff" stroke-width="2.8"/><line x1="4" y1="4" x2="14" y2="14" stroke="#fff" stroke-width="3.4" stroke-linecap="round"/><path d="M-9,-4 l3,3 l7,-7" fill="none" stroke="#fff" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>',
    "pulse": '<polyline points="-18,2 -9,2 -5,-10 1,12 6,-4 9,2 18,2" fill="none" stroke="#fff" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>',
    "doc": '<path d="M-11,-16 h14 l8,8 v24 h-22 z" fill="none" stroke="#fff" stroke-width="2.4" stroke-linejoin="round"/><path d="M-6,4 l4,4 l8,-9" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
}

PILLARS = [
    ("pqc", "Post-quantum readiness", "FIPS 203 · 204 · 205", ("a1", "a2"), [
        "Finds RSA and ECC in code, TLS and certificates",
        "Recognises ML-KEM, ML-DSA and SLH-DSA",
        "0–100 readiness score for every asset",
        "CycloneDX CBOM export and CI gate"]),
    ("scan", "Vulnerability assessment", "Code to cloud", ("a2", "a4"), [
        "Code, dependencies, cloud, containers, APIs",
        "Reachability: what your app really calls",
        "Attack paths to crown-jewel assets",
        "CVSS × EPSS × criticality × exposure"]),
    ("pulse", "Monitoring and response", "Windows · Linux · WAF", ("a3", "a1"), [
        "Windows and Linux host monitoring",
        "WAF signals linked to investigations",
        "Two-person approved containment",
        "SOC console with a full audit trail"]),
    ("doc", "Compliance and evidence", "RBI · CERT-In", ("a4", "a2"), [
        "RBI Cyber Security Framework mapping",
        "CERT-In incident reporting",
        "ML-DSA-signed, audit-ready PDF reports",
        "773 automated tests passing"]),
]


def pillars(t, name):
    w, h = 1280, 620
    cw, ch, gap, m = 604, 274, 24, 24
    cards = ""
    for k, (icon, title, tag, (ga, gb), bullets) in enumerate(PILLARS):
        x = m + (k % 2) * (cw + gap)
        y = m + (k // 2) * (ch + gap)
        gid = f"pg{k}"
        bl = "".join(
            f'<circle cx="{x+40}" cy="{y+150+i*30}" r="3.5" fill="url(#{gid})"/>'
            f'<text x="{x+56}" y="{y+156+i*30}" font-size="18" fill="{t["muted"]}">{esc(b)}</text>'
            for i, b in enumerate(bullets))
        tw = 22 + len(tag) * 8.4
        cards += f'''<linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t[ga]}"/><stop offset="1" stop-color="{t[gb]}"/></linearGradient>
<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="18" fill="{t["card"]}" stroke="{t["stroke"]}" stroke-width="1.2"/>
<clipPath id="c{k}"><rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="18"/></clipPath>
<rect x="{x}" y="{y}" width="{cw}" height="5" fill="url(#{gid})" clip-path="url(#c{k})"/>
<rect x="{x+30}" y="{y+34}" width="60" height="60" rx="16" fill="url(#{gid})"/>
<g transform="translate({x+60},{y+64})">{ICONS[icon]}</g>
<text x="{x+108}" y="{y+62}" font-size="26" font-weight="700" fill="{t["text"]}">{esc(title)}</text>
<rect x="{x+108}" y="{y+74}" width="{tw:.0f}" height="26" rx="13" fill="none" stroke="url(#{gid})" stroke-width="1.3"/>
<text x="{x+108+tw/2:.0f}" y="{y+92}" text-anchor="middle" font-size="13" font-weight="600" fill="{t["text"]}">{esc(tag)}</text>
{bl}'''
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Four pillars: post-quantum readiness, vulnerability assessment, monitoring and response, compliance and evidence">
<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient></defs>
<rect width="{w}" height="{h}" rx="22" fill="url(#bg)"/>
<g font-family="{FONT}">{cards}</g>
</svg>'''
    (OUT / f"pillars-{name}.svg").write_text(svg)


STEPS = [
    ("1", "Request access", ["Use the GitHub form, or", "email or LinkedIn message"]),
    ("2", "Get invited", ["A read-only invite arrives", "at your GitHub account"]),
    ("3", "Explore", ["Clone, review and evaluate", "VulnSuite"]),
]


def flow(t, name):
    w, h = 1280, 280
    sw, gap, m = 360, 60, 40
    parts = ""
    for k, (num, title, lines) in enumerate(STEPS):
        x = m + k * (sw + gap)
        parts += f'''<rect x="{x}" y="40" width="{sw}" height="200" rx="18" fill="{t["card"]}" stroke="{t["stroke"]}" stroke-width="1.2"/>
<circle cx="{x+56}" cy="96" r="26" fill="url(#g1)"/>
<text x="{x+56}" y="105" text-anchor="middle" font-size="24" font-weight="800" fill="#fff">{num}</text>
<text x="{x+98}" y="105" font-size="25" font-weight="700" fill="{t["text"]}">{esc(title)}</text>
''' + "".join(f'<text x="{x+32}" y="{164+i*30}" font-size="18" fill="{t["muted"]}">{esc(l)}</text>' for i, l in enumerate(lines))
        if k < len(STEPS) - 1:
            ax = x + sw + 8
            parts += (f'<path d="M{ax},140 h{gap-22}" stroke="{t["a1"]}" stroke-width="3" stroke-linecap="round" '
                      f'stroke-dasharray="6 7"><animate attributeName="stroke-dashoffset" values="26;0" dur="1.4s" repeatCount="indefinite"/></path>'
                      f'<path d="M{ax+gap-26},131 l10,9 l-10,9" fill="none" stroke="{t["a2"]}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>')
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Access in three steps: request access, get a read-only invite, explore">
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>
  <linearGradient id="g1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["a1"]}"/><stop offset="1" stop-color="{t["a2"]}"/></linearGradient>
</defs>
<rect width="{w}" height="{h}" rx="22" fill="url(#bg)"/>
<g font-family="{FONT}">{parts}</g>
</svg>'''
    (OUT / f"flow-{name}.svg").write_text(svg)


def button(fname, label, fill, w, grad=False, icon=""):
    t = THEMES["dark"]
    bg = 'url(#g)' if grad else fill
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="54" viewBox="0 0 {w} 54" role="img" aria-label="{esc(label)}">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0891B2"/><stop offset="1" stop-color="#7C3AED"/></linearGradient></defs>
<rect x="1" y="1" width="{w-2}" height="52" rx="26" fill="{bg}" stroke="{t["a2"] if not grad else "none"}" stroke-width="1.4"/>
{icon}
<text x="{w/2 + (16 if icon else 0):.0f}" y="34" text-anchor="middle" font-family="{FONT}" font-size="18" font-weight="700" fill="#fff">{esc(label)}</text>
</svg>'''
    (OUT / fname).write_text(svg)


for name, t in THEMES.items():
    hero(t, name)
    pillars(t, name)
    flow(t, name)
button("btn-request.svg", "Request access  →", None, 250, grad=True)
button("btn-email.svg", "Email the maintainer", "#0B1222", 300,
       icon='<g transform="translate(36,27)" fill="none" stroke="#fff" stroke-width="2" stroke-linejoin="round"><rect x="-11" y="-8" width="22" height="16" rx="2"/><path d="M-11,-7 l11,8 l11,-8"/></g>')
button("btn-linkedin.svg", "Connect on LinkedIn", "#0A66C2", 290,
       icon='<g transform="translate(36,27)"><rect x="-11" y="-11" width="22" height="22" rx="4" fill="#fff"/><text x="0" y="6" text-anchor="middle" font-family="Arial, sans-serif" font-size="15" font-weight="800" fill="#0A66C2">in</text></g>')
print("ok")
