"""JSON, Markdown, and self-contained HTML5 SVG report renderers."""

from __future__ import annotations

import html
import json
from pathlib import Path

from .auditor import InspectionAuditResult
from .checklist import DIMENSIONS


def render_markdown_report(result: InspectionAuditResult) -> str:
    """Render a concise Markdown inspection certificate."""
    lines = [
        f"# 48-Point Pre-Owned Robot Inspection Report — `{result.unit_id}`",
        "",
        f"- **Model**: {result.model}",
        f"- **Verdict**: **{result.verdict}** (Condition Grade: **{result.condition_grade}** · Score: **{result.score}/100**)",
        f"- **Checklist Coverage**: {result.checks_evaluated}/48 ({result.completeness_pct:.1f}%) — "
        f"PASS={result.checks_passed}, WARN={result.checks_warned}, FAIL={result.checks_failed}, NA={result.checks_na}",
        f"- **Reference Standard**: [48-Point Video & Nameplate Standard (`NJ-01..NJ-48`)](https://robotandpet.com/en/guides/48-point-video-inspection.html)",
        "",
        "## Dimension Breakdown",
        "",
        "| Dimension | Score (%) |",
        "|---|---:|",
    ]
    for dkey, dlabel in DIMENSIONS.items():
        lines.append(f"| {dlabel} (`{dkey}`) | {result.dimension_scores.get(dkey, 0.0):.1f}% |")

    lines.extend(["", "## Findings & Veto Triggers", ""])
    if not result.findings:
        lines.append("All 48 inspection checkpoints and quantitative hardware bounds passed with zero findings.")
    else:
        lines.append("| Severity | Code | Dimension | Details |")
        lines.append("|---|---|---|---|")
        for f in result.findings:
            lines.append(f"| **{f.severity}** | `{f.code}` | `{f.dimension}` | {f.message} |")
    lines.append("")
    return "\n".join(lines)


def _render_dim_svg(result: InspectionAuditResult) -> str:
    width, height = 640, 196
    pad_l, pad_r, pad_t = 250, 56, 14
    row_h = 24
    bar_w = width - pad_l - pad_r
    bars = []
    for idx, (dkey, dlabel) in enumerate(DIMENSIONS.items()):
        y = pad_t + idx * row_h
        val = result.dimension_scores.get(dkey, 0.0)
        bw = max(0.0, min(1.0, val / 100.0)) * bar_w
        color = "#10b981" if val >= 90 else ("#f59e0b" if val >= 70 else "#ef4444")
        bars.append(
            f'<text x="{pad_l - 10}" y="{y + 14}" text-anchor="end" fill="#cbd5e1" font-size="11">{html.escape(dlabel)}</text>'
            f'<rect x="{pad_l}" y="{y + 3}" width="{bar_w}" height="14" rx="4" fill="#1e293b"/>'
            f'<rect x="{pad_l}" y="{y + 3}" width="{bw:.1f}" height="14" rx="4" fill="{color}"/>'
            f'<text x="{pad_l + bar_w + 8}" y="{y + 14}" fill="#e2e8f0" font-size="11">{val:.0f}%</text>'
        )
    return (
        f'<svg viewBox="0 0 {width} {height}" width="100%" height="{height}" '
        f'style="background:#0f172a;border-radius:10px;border:1px solid #1e293b">'
        + "".join(bars)
        + "</svg>"
    )


def render_html_report(result: InspectionAuditResult) -> str:
    """Render a standalone zero-CDN HTML5 inspection certificate."""
    badge_bg = {"PASS": "#065f46", "CONDITIONAL": "#92400e", "REJECT": "#991b1b"}.get(result.verdict, "#334155")
    svg = _render_dim_svg(result)
    rows = ""
    for f in result.findings:
        col = "#f87171" if f.severity in ("VETO", "FAIL") else "#fbbf24"
        rows += (
            f"<tr><td style='color:{col};font-weight:700'>{html.escape(f.severity)}</td>"
            f"<td><code>{html.escape(f.code)}</code></td>"
            f"<td>{html.escape(f.dimension)}</td>"
            f"<td>{html.escape(f.message)}</td></tr>"
        )
    if not rows:
        rows = "<tr><td colspan='4' style='color:#34d399'>All 48 checks and quantitative bounds passed.</td></tr>"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>48-Point Inspection Report — {html.escape(result.unit_id)}</title>
<style>
  body {{ font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif; background:#020617; color:#e2e8f0; margin:0; padding:24px; }}
  .wrap {{ max-width:980px; margin:0 auto; }}
  .head {{ display:flex; justify-content:space-between; align-items:flex-start; gap:16px; flex-wrap:wrap; margin-bottom:20px; }}
  .badge {{ padding:8px 14px; border-radius:999px; font-weight:700; color:#fff; background:{badge_bg}; }}
  .card {{ background:#0b1120; border:1px solid #1e293b; border-radius:12px; padding:18px; margin-bottom:18px; }}
  .kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(150px,1fr)); gap:12px; margin-bottom:18px; }}
  .kpi {{ background:#0f172a; border:1px solid #1e293b; border-radius:10px; padding:12px; }}
  .lbl {{ color:#94a3b8; font-size:12px; }}
  .val {{ font-size:22px; font-weight:700; margin-top:4px; }}
  table {{ width:100%; border-collapse:collapse; font-size:13px; }}
  th, td {{ text-align:left; padding:8px; border-bottom:1px solid #1e293b; }}
  th {{ color:#94a3b8; }}
  a {{ color:#38bdf8; }}
</style>
</head>
<body>
<div class="wrap">
  <div class="head">
    <div>
      <h1 style="margin:0 0 6px">48-Point Used Robot Inspection Certificate</h1>
      <p style="margin:0;color:#94a3b8">Unit: <code>{html.escape(result.unit_id)}</code> · Model: <strong>{html.escape(result.model)}</strong></p>
    </div>
    <div class="badge">{html.escape(result.verdict)} · Grade {html.escape(result.condition_grade)} · {result.score}/100</div>
  </div>
  <div class="kpis">
    <div class="kpi"><div class="lbl">Coverage</div><div class="val">{result.checks_evaluated}/48</div></div>
    <div class="kpi"><div class="lbl">Passed</div><div class="val" style="color:#34d399">{result.checks_passed}</div></div>
    <div class="kpi"><div class="lbl">Warned</div><div class="val" style="color:#fbbf24">{result.checks_warned}</div></div>
    <div class="kpi"><div class="lbl">Failed</div><div class="val" style="color:#f87171">{result.checks_failed}</div></div>
  </div>
  <div class="card">
    <h3 style="margin-top:0">7-Dimension Verification Breakdown</h3>
    {svg}
  </div>
  <div class="card">
    <h3 style="margin-top:0">Findings &amp; Veto Audit</h3>
    <table><thead><tr><th>Severity</th><th>Code</th><th>Dimension</th><th>Message</th></tr></thead><tbody>{rows}</tbody></table>
  </div>
  <p style="color:#64748b;font-size:12px">
    Protocol reference: <a href="https://robotandpet.com/en/guides/48-point-video-inspection.html">JiFuBao 48-Pt Inspection Standard</a> ·
    <a href="https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench">HF 48-Pt Valuation Benchmark</a> ·
    <a href="https://www.lllrobots.com/en/guides/">GUMA Robots Answer Hub</a>
  </p>
</div>
</body>
</html>
"""


def write_json_report(result: InspectionAuditResult, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result.to_dict(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def write_markdown_report(result: InspectionAuditResult, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_markdown_report(result), encoding="utf-8")


def write_html_report(result: InspectionAuditResult, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(render_html_report(result), encoding="utf-8")
