"""Draws the profile card and one distinct, animated illustration per project into assets/.
Standard library only.  Run:  python3 scripts/cards.py assets"""
import sys

from theme import ACCENT, TEXT, TEXT2, TEXT3, chips, d, esc, frame

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
MUTED = "#3A2C22"   # silhouettes / blocks
LINE = 'stroke="#fff" stroke-opacity=".12"'


def write(name, svg):
    with open(f"{OUT}/{name}.svg", "w") as f:
        f.write(svg)


def label(x, y, text, anchor="start", size=10.5, fill=TEXT3, spacing=1.2):
    return (f'<text class="mono" x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'letter-spacing="{spacing}" fill="{fill}">{esc(text)}</text>')


def head(tag, title, subs, x=44):
    out = [f'<g class="rise">{label(x, 46, tag, size=11, fill=ACCENT, spacing=1.6)}</g>',
           f'<g class="rise" {d(1)}><text x="{x}" y="80" font-size="26" font-weight="700" fill="{TEXT}" letter-spacing="-.3">{esc(title)}</text></g>']
    for i, s in enumerate(subs):
        out.append(f'<g class="rise" {d(2 + i)}><text x="{x}" y="{106 + i * 20}" font-size="14" fill="{TEXT2}">{esc(s)}</text></g>')
    return "\n".join(out)


def check(cx, cy, r=8):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ACCENT}"/>'
            f'<path d="M{cx - r * .45:.1f} {cy:.1f} l{r * .32:.1f} {r * .35:.1f} l{r * .6:.1f} {-r * .68:.1f}" fill="none" '
            f'stroke="#14100D" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>')


def cross(cx, cy, r=8):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{TEXT3}" stroke-width="1.5"/>'
            f'<path d="M{cx - 3} {cy - 3} l6 6 M{cx + 3} {cy - 3} l-6 6" stroke="{TEXT3}" stroke-width="1.6" stroke-linecap="round"/>')


# =====================================================================
# Profile card
# =====================================================================
body = f"""
<g class="rise" {d(1)}><circle cx="78" cy="84" r="34" fill="#fff" fill-opacity=".05" stroke="{ACCENT}" stroke-opacity=".55"/>
<text x="78" y="95" text-anchor="middle" font-size="28" font-weight="700" fill="{TEXT}">AG</text></g>
<g class="rise" {d(2)}><text x="130" y="80" font-size="32" font-weight="700" fill="{TEXT}" letter-spacing="-.4">Abhinav Gurkar</text>
<text class="mono" x="131" y="103" font-size="12" fill="{TEXT3}">@uh-bhinav · Bangalore, India</text></g>
<g class="rise" {d(3)}><text x="44" y="152" font-size="18" font-weight="600" fill="{ACCENT}">Backend &amp; AI Engineer</text></g>
<g class="rise" {d(4)}><text x="44" y="178" font-size="14.5" fill="{TEXT2}">I build distributed backends that ship machine learning to production.</text></g>
{chips(44, 198, ["Python", "FastAPI", "Kafka", "PostgreSQL", "Docker", "Kubernetes", "PyTorch"], 5)}
"""
write("profile-card", frame(246, "Abhinav Gurkar (uh-bhinav)",
      "Backend and AI engineer in Bangalore, India. Builds distributed backends that ship machine learning to production. "
      "Python, FastAPI, Kafka, PostgreSQL, Docker, Kubernetes, PyTorch.", body))

# =====================================================================
# RedLine: a branch graph with quality gates, a blocked change, and a live server
# =====================================================================
FEAT, DEV, MAIN = 262, 214, 166
L0, L1 = 112, 590
token_path = f"M{L0} {FEAT} H232 C262 {FEAT} 262 {DEV} 292 {DEV} H404 C434 {DEV} 434 {MAIN} 464 {MAIN} H648"
css = (".hb{animation:hb 1.6s linear infinite}@keyframes hb{to{stroke-dashoffset:-60}}"
       ".gate{animation:gate 6s ease-in-out infinite}@keyframes gate{0%,100%{opacity:.35}12%,30%{opacity:1}}"
       ".blk{animation:blk 6s ease-in-out infinite}@keyframes blk{0%,40%{stroke-dashoffset:60;opacity:0}55%{opacity:1}70%,100%{stroke-dashoffset:0;opacity:1}}")
parts = [head("FLAGSHIP  ·  CI/CD  ·  MLOPS", "RedLine", ["Every change must pass code tests and an ML quality gate before it ships."]),
         f'<g class="rise" {d(2)}>{label(836, 46, "393 TESTS · 7 CI JOBS · 14 CONTAINERS", "end", 10.5, TEXT3)}</g>']
for y, name in ((FEAT, "feature"), (DEV, "dev"), (MAIN, "main")):
    parts.append(f'<g class="rise" {d(3)}>{label(44, y + 4, name)}<line x1="{L0}" y1="{y}" x2="{L1}" y2="{y}" {LINE} stroke-width="2"/></g>')
# merges
parts.append(f'<path d="M232 {FEAT} C262 {FEAT} 262 {DEV} 292 {DEV}" fill="none" stroke="{ACCENT}" stroke-opacity=".55" stroke-width="2"/>')
parts.append(f'<path d="M404 {DEV} C434 {DEV} 434 {MAIN} 464 {MAIN}" fill="none" stroke="{ACCENT}" stroke-opacity=".55" stroke-width="2"/>')
for x, y in ((140, FEAT), (190, FEAT), (232, FEAT), (330, DEV), (404, DEV), (520, MAIN)):
    parts.append(f'<circle cx="{x}" cy="{y}" r="5" fill="#0D0B0A" stroke="{ACCENT}" stroke-opacity=".8" stroke-width="2"/>')
# gates
for i, (x, y, text) in enumerate(((262, (FEAT + DEV) / 2, "393 tests"), (434, (DEV + MAIN) / 2, "ML gate"))):
    parts.append(f'<g class="gate" style="animation-delay:{0.9 + i * 1.6:.1f}s">{check(x, y)}'
                 f'{label(x + 14, y + 4, text, size=10.5, fill=TEXT, spacing=.6)}</g>')
# a blocked change: tries to merge into dev and is stopped by the ML gate
parts.append(f'<circle cx="330" cy="{FEAT}" r="5" fill="#0D0B0A" stroke="{TEXT3}" stroke-width="2" stroke-dasharray="2 2"/>')
parts.append(f'<path class="blk" d="M335 {FEAT} C352 {FEAT} 356 {FEAT - 14} 362 {FEAT - 20}" fill="none" stroke="{TEXT3}" stroke-width="2" stroke-dasharray="60" />')
parts.append(f'<g class="blk" style="stroke-dasharray:none">{cross(372, FEAT - 24, 7)}{label(386, FEAT - 20, "blocked: model regression", size=10, spacing=.4)}</g>')
# the change travelling to production
parts.append(f'<circle r="5.5" fill="#FFD3AE" filter="url(#gl)"><animateMotion dur="6s" repeatCount="indefinite" path="{token_path}" '
             f'keyPoints="0;1;1" keyTimes="0;.75;1" calcMode="linear"/><animate attributeName="opacity" values="0;1;1;0;0" '
             f'keyTimes="0;.05;.72;.78;1" dur="6s" repeatCount="indefinite"/></circle>')
parts.append(f'<line x1="{L1}" y1="{MAIN}" x2="648" y2="{MAIN}" stroke="{ACCENT}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="3 5" class="flow"/>')
# production server with heartbeat
sx, sy = 656, 130
parts.append(f'<g class="rise" {d(5)}><rect x="{sx}" y="{sy}" width="180" height="146" rx="14" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".14"/>'
             f'{label(sx + 16, sy + 24, "AZURE · PRODUCTION", size=10, fill=ACCENT)}')
for i in range(3):
    y = sy + 38 + i * 20
    parts.append(f'<rect x="{sx + 16}" y="{y}" width="148" height="12" rx="4" fill="#fff" fill-opacity=".05"/>'
                 f'<circle cx="{sx + 26}" cy="{y + 6}" r="3" fill="{ACCENT}"><animate attributeName="opacity" values="1;.3;1" dur="{1.6 + i * .4:.1f}s" repeatCount="indefinite"/></circle>')
hb = f"M{sx + 16} {sy + 120} h40 l6 -14 l8 26 l7 -22 l5 10 h82"
parts.append(f'<path d="{hb}" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="2"/>'
             f'<path class="hb" d="{hb}" fill="none" stroke="{ACCENT}" stroke-width="2" stroke-linejoin="round" stroke-dasharray="20 40"/>'
             f'{label(sx + 16, sy + 140, "health ✓  ·  auto-rollback", size=9.5, spacing=.4)}</g>')
write("redline", frame(296, "RedLine: release-reliability platform",
      "Branch graph: a change moves from feature to dev to main, passing 393 unit and integration tests and an ML model "
      "validation gate (LLM-as-judge); a change with a model regression is blocked. Releases deploy SHA-tagged Docker images to "
      "Azure with health checks and automatic rollback. 7 CI/CD jobs, 14 production containers, Blast Radius 0-100 risk score per PR. "
      "FastAPI, Kafka (Redpanda), PostgreSQL, Redis, ClickHouse, GitHub Actions, Kubernetes (Helm, KEDA).", "\n".join(parts), css))

# =====================================================================
# BovineGuard: a camera viewfinder, cows crossing (occlusion) with stable IDs, a distress alert
# =====================================================================
VX, VY, VW, VH = 44, 128, 500, 150


def cow(x, y, lying=False):
    if lying:
        return (f'<ellipse cx="{x}" cy="{y + 6}" rx="38" ry="11" fill="{MUTED}"/>'
                f'<ellipse cx="{x + 40}" cy="{y + 1}" rx="10" ry="7" fill="{MUTED}"/>')
    legs = "".join(f'<rect x="{x + dx}" y="{y + 8}" width="4" height="15" rx="2" fill="{MUTED}"/>' for dx in (-24, -14, 14, 22))
    return (f'{legs}<ellipse cx="{x}" cy="{y}" rx="34" ry="15" fill="{MUTED}"/>'
            f'<ellipse cx="{x + 36}" cy="{y - 8}" rx="10" ry="8" fill="{MUTED}"/>'
            f'<ellipse cx="{x - 4}" cy="{y - 3}" rx="10" ry="6" fill="#fff" fill-opacity=".06"/>')


def tracked(x, y, ident, state, lying=False):
    bx, by, bw, bh = x - 44, y - 26, 98, (36 if lying else 54)
    tw = max(bw, int(len(f"{ident} · {state}") * 5.9 + 12))
    return (f'{cow(x, y, lying)}<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="4" fill="none" stroke="{ACCENT}" stroke-width="1.5"/>'
            f'<rect x="{bx}" y="{by - 16}" width="{tw}" height="15" rx="3" fill="{ACCENT}" fill-opacity=".9"/>'
            f'<text class="mono" x="{bx + 5}" y="{by - 5}" font-size="9.5" fill="#14100D">{esc(ident)} · {esc(state)}</text>')


css = (".w1{animation:w1 9s ease-in-out infinite alternate}@keyframes w1{to{transform:translateX(210px)}}"
       ".w2{animation:w2 9s ease-in-out infinite alternate}@keyframes w2{to{transform:translateX(-210px)}}"
       ".scan{animation:scan 4s linear infinite}@keyframes scan{from{transform:translateY(0)}to{transform:translateY(146px)}}"
       ".rec{animation:rec 1.2s steps(2) infinite}@keyframes rec{50%{opacity:0}}")
parts = [head("COMPUTER VISION  ·  DEEP LEARNING", "BovineGuard", ["Keeps each cow's identity through occlusions and flags signs of distress."]),
         f'<g class="rise" {d(3)}><rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="10" fill="#000" fill-opacity=".28" stroke="#fff" stroke-opacity=".10"/>']
for cx, cy, sx_, sy_ in ((VX + 8, VY + 8, 1, 1), (VX + VW - 8, VY + 8, -1, 1), (VX + 8, VY + VH - 8, 1, -1), (VX + VW - 8, VY + VH - 8, -1, -1)):
    parts.append(f'<path d="M{cx} {cy + 14 * sy_} V{cy} H{cx + 14 * sx_}" fill="none" stroke="{ACCENT}" stroke-opacity=".7" stroke-width="2"/>')
parts.append(f'<circle class="rec" cx="{VX + 26}" cy="{VY + 22}" r="4" fill="{ACCENT}"/>{label(VX + 36, VY + 26, "REC  CAM 02", size=9.5)}'
             f'{label(VX + VW - 18, VY + VH - 14, "25 FPS", "end", 9.5)}</g>')
parts.append(f'<clipPath id="vf"><rect x="{VX}" y="{VY}" width="{VW}" height="{VH}" rx="10"/></clipPath><g clip-path="url(#vf)">'
             f'<rect class="scan" x="{VX}" y="{VY}" width="{VW}" height="2" fill="{ACCENT}" fill-opacity=".18"/>'
             f'<g class="w1">{tracked(VX + 90, VY + 82, "ID 01", "foraging")}</g>'
             f'<g class="w2">{tracked(VX + 330, VY + 108, "ID 02", "walking")}</g>'
             f'<g>{tracked(VX + 400, VY + 52, "ID 03", "lying 41s", lying=True)}'
             f'<circle cx="{VX + 470}" cy="{VY + 44}" r="5" fill="{ACCENT}"/><circle class="pulse" cx="{VX + 470}" cy="{VY + 44}" r="5" fill="none" stroke="{ACCENT}" stroke-width="2"/></g></g>')
parts.append(f'<g class="rise" {d(5)}>{label(VX + 4, VY + VH + 16, "IDs survive occlusion: Re-ID gallery matching", size=9.5, spacing=.4)}</g>')
for i, (val, lab, pct) in enumerate((("95.8%", "behaviour accuracy", 95.8), ("98.9%", "re-identification rank-1", 98.9), ("90.6%", "pose mAP@50", 90.6))):
    x, y = 584, 140 + i * 50
    parts.append(f'<g class="rise" {d(6 + i)}><text x="{x}" y="{y + 10}" font-size="22" font-weight="700" fill="{ACCENT}">{val}</text>'
                 f'<text x="{x + 86}" y="{y + 9}" font-size="12" fill="{TEXT3}">{esc(lab)}</text></g>'
                 f'<rect x="{x}" y="{y + 20}" width="252" height="5" rx="2.5" fill="#fff" fill-opacity=".07"/>'
                 f'<rect class="grow" style="animation-delay:{.9 + i * .2:.1f}s" x="{x}" y="{y + 20}" width="{252 * pct / 100:.1f}" height="5" rx="2.5" fill="url(#ac)"/>')
write("bovineguard", frame(306, "BovineGuard: identity-aware cattle welfare monitoring",
      "A barn camera view where tracked cows cross each other and keep their IDs, and a lying cow raises a distress alert. "
      "YOLOv8 detection and pose, ByteTrack tracking, ResNet re-identification, EfficientNetB0 behaviour classification. "
      "95.8% behaviour accuracy, 98.9% re-identification rank-1, 90.6% pose mAP@50.", "\n".join(parts), css))

# =====================================================================
# AcadionAI: tenants -> auth shield -> their own isolated partition; cross-tenant request bounced
# =====================================================================
css = (".bounce{animation:bounce 4s ease-in-out infinite}@keyframes bounce{0%,100%{opacity:.25}45%,60%{opacity:1}}")
schools = [("School A", 150), ("School B", 200), ("School C", 250)]
GX, GY = 392, 200
parts = [head("SAAS BACKEND  ·  MULTI-TENANT", "AcadionAI", ["Many schools, one backend: every request reaches only its own school's data."])]
for i, (name, y) in enumerate(schools):
    parts.append(f'<g class="rise" {d(3 + i)}><rect x="44" y="{y - 17}" width="128" height="34" rx="17" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".14"/>'
                 f'<circle cx="64" cy="{y}" r="5" fill="{ACCENT}" fill-opacity="{1 - i * .25}"/>'
                 f'<text x="78" y="{y + 5}" font-size="13" fill="{TEXT}">{name}</text></g>')
# shield
parts.append(f'<g class="rise" {d(5)}><path d="M{GX} {GY - 46} l38 14 v26 c0 26 -18 42 -38 50 c-20 -8 -38 -24 -38 -50 v-26 z" '
             f'fill="{ACCENT}" fill-opacity=".08" stroke="{ACCENT}" stroke-opacity=".75" stroke-width="1.6"/>'
             f'<text x="{GX}" y="{GY + 2}" text-anchor="middle" font-size="11.5" font-weight="700" fill="{TEXT}">JWT</text>'
             f'<text x="{GX}" y="{GY + 17}" text-anchor="middle" font-size="10" fill="{TEXT2}">+ RBAC</text>'
             f'{label(GX, GY + 74, "role · module · feature", "middle", 9.5, spacing=.3)}</g>')
# partitions
PX = 596
for i, (name, y) in enumerate(schools):
    parts.append(f'<g class="rise" {d(6 + i)}><rect x="{PX}" y="{y - 19}" width="240" height="38" rx="8" fill="#fff" fill-opacity=".035" stroke="#fff" stroke-opacity=".14"/>'
                 f'<ellipse cx="{PX + 22}" cy="{y - 6}" rx="10" ry="3.5" fill="none" stroke="{ACCENT}" stroke-opacity=".8"/>'
                 f'<path d="M{PX + 12} {y - 6} v12 a10 3.5 0 0 0 20 0 v-12" fill="none" stroke="{ACCENT}" stroke-opacity=".8"/>'
                 f'{label(PX + 44, y + 4, "school_id = " + "ABC"[i], size=11, fill=TEXT2, spacing=.4)}'
                 f'<path d="M{PX + 214} {y - 4} v-3 a5 5 0 0 1 10 0 v3" fill="none" stroke="{TEXT3}" stroke-width="1.4"/>'
                 f'<rect x="{PX + 211}" y="{y - 4}" width="16" height="11" rx="2" fill="{TEXT3}"/></g>')
# routes + travelling requests (each school only ever reaches its own partition)
for i, (name, y) in enumerate(schools):
    path = f"M172 {y} C270 {y} 300 {GY} {GX - 40} {GY} M{GX + 40} {GY} C{GX + 110} {GY} {PX - 90} {y} {PX} {y}"
    parts.append(f'<path d="{path}" fill="none" stroke="#fff" stroke-opacity=".10" stroke-width="1.5"/>')
    mp = f"M172 {y} C270 {y} 300 {GY} {GX - 40} {GY} L{GX + 40} {GY} C{GX + 110} {GY} {PX - 90} {y} {PX} {y}"
    parts.append(f'<circle r="4.5" fill="#FFD3AE" filter="url(#gl)"><animateMotion dur="3.6s" begin="{i * 1.2:.1f}s" repeatCount="indefinite" path="{mp}"/></circle>')
# cross-tenant attempt bounced at the shield
parts.append(f'<path d="M172 250 C250 250 300 238 {GX - 46} 226" fill="none" stroke="{TEXT3}" stroke-width="1.4" stroke-dasharray="3 4"/>'
             f'<g class="bounce">{cross(GX - 52, 228, 7)}{label(GX - 64, 212, "cross-tenant request denied", "end", 9.5, spacing=.3)}</g>')
parts.append(f'<g class="rise" {d(9)}>{label(PX, 290, "₹ RAZORPAY · IDEMPOTENT WEBHOOKS", size=10, fill=ACCENT)}</g>')
write("acadionai", frame(306, "AcadionAI: multi-tenant school ERP backend",
      "Requests from several schools pass a JWT authentication and role, module and feature (RBAC) check, and each reaches only its own "
      "data partition scoped by school_id; a cross-tenant request is denied. Layered async FastAPI, SQLAlchemy 2.0, PostgreSQL (Supabase), "
      "Razorpay payments with idempotent webhooks, Redis, Cloudflare R2, Alembic, Docker, Render.", "\n".join(parts), css))

# =====================================================================
# DfM Agent: a mold cross-section that opens and closes, with an undercut and pull direction
# =====================================================================
css = (".cav{animation:cav 4s ease-in-out infinite alternate}@keyframes cav{0%,25%{transform:translateY(0)}75%,100%{transform:translateY(-26px)}}"
       ".cor{animation:cor 4s ease-in-out infinite alternate}@keyframes cor{0%,25%{transform:translateY(0)}75%,100%{transform:translateY(26px)}}"
       ".step{animation:step 6s ease-in-out infinite}@keyframes step{0%,100%{fill-opacity:.35}10%,26%{fill-opacity:1}}")
MX, PL = 466, 176  # mold left edge, parting-line y
parts = [head("2ND PLACE  ·  BOSCH HACKATHON", "DfM Agent",
              ["Checks whether a plastic part can be molded,", "straight from its exact STEP CAD geometry."])]
# medal
parts.append(f'<g class="rise" {d(3)}><circle cx="78" cy="178" r="30" fill="#fff" fill-opacity=".04"/>'
             f'<circle class="shine" cx="78" cy="178" r="30" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
             f'<text x="78" y="182" text-anchor="middle" font-size="18" font-weight="800" fill="{ACCENT}">2nd</text>'
             f'<text class="mono" x="78" y="196" text-anchor="middle" font-size="8" letter-spacing="1.1" fill="{TEXT3}">PLACE</text></g>')
for i, s in enumerate(("Find pull direction", "Detect undercuts", "Generate parting line", "Split core / cavity")):
    y = 160 + i * 26
    parts.append(f'<g class="rise" {d(4 + i)}><text class="mono step" style="animation-delay:{i * 1.5:.1f}s" x="128" y="{y + 4}" font-size="11" fill="{ACCENT}">{i + 1:02d}</text>'
                 f'<text x="154" y="{y + 4}" font-size="13" fill="{TEXT2}">{esc(s)}</text></g>')
parts.append(f'<g class="rise" {d(8)}>{label(128, 272, "pythonOCC · FastAPI · React + Three.js", size=10, spacing=.3)}</g>')
# mold
W_ = 300
part = (f"M{MX + 60} {PL} V{PL - 52} H{MX + 240} V{PL - 22} h16 v10 h-16 V{PL} H{MX + 220} V{PL - 34} H{MX + 80} V{PL} Z")
parts.append(f'<g class="cav"><rect x="{MX}" y="{PL - 96}" width="{W_}" height="96" rx="8" fill="{MUTED}" fill-opacity=".85" stroke="#fff" stroke-opacity=".10"/>'
             f'{label(MX + 12, PL - 78, "CAVITY", size=9.5)}</g>')
parts.append(f'<g class="cor"><rect x="{MX}" y="{PL}" width="{W_}" height="86" rx="8" fill="{MUTED}" fill-opacity=".6" stroke="#fff" stroke-opacity=".10"/>'
             f'<rect x="{MX + 80}" y="{PL - 34}" width="140" height="34" fill="{MUTED}" fill-opacity=".6"/>'
             f'{label(MX + 12, PL + 72, "CORE", size=9.5)}</g>')
parts.append(f'<path d="{part}" fill="{ACCENT}" fill-opacity=".22" stroke="{ACCENT}" stroke-width="1.6" stroke-linejoin="round"/>')
parts.append(f'<line class="flow" x1="{MX - 14}" y1="{PL}" x2="{MX + W_ + 14}" y2="{PL}" stroke="{ACCENT}" stroke-width="1.6" stroke-dasharray="3 6"/>'
             f'{label(MX - 18, PL + 4, "parting line", "end", 9.5, spacing=.3)}')
# undercut marker
ux, uy = MX + 248, PL - 17
parts.append(f'<circle cx="{ux}" cy="{uy}" r="11" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>'
             f'<circle class="pulse" cx="{ux}" cy="{uy}" r="11" fill="none" stroke="{ACCENT}" stroke-width="1.4"/>'
             f'<path d="M{ux + 12} {uy - 8} L{MX + W_ + 8} {PL - 52}" stroke="{ACCENT}" stroke-opacity=".6"/>'
             f'{label(MX + W_ + 10, PL - 56, "undercut", size=9.5, fill=TEXT2, spacing=.3)}')
# pull direction
ax = MX + W_ + 86
parts.append(f'<path d="M{ax} {PL - 30} V{PL - 92} m-6 10 l6 -10 l6 10" fill="none" stroke="{TEXT3}" stroke-width="1.6" stroke-linecap="round"/>'
             f'<path d="M{ax} {PL + 30} V{PL + 84} m-6 -10 l6 10 l6 -10" fill="none" stroke="{TEXT3}" stroke-width="1.6" stroke-linecap="round"/>'
             f'{label(ax, PL + 104, "pull", "middle", 9.5, spacing=.3)}')
write("dfm-agent", frame(306, "DfM Agent: design-for-manufacturability analysis, 2nd place at the Bosch hackathon",
      "A mold cross-section: cavity and core halves open along the generated parting line in the optimal pull direction, and an undercut "
      "that would lock the part is flagged. Works on exact STEP CAD (B-Rep) geometry of injection-molded automotive parts. "
      "pythonOCC/OpenCascade, FastAPI, React, Three.js 3D viewer, PDF/STEP export, LLM tool-calling agent.", "\n".join(parts), css))
print("cards written")
