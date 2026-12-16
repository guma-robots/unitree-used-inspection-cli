"""Command-line interface for unitree-used-inspection-cli."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import List, Optional

from .auditor import audit_inspection_dict, audit_inspection_file, build_template_dict
from .checklist import CHECKLIST_48, DIMENSIONS
from .report import write_html_report, write_json_report, write_markdown_report


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="unitree-used-inspect",
        description="48-point pre-owned Unitree & embodied robot hardware inspection validator (NJ-01..NJ-48).",
    )
    sub = p.add_subparsers(dest="command", required=True)

    p_list = sub.add_parser("list-checks", help="List all 48 official inspection checkpoints (NJ-01..NJ-48).")
    p_list.add_argument("--dimension", choices=sorted(DIMENSIONS), default=None, help="Filter by dimension.")
    p_list.add_argument("--weight", choices=["veto", "core", "cosmetic"], default=None, help="Filter by weight.")
    p_list.add_argument("--json", action="store_true", help="Print checks as JSON.")

    p_tmpl = sub.add_parser("init-template", help="Generate a 48-point inspection JSON template.")
    p_tmpl.add_argument("--model", default="Unitree G1 EDU", help="Robot model label.")
    p_tmpl.add_argument("--unit-id", default="UNIT-G1-001", help="Anonymized unit identifier.")
    p_tmpl.add_argument("--out", type=Path, required=True, help="Output JSON path.")

    p_audit = sub.add_parser("audit", help="Validate an inspection JSON file against all 48 checkpoints & telemetry bounds.")
    p_audit.add_argument("target", type=Path, help="Inspection JSON file path.")
    p_audit.add_argument("--allow-partial", action="store_true", help="Do not reject solely for missing check codes.")
    p_audit.add_argument("--json", dest="json_out", type=Path, default=None, help="Write structured JSON report.")
    p_audit.add_argument("--md", dest="md_out", type=Path, default=None, help="Write Markdown certificate.")
    p_audit.add_argument("--html", dest="html_out", type=Path, default=None, help="Write self-contained HTML5 certificate.")
    p_audit.add_argument("--strict", action="store_true", help="Exit with code 2 if verdict is REJECT.")

    p_demo = sub.add_parser("demo", help="Generate passing and failing sample inspections and audit both.")
    p_demo.add_argument("--out-dir", type=Path, default=Path("./inspection_demo"), help="Output directory.")
    return p


def generate_demo_files(out_dir: Path) -> List[Path]:
    out_dir.mkdir(parents=True, exist_ok=True)
    ok = build_template_dict(model="Unitree G1 EDU", unit_id="G1-EDU-PASS-001")
    ok["checks"]["NJ-29"] = "NA"  # optional dexterous hand marked NA when unequipped

    bad = build_template_dict(model="Unitree Go2 PRO", unit_id="GO2-LOCKED-FAIL-002")
    bad["video_nameplate_date_verified"] = False
    bad["checks"]["NJ-37"] = "FAIL"
    bad["checks"]["NJ-33"] = "FAIL"
    bad["metrics"]["bms_soh_pct"] = 66.5
    bad["metrics"]["cell_delta_mv"] = 84.0
    bad["metrics"]["cloud_unbound"] = False
    bad["metrics"]["declared_sdk_tier"] = "edu_open"
    bad["metrics"]["observed_sdk_tier"] = "basic_only"

    p_ok = out_dir / "sample_g1_edu_pass.json"
    p_bad = out_dir / "sample_go2_fail_locked.json"
    p_ok.write_text(json.dumps(ok, indent=2) + "\n", encoding="utf-8")
    p_bad.write_text(json.dumps(bad, indent=2) + "\n", encoding="utf-8")
    return [p_ok, p_bad]


def main(argv: Optional[List[str]] = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "list-checks":
        items = [
            it
            for it in CHECKLIST_48
            if (args.dimension is None or it.dimension == args.dimension)
            and (args.weight is None or it.weight == args.weight)
        ]
        if args.json:
            print(json.dumps([it.__dict__ for it in items], indent=2, ensure_ascii=False))
        else:
            for it in items:
                print(f"{it.code} [{it.weight:8s}] ({it.dimension:14s}) {it.title} — {it.threshold}")
        return 0

    if args.command == "init-template":
        tmpl = build_template_dict(model=args.model, unit_id=args.unit_id)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(tmpl, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote 48-point template: {args.out}")
        return 0

    if args.command == "demo":
        paths = generate_demo_files(args.out_dir)
        for p in paths:
            res = audit_inspection_file(p)
            print(f"{res.unit_id}: {res.verdict} (Grade {res.condition_grade}, {res.score}/100, findings={len(res.findings)})")
        return 0

    if args.command == "audit":
        res = audit_inspection_file(args.target, strict_completeness=not args.allow_partial)
        print(
            f"48-Pt Audit [{res.unit_id} | {res.model}]: verdict={res.verdict} "
            f"grade={res.condition_grade} score={res.score}/100 "
            f"coverage={res.checks_evaluated}/48 findings={len(res.findings)}"
        )
        for f in res.findings:
            print(f"  - [{f.severity}] {f.code} ({f.dimension}): {f.message}")
        if args.json_out:
            write_json_report(res, args.json_out)
        if args.md_out:
            write_markdown_report(res, args.md_out)
        if args.html_out:
            write_html_report(res, args.html_out)
        if args.strict and res.verdict == "REJECT":
            return 2
        return 0

    return 1
