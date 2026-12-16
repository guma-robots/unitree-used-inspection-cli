"""Comprehensive pytest suite for unitree-used-inspection-cli."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from unitree_used_inspection import (
    CHECKLIST_48,
    audit_inspection_dict,
    audit_inspection_file,
    build_template_dict,
    get_check_item,
)
from unitree_used_inspection.cli import generate_demo_files, main as cli_main
from unitree_used_inspection.report import render_html_report, render_markdown_report


def test_checklist_has_48_unique_items():
    assert len(CHECKLIST_48) == 48
    codes = [it.code for it in CHECKLIST_48]
    assert len(set(codes)) == 48
    assert codes[0] == "NJ-01"
    assert codes[-1] == "NJ-48"
    assert get_check_item("NJ-37").weight == "veto"


def test_clean_unit_passes_grade_s():
    payload = build_template_dict(model="Unitree G1 EDU", unit_id="G1-001")
    res = audit_inspection_dict(payload)
    assert res.verdict == "PASS"
    assert res.condition_grade == "S"
    assert res.score == 100
    assert res.checks_evaluated == 48
    assert res.findings == []


def test_cloud_lock_and_sdk_mismatch_trigger_reject():
    payload = build_template_dict(model="Unitree Go2 PRO", unit_id="GO2-999")
    payload["metrics"]["cloud_unbound"] = False
    payload["metrics"]["declared_sdk_tier"] = "edu_open"
    payload["metrics"]["observed_sdk_tier"] = "basic_only"
    res = audit_inspection_dict(payload)
    assert res.verdict == "REJECT"
    assert res.condition_grade == "REJECT"
    codes = {f.code for f in res.findings}
    assert "NJ-37" in codes
    assert "NJ-39" in codes


def test_bms_soh_tiers_and_cell_delta_veto():
    cond = build_template_dict()
    cond["metrics"]["bms_soh_pct"] = 78.0
    cond["metrics"]["battery_cycles"] = 340
    res_cond = audit_inspection_dict(cond)
    assert res_cond.verdict == "CONDITIONAL"
    assert res_cond.condition_grade in ("B", "C")

    bad = build_template_dict()
    bad["metrics"]["bms_soh_pct"] = 68.5
    bad["metrics"]["cell_delta_mv"] = 62.0
    res_bad = audit_inspection_dict(bad)
    assert res_bad.verdict == "REJECT"
    assert any(f.code == "NJ-32" and f.severity == "VETO" for f in res_bad.findings)
    assert any(f.code == "NJ-33" and f.severity == "VETO" for f in res_bad.findings)


def test_missing_checks_rejected_when_strict():
    payload = build_template_dict()
    del payload["checks"]["NJ-48"]
    res_strict = audit_inspection_dict(payload, strict_completeness=True)
    assert res_strict.verdict == "REJECT"
    assert res_strict.missing_codes == ["NJ-48"]

    res_partial = audit_inspection_dict(payload, strict_completeness=False)
    assert res_partial.verdict == "PASS"


def test_optional_na_allowed_and_mandatory_veto_na_rejected():
    ok = build_template_dict()
    ok["checks"]["NJ-29"] = "NA"
    assert audit_inspection_dict(ok).verdict == "PASS"

    bad = build_template_dict()
    bad["checks"]["NJ-20"] = "NA"
    assert audit_inspection_dict(bad).verdict == "REJECT"


def test_cli_demo_audit_and_reports(tmp_path: Path):
    paths = generate_demo_files(tmp_path)
    assert len(paths) == 2

    res_ok = audit_inspection_file(paths[0])
    assert res_ok.verdict == "PASS"

    json_out = tmp_path / "r.json"
    md_out = tmp_path / "r.md"
    html_out = tmp_path / "r.html"

    rc_ok = cli_main(["audit", str(paths[0]), "--strict", "--json", str(json_out), "--md", str(md_out), "--html", str(html_out)])
    assert rc_ok == 0
    assert json.loads(json_out.read_text(encoding="utf-8"))["verdict"] == "PASS"
    assert "48-Point" in md_out.read_text(encoding="utf-8")
    assert "<svg" in html_out.read_text(encoding="utf-8")

    rc_bad = cli_main(["audit", str(paths[1]), "--strict"])
    assert rc_bad == 2

    tmpl_out = tmp_path / "tmpl.json"
    assert cli_main(["init-template", "--model", "Unitree B2", "--out", str(tmpl_out)]) == 0
    assert len(json.loads(tmpl_out.read_text(encoding="utf-8"))["checks"]) == 48
    assert cli_main(["list-checks", "--weight", "veto"]) == 0
    assert "Dimension Breakdown" in render_markdown_report(res_ok)
    assert "48-Point Used Robot Inspection Certificate" in render_html_report(res_ok)
