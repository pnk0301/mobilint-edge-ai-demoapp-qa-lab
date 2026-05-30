
from pathlib import Path
from mobilint_qa import load_cases, summarize, build_review_queue

ROOT = Path(__file__).resolve().parents[1]
rows = load_cases(ROOT / 'data.csv')
summary = summarize(rows)
queue = build_review_queue(rows)

lines = []
lines.append('# Edge AI Demo App System QA Report')
lines.append('')
lines.append('This report uses synthetic data. It does not include Mobilint internal, customer, or hardware data.')
lines.append('')
lines.append('## Summary')
for k, v in summary.items():
    lines.append(f'- {k}: {v}')
lines.append('')
lines.append('## Review Queue - Sample')
for r in queue[:10]:
    lines.append(f"- {r['case_id']} / {r['os']} / {r['model']} / {r['backend']} / {r['scenario']} / {r['review_reason']} / {r['issue_summary']}")
lines.append('')
lines.append('## QA Interpretation')
lines.append('- Validate the same demo scenarios across Windows and Linux.')
lines.append('- Compare CPU and NPU_SDK paths to catch compatibility and performance regressions.')
lines.append('- Send mismatched prediction, low-confidence, latency, thermal, and invalid-input failures to a review queue.')
lines.append('- Document reproducible conditions so engineering teams can triage issues quickly.')

out = ROOT / 'reports' / 'EDGE_AI_QA_REPORT.md'
out.write_text('\n'.join(lines), encoding='utf-8')
print(out)
