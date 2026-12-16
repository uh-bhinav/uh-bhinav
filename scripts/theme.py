"""Shared look for every SVG on the profile: warm near-black glass cards with a
slowly drifting amber glow. Standard library only."""
import html

W = 880
ACCENT = "#E8955A"      # muted apricot: the one accent colour
ACCENT_DIM = "#C9773F"
TEXT = "#EFE9E3"
TEXT2 = "#C4BAB0"
TEXT3 = "#8F857C"
FONT = '-apple-system,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = 'ui-monospace,"SF Mono",Consolas,monospace'

STYLE = f"""<style>
text{{font-family:{FONT}}}.mono{{font-family:{MONO}}}
.a1{{animation:a1 26s ease-in-out infinite alternate}}.a2{{animation:a2 32s ease-in-out infinite alternate}}.a3{{animation:a3 21s ease-in-out infinite alternate}}
@keyframes a1{{to{{transform:translate(140px,24px)}}}}@keyframes a2{{to{{transform:translate(-160px,-14px)}}}}@keyframes a3{{to{{transform:translate(-60px,30px)}}}}
.rise{{animation:rise .7s cubic-bezier(.22,1,.36,1) both}}@keyframes rise{{from{{opacity:0;transform:translateY(8px)}}to{{opacity:1;transform:none}}}}
.flow{{animation:flow 1.1s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-9}}}}
.lit{{animation:lit 7s ease-in-out infinite}}@keyframes lit{{0%,100%{{stroke-opacity:.16;fill-opacity:.035}}8%,22%{{stroke-opacity:.85;fill-opacity:.11}}34%{{stroke-opacity:.16;fill-opacity:.035}}}}
.grow{{transform-box:fill-box;transform-origin:left center;animation:grow 1.6s cubic-bezier(.22,1,.36,1) both}}@keyframes grow{{from{{transform:scaleX(0)}}}}
.pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2.6s ease-out infinite}}@keyframes pulse{{0%{{transform:scale(.6);opacity:.7}}100%{{transform:scale(2.6);opacity:0}}}}
.shine{{animation:shine 5s ease-in-out infinite}}@keyframes shine{{0%,100%{{stroke-opacity:.35}}50%{{stroke-opacity:.9}}}}
.draw{{animation:draw 2.4s cubic-bezier(.22,1,.36,1) both}}@keyframes draw{{from{{stroke-dashoffset:2000}}to{{stroke-dashoffset:0}}}}
@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}
</style>"""

def esc(s):
    return html.escape(str(s))

def frame(h, title, desc, body, css=""):
    """Glass card: base, three blurred drifting glows, top highlight, hairline border."""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-labelledby="t d">
<title id="t">{esc(title)}</title><desc id="d">{esc(desc)}</desc>
<defs><filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="48"/></filter>
<filter id="gl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter>
<clipPath id="cl"><rect width="{W}" height="{h}" rx="18"/></clipPath>
<linearGradient id="hl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".10"/><stop offset=".3" stop-color="#fff" stop-opacity=".015"/></linearGradient>
<linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_DIM}"/></linearGradient>
<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity=".35"/><stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/></linearGradient>
{STYLE}{"<style>" + css + "</style>" if css else ""}</defs>
<rect width="{W}" height="{h}" rx="18" fill="#0D0B0A"/>
<g clip-path="url(#cl)"><g filter="url(#bl)">
<ellipse class="a1" cx="160" cy="20" rx="240" ry="100" fill="#C2410C" fill-opacity=".26"/>
<ellipse class="a2" cx="740" cy="{h}" rx="270" ry="110" fill="#7C2D12" fill-opacity=".42"/>
<ellipse class="a3" cx="560" cy="10" rx="160" ry="70" fill="#D97706" fill-opacity=".10"/>
</g></g>
<rect width="{W}" height="{h}" rx="18" fill="url(#hl)"/>
<rect x=".5" y=".5" width="{W-1}" height="{h-1}" rx="17.5" fill="none" stroke="#fff" stroke-opacity=".12"/>
{body}
</svg>
"""

def d(i):
    return f'style="animation-delay:{i*0.07:.2f}s"'

def chip(x, y, label, delay=0, size=12):
    w = len(label) * size * 0.56 + 26
    return (f'<g class="rise" {d(delay)}><rect x="{x}" y="{y}" width="{w:.0f}" height="26" rx="13" fill="none" stroke="#fff" stroke-opacity=".16"/>'
            f'<text x="{x + w / 2:.1f}" y="{y + 17}" text-anchor="middle" font-size="{size}" fill="{TEXT2}">{esc(label)}</text></g>'), w

def chips(x, y, labels, delay=0):
    out = []
    for i, lab in enumerate(labels):
        s, w = chip(x, y, lab, delay + i)
        out.append(s)
        x += w + 8
    return "\n".join(out)

def header(label, title, sub, delay=0):
    return (f'<g class="rise" {d(delay)}><text class="mono" x="44" y="46" font-size="11" letter-spacing="1.6" fill="{ACCENT}">{esc(label)}</text></g>'
            f'<g class="rise" {d(delay + 1)}><text x="44" y="80" font-size="26" font-weight="700" fill="{TEXT}" letter-spacing="-.3">{esc(title)}</text></g>'
            f'<g class="rise" {d(delay + 2)}><text x="44" y="106" font-size="14" fill="{TEXT2}">{esc(sub)}</text></g>')

def flow(x0, y, nodes, w, gap, h=58, delay=3):
    """A row of steps joined by streaming connectors; steps light up in turn, forever."""
    out = []
    n = len(nodes)
    for i in range(n - 1):
        x1 = x0 + i * (w + gap) + w
        out.append(f'<line class="flow" x1="{x1 + 3}" y1="{y + h / 2}" x2="{x1 + gap - 3}" y2="{y + h / 2}" stroke="{ACCENT}" stroke-opacity=".8" stroke-width="2" stroke-linecap="round" stroke-dasharray="3 6"/>')
    cycle = 7.0
    for i, (t, s) in enumerate(nodes):
        x = x0 + i * (w + gap)
        out.append(f'<g class="rise" {d(delay + i)}>'
                   f'<rect class="lit" style="animation-delay:{i * cycle / n * 0.55:.2f}s" x="{x}" y="{y}" width="{w}" height="{h}" rx="11" fill="{ACCENT}" fill-opacity=".035" stroke="{ACCENT}" stroke-opacity=".16" stroke-width="1.3"/>'
                   f'<text x="{x + 14}" y="{y + 25}" font-size="14" font-weight="600" fill="{TEXT}">{esc(t)}</text>'
                   f'<text x="{x + 14}" y="{y + 44}" font-size="11.5" fill="{TEXT3}">{esc(s)}</text></g>')
    return "\n".join(out)

def stats(y, items, delay=9, x0=44, span=792):
    out = []
    step = span / len(items)
    for i, (v, lab) in enumerate(items):
        x = x0 + i * step
        if i:
            out.append(f'<line x1="{x - 14}" y1="{y - 22}" x2="{x - 14}" y2="{y + 14}" stroke="#fff" stroke-opacity=".10"/>')
        out.append(f'<g class="rise" {d(delay + i)}><text x="{x}" y="{y}" font-size="24" font-weight="700" fill="{ACCENT}">{esc(v)}</text>'
                   f'<text x="{x}" y="{y + 20}" font-size="12" fill="{TEXT3}">{esc(lab)}</text></g>')
    return "\n".join(out)
