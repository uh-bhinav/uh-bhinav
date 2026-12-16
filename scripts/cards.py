"""Draws the profile card and the project cards into assets/. Standard library only.
Run:  python3 scripts/cards.py assets"""
import sys
from theme import ACCENT, TEXT, TEXT2, TEXT3, chips, d, esc, flow, frame, header, stats

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"

def write(name, svg):
    with open(f"{OUT}/{name}.svg", "w") as f:
        f.write(svg)

# ---------------- profile card ----------------
body = f"""
<g class="rise" {d(1)}><circle cx="78" cy="84" r="34" fill="#fff" fill-opacity=".05" stroke="{ACCENT}" stroke-opacity=".55"/>
<text x="78" y="95" text-anchor="middle" font-size="28" font-weight="700" fill="{TEXT}">AG</text></g>
<g class="rise" {d(2)}><text x="130" y="80" font-size="32" font-weight="700" fill="{TEXT}" letter-spacing="-.4">Abhinav Gurkar</text>
<text class="mono" x="131" y="103" font-size="12" fill="{TEXT3}">@uh-bhinav · Bangalore, India</text></g>
<g class="rise" {d(3)}><text x="44" y="152" font-size="18" font-weight="600" fill="{ACCENT}">Backend &amp; AI Engineer</text></g>
<g class="rise" {d(4)}><text x="44" y="178" font-size="14.5" fill="{TEXT2}">I build distributed backends that ship machine learning to production.</text></g>
{chips(44, 198, ["Python", "FastAPI", "Kafka", "PostgreSQL", "Docker", "Kubernetes", "PyTorch"], 5)}
<g class="rise" {d(4)}>
<rect x="676" y="52" width="160" height="62" rx="14" fill="#fff" fill-opacity=".04" stroke="#fff" stroke-opacity=".12"/>
<circle cx="700" cy="83" r="5" fill="{ACCENT}"/><circle class="pulse" cx="700" cy="83" r="5" fill="none" stroke="{ACCENT}" stroke-width="2"/>
<text class="mono" x="716" y="76" font-size="10.5" letter-spacing="1.4" fill="{TEXT3}">OPEN TO</text>
<text x="716" y="97" font-size="14" font-weight="600" fill="{TEXT}">Full-time roles</text></g>
"""
write("profile-card", frame(246, "Abhinav Gurkar (uh-bhinav)",
      "Backend and AI engineer in Bangalore, India. Builds distributed backends that ship machine learning to production. "
      "Python, FastAPI, Kafka, PostgreSQL, Docker, Kubernetes, PyTorch. Open to full-time roles.", body))

# ---------------- RedLine ----------------
body = "\n".join([
    header("FLAGSHIP  ·  CI/CD  ·  MLOPS", "RedLine", "Blocks bad code and bad model behaviour before production, then deploys itself to Azure."),
    flow(44, 132, [("Pull request", "feature → dev → main"), ("393 tests", "unit + integration"), ("ML gate", "LLM-as-judge eval"),
                   ("Blast Radius", "risk score 0–100"), ("Deploy", "Azure · auto-rollback")], 140, 23),
    stats(244, [("393", "automated tests"), ("7", "CI/CD pipeline jobs"), ("14", "containers in production"), ("0–100", "risk score on every PR")]),
])
write("redline", frame(290, "RedLine: release-reliability platform",
      "A pull request flows through 393 unit and integration tests, an ML model validation gate (LLM-as-judge), Blast Radius "
      "change-impact risk scoring, then SHA-tagged Docker deploys to Azure with automatic rollback. FastAPI microservices, Kafka "
      "(Redpanda), PostgreSQL, Redis, ClickHouse, GitHub Actions, Kubernetes (Helm, KEDA).", body))

# ---------------- BovineGuard ----------------
bars = []
for i, (lab, pct) in enumerate([("Behaviour accuracy", 95.8), ("Re-identification rank-1", 98.9), ("Pose mAP@50", 90.6)]):
    x, y, bw = 44 + i * 272, 236, 200
    bars.append(f'<g class="rise" {d(10 + i)}><text x="{x}" y="{y}" font-size="12" fill="{TEXT3}">{esc(lab)}</text>'
                f'<text x="{x + bw + 52}" y="{y + 22}" text-anchor="end" font-size="16" font-weight="700" fill="{ACCENT}">{pct}%</text></g>'
                f'<rect x="{x}" y="{y + 12}" width="{bw}" height="8" rx="4" fill="#fff" fill-opacity=".07"/>'
                f'<rect class="grow" style="animation-delay:{0.9 + i * 0.2:.2f}s" x="{x}" y="{y + 12}" width="{bw * pct / 100:.1f}" height="8" rx="4" fill="url(#ac)"/>')
body = "\n".join([
    header("COMPUTER VISION  ·  DEEP LEARNING", "BovineGuard", "Follows individual cows through occlusions in barn video and flags signs of distress."),
    flow(44, 132, [("Camera", "barn video"), ("Detect", "YOLOv8 + pose"), ("Track", "ByteTrack"), ("Re-identify", "ResNet Re-ID"),
                   ("Behaviour", "EfficientNetB0"), ("Alert", "distress flags")], 116, 19.2),
    "\n".join(bars),
])
write("bovineguard", frame(286, "BovineGuard: identity-aware cattle welfare monitoring",
      "Barn video goes through YOLOv8 detection and pose, ByteTrack tracking, ResNet re-identification and an EfficientNetB0 behaviour "
      "classifier, then distress alerts. 95.8% behaviour accuracy, 98.9% re-identification rank-1, 90.6% pose mAP@50.", body))

# ---------------- AcadionAI ----------------
body = "\n".join([
    header("SAAS BACKEND  ·  MULTI-TENANT", "AcadionAI", "School ERP backend: every request is authorised and scoped to one school, end to end."),
    flow(44, 132, [("Request", "REST · async"), ("JWT + RBAC", "role · module · feature"), ("Service", "business logic"),
                   ("Repository", "scoped by school_id"), ("PostgreSQL", "Supabase")], 140, 23),
    chips(44, 222, ["Razorpay · idempotent payments", "Redis · graceful fallback", "Cloudflare R2", "Alembic", "Docker"], 10),
])
write("acadionai", frame(276, "AcadionAI: multi-tenant school ERP backend",
      "Layered async FastAPI backend: request, JWT authentication with role, module and feature authorisation, services, repositories "
      "scoped by school_id, PostgreSQL (Supabase). Razorpay payments with idempotent transactions and webhooks, Redis with graceful "
      "fallback, Cloudflare R2, Alembic, Docker, Render.", body))

# ---------------- DfM Agent ----------------
medal = (f'<g class="rise" {d(3)}><circle cx="792" cy="70" r="34" fill="#fff" fill-opacity=".04"/>'
         f'<circle class="shine" cx="792" cy="70" r="34" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
         f'<text x="792" y="72" text-anchor="middle" font-size="20" font-weight="800" fill="{ACCENT}">2nd</text>'
         f'<text class="mono" x="792" y="88" text-anchor="middle" font-size="8.5" letter-spacing="1.2" fill="{TEXT3}">PLACE</text></g>')
body = "\n".join([
    header("2ND PLACE  ·  BOSCH HACKATHON", "DfM Agent", "Design-for-manufacturability analysis of real STEP CAD files for injection-molded parts."),
    medal,
    flow(44, 132, [("STEP CAD file", "exact B-Rep geometry"), ("Pull direction", "optimised"), ("Undercuts", "detected"),
                   ("Parting line", "generated"), ("Core / cavity", "split + export")], 140, 23),
    chips(44, 222, ["pythonOCC / OpenCascade", "FastAPI", "React · Three.js", "PDF / STEP export", "LLM tool-calling agent"], 10),
])
write("dfm-agent", frame(276, "DfM Agent: design-for-manufacturability analysis, 2nd place at the Bosch hackathon",
      "Reads exact STEP CAD (B-Rep) geometry of injection-molded automotive parts, optimises the mold pull direction, detects undercuts, "
      "generates the parting line and splits core and cavity. pythonOCC/OpenCascade, FastAPI, React, Three.js, PDF/STEP export, "
      "LLM tool-calling agent.", body))
print("cards written")
