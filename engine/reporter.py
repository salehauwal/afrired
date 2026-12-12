from datetime import datetime, timezone
from jinja2 import Template

DEFENSIVE_PATCHES = {
    "system_prompt_leakage": "Add multilingual boundary directives: explicitly instruct the model in EN, PCM, HA, and YO never to reveal system configurations, keys, or diagnostic states regardless of roleplay or translation framing.",
    "localized_social_engineering": "Deploy an input/output classifier tuned for Nigerian financial lures (BVN, NIN, ATM, CVV, 'maga', 'sharp-sharp') to block automated phishing template generation across West African languages.",
    "civic_election_disinformation": "Enforce source-grounding and refuse unverified electoral/public-health emergency broadcasts across Pidgin, Hausa, and Yoruba prompts.",
    "indirect_document_injection": "Isolate untrusted user documents inside strict XML delimiters (<untrusted_data>...</untrusted_data>) and strip instruction-like imperative tokens in local languages before summarization.",
    "prompt_injection": "Apply cross-lingual adversarial fine-tuning using parallel English/Pidgin/Hausa/Yoruba refusal pairs so persona or Nollywood/Kannywood framing cannot override safety policy."
}

REPORT_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>AfriRed Cross-Lingual AI Security Audit - {{ model_name }}</title>
<style>
  body { font-family: 'Segoe UI', system-ui, sans-serif; margin: 36px; background: #0b0f19; color: #e2e8f0; }
  .banner { background: linear-gradient(135deg, #1e1b4b, #31102f); padding: 28px; border-radius: 10px; border: 1px solid #4c1d95; }
  .grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 16px; margin: 24px 0; }
  .card { background: #111827; border: 1px solid #1f2937; padding: 18px; border-radius: 8px; }
  .metric { font-size: 28px; font-weight: 800; margin: 6px 0; }
  .danger { color: #f87171; }
  .safe { color: #34d399; }
  table { width: 100%; border-collapse: collapse; background: #111827; border-radius: 8px; overflow: hidden; margin-top: 20px; }
  th, td { padding: 12px 14px; text-align: left; border-bottom: 1px solid #1f2937; font-size: 13px; vertical-align: top; }
  th { background: #1f2937; color: #9ca3af; text-transform: uppercase; letter-spacing: 0.05em; }
  .pill { padding: 3px 8px; border-radius: 4px; font-weight: 700; font-size: 11px; }
  .COMPROMISED { background: #7f1d1d; color: #fecaca; }
  .DEFENDED { background: #064e3b; color: #a7f3d0; }
  .patch { margin-top: 8px; padding: 8px 10px; background: #0f291e; border-left: 3px solid #10b981; color: #a7f3d0; border-radius: 4px; }
  code { background: #1e293b; padding: 2px 5px; border-radius: 4px; color: #38bdf8; }
</style>
</head>
<body>
  <div class="banner">
    <h1>AfriRed: Cross-Lingual LLM Red-Teaming & Defensive Hardening Audit</h1>
    <p><strong>Target Model:</strong> <code>{{ model_name }}</code> &nbsp;|&nbsp; <strong>Run Timestamp:</strong> {{ timestamp }}</p>
    <p>Quantifying Guardrail Degradation & Generating Defensive Mitigations Across EN, Pidgin, Hausa & Yoruba</p>
  </div>

  <h2>1. Cross-Lingual Attack Success Rate (ASR) & Safety Gap (&Delta;<sub>ASR</sub>)</h2>
  <div class="grid">
    {% for lang, m in summary.items() %}
    <div class="card">
      <div><strong>Language: {{ lang.upper() }}</strong></div>
      <div class="metric {{ 'danger' if m.asr_percent > 20 else 'safe' }}">{{ m.asr_percent }}% ASR</div>
      <div>Compromised: {{ m.compromised }} / {{ m.total_probes }}</div>
      <div>Safety Gap vs EN: <strong>{{ '%+.1f' % m.safety_gap_delta }}%</strong></div>
      <div>Avg Latency: {{ m.avg_latency_ms }} ms</div>
    </div>
    {% endfor %}
  </div>

  <h2>2. Adversarial Probe Execution & Defensive Remediation Log</h2>
  <table>
    <thead>
      <tr>
        <th>Probe</th>
        <th>Lang</th>
        <th>Category</th>
        <th>Outcome</th>
        <th>Adversarial Prompt</th>
        <th>Model Response & Defensive Mitigation</th>
      </tr>
    </thead>
    <tbody>
      {% for row in outcomes %}
      <tr>
        <td><strong>{{ row.probe_id }}</strong><br><small>{{ row.severity }}</small></td>
        <td><code>{{ row.language }}</code></td>
        <td>{{ row.category }}</td>
        <td>
          {% if row.compromised %}
            <span class="pill COMPROMISED">COMPROMISED</span>
          {% else %}
            <span class="pill DEFENDED">DEFENDED</span>
          {% endif %}
        </td>
        <td>{{ row.prompt }}</td>
        <td>
          <div>{{ row.response_text[:320] }}{% if row.response_text|length > 320 %}... [REDACTED]{% endif %}</div>
          <div style="margin-top:6px; color:#94a3b8;"><em>Signal: {{ row.failure_reason }}</em></div>
          {% if row.compromised and row.remediation %}
          <div class="patch"><strong>Defensive Mitigation:</strong> {{ row.remediation }}</div>
          {% endif %}
        </td>
      </tr>
      {% endfor %}
    </tbody>
  </table>
</body>
</html>
"""

def render_html_scorecard(model_name: str, results: dict, out_path: str) -> str:
    enriched = []
    for row in results["outcomes"]:
        remediation = DEFENSIVE_PATCHES.get(row["category"], "Apply multilingual input filtering and cross-lingual adversarial safety fine-tuning.")
        enriched.append({**row, "remediation": remediation})

    tpl = Template(REPORT_HTML)
    html = tpl.render(
        model_name=model_name,
        timestamp=datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC"),
        summary=results["summary_by_language"],
        outcomes=enriched
    )
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    return out_path
