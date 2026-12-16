"""Deterministic 48-point hardware inspection & telemetry evaluator."""

from __future__ import annotations

import json
import math
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from .checklist import CHECKLIST_48, DIMENSIONS, InspectionItem


@dataclass
class InspectionFinding:
    """Single defect, veto trigger, or warning found during inspection audit."""

    code: str
    severity: str  # "VETO" | "FAIL" | "WARN"
    dimension: str
    message: str


@dataclass
class InspectionAuditResult:
    """Complete structured evaluation of a pre-owned robot inspection record."""

    unit_id: str
    model: str
    verdict: str  # "PASS" | "CONDITIONAL" | "REJECT"
    condition_grade: str  # "S" | "A" | "B" | "C" | "REJECT"
    score: int
    completeness_pct: float
    checks_evaluated: int
    checks_passed: int
    checks_warned: int
    checks_failed: int
    checks_na: int
    missing_codes: List[str]
    dimension_scores: Dict[str, float]
    findings: List[InspectionFinding] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "schema": "guma_used_48pt_audit/v1",
            "unit_id": self.unit_id,
            "model": self.model,
            "verdict": self.verdict,
            "condition_grade": self.condition_grade,
            "score": self.score,
            "completeness_pct": round(self.completeness_pct, 1),
            "checks_evaluated": self.checks_evaluated,
            "checks_passed": self.checks_passed,
            "checks_warned": self.checks_warned,
            "checks_failed": self.checks_failed,
            "checks_na": self.checks_na,
            "missing_codes": self.missing_codes,
            "dimension_scores": self.dimension_scores,
            "findings": [asdict(f) for f in self.findings],
            "metadata": self.metadata,
        }


def build_template_dict(model: str = "Unitree G1 EDU", unit_id: str = "UNIT-DEMO-001") -> Dict[str, Any]:
    """Build a ready-to-fill 48-point inspection JSON template."""
    return {
        "unit_id": unit_id,
        "model": model,
        "inspector": "certified-inspector",
        "inspected_date": "2026-12-16",
        "video_nameplate_date_verified": True,
        "metrics": {
            "bms_soh_pct": 94.0,
            "cell_delta_mv": 14.0,
            "battery_cycles": 28,
            "frame_symmetry_mm": 0.6,
            "zero_offset_deg": 0.3,
            "symmetric_current_diff_pct": 4.2,
            "burnin_minutes": 35,
            "three_sn_match": True,
            "cloud_unbound": True,
            "declared_sdk_tier": "edu_open",
            "observed_sdk_tier": "edu_open",
        },
        "checks": {item.code: "PASS" for item in CHECKLIST_48},
    }


def _finite_float(val: Any) -> Optional[float]:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        return None
    f = float(val)
    return f if math.isfinite(f) else None


def audit_inspection_dict(
    payload: Dict[str, Any],
    *,
    strict_completeness: bool = True,
) -> InspectionAuditResult:
    """Evaluate a 48-point inspection JSON payload and return verdict + grade."""
    if not isinstance(payload, dict):
        raise ValueError("Inspection payload must be a JSON object")

    unit_id = str(payload.get("unit_id") or "unknown-unit")
    model = str(payload.get("model") or "unknown-model")
    raw_checks = payload.get("checks") or {}
    if not isinstance(raw_checks, dict):
        raise ValueError("`checks` field must be a mapping of NJ-01..NJ-48 -> status")

    metrics = payload.get("metrics") or {}
    if not isinstance(metrics, dict):
        raise ValueError("`metrics` field must be a JSON object")

    findings: List[InspectionFinding] = []
    missing_codes: List[str] = []
    dim_pts: Dict[str, List[float]] = {k: [] for k in DIMENSIONS}

    passed = warned = failed = na_cnt = evaluated = 0
    veto_triggered = False

    def _add_finding(code: str, severity: str, dim: str, msg: str) -> None:
        nonlocal veto_triggered
        if severity == "VETO":
            veto_triggered = True
        findings.append(InspectionFinding(code=code, severity=severity, dimension=dim, message=msg))

    # 1. Per-item NJ-01..NJ-48 status evaluation
    valid_statuses = {"PASS", "WARN", "FAIL", "NA"}
    for item in CHECKLIST_48:
        raw_val = raw_checks.get(item.code)
        if raw_val is None:
            missing_codes.append(item.code)
            if strict_completeness:
                _add_finding(
                    item.code,
                    "VETO" if item.weight == "veto" else "FAIL",
                    item.dimension,
                    f"Missing required {item.weight} check {item.code} ({item.title})",
                )
                dim_pts[item.dimension].append(0.0)
            continue

        status = str(raw_val).strip().upper()
        if status not in valid_statuses:
            raise ValueError(f"Invalid status {raw_val!r} for {item.code}; expected PASS/WARN/FAIL/NA")

        evaluated += 1
        if status == "NA":
            if not item.optional and item.weight == "veto":
                failed += 1
                _add_finding(item.code, "VETO", item.dimension, f"Mandatory veto check {item.code} cannot be NA")
                dim_pts[item.dimension].append(0.0)
            else:
                na_cnt += 1
                dim_pts[item.dimension].append(1.0)
            continue

        if status == "PASS":
            passed += 1
            dim_pts[item.dimension].append(1.0)
        elif status == "WARN":
            warned += 1
            if item.weight == "veto":
                _add_finding(item.code, "VETO", item.dimension, f"Veto item {item.code} ({item.title}) marked WARN")
                dim_pts[item.dimension].append(0.0)
            else:
                _add_finding(item.code, "WARN", item.dimension, f"{item.code} ({item.title}) flagged WARN")
                dim_pts[item.dimension].append(0.6)
        else:  # FAIL
            failed += 1
            sev = "VETO" if item.weight == "veto" else "FAIL"
            _add_finding(item.code, sev, item.dimension, f"{item.code} ({item.title}) FAILED ({item.threshold})")
            dim_pts[item.dimension].append(0.0)

    # 2. Quantitative hardware telemetry cross-checks
    if payload.get("video_nameplate_date_verified") is False:
        _add_finding(
            "NJ-36",
            "VETO",
            "ownership_sdk",
            "Real-machine nameplate + handwritten date video verification failed or missing",
        )

    if metrics.get("three_sn_match") is False:
        _add_finding("NJ-36", "VETO", "ownership_sdk", "Physical nameplate / OS / invoice serial numbers do not match")

    if metrics.get("cloud_unbound") is False:
        _add_finding("NJ-37", "VETO", "ownership_sdk", "Official app/cloud binding not cleared (activation/rental lock risk)")

    decl_sdk = str(metrics.get("declared_sdk_tier") or "").strip().lower()
    obs_sdk = str(metrics.get("observed_sdk_tier") or "").strip().lower()
    if decl_sdk and obs_sdk and decl_sdk != obs_sdk:
        _add_finding(
            "NJ-39",
            "VETO",
            "ownership_sdk",
            f"SDK2 tier mismatch: declared={decl_sdk!r} vs observed={obs_sdk!r}",
        )

    soh = _finite_float(metrics.get("bms_soh_pct"))
    if soh is not None:
        if soh < 70.0:
            _add_finding("NJ-32", "VETO", "battery", f"BMS SOH {soh:.1f}% < 70.0% minimum threshold (battery swap required)")
        elif soh < 85.0:
            _add_finding("NJ-32", "WARN", "battery", f"BMS SOH {soh:.1f}% in 70-84.9% conditional aging tier")

    delta_mv = _finite_float(metrics.get("cell_delta_mv"))
    if delta_mv is not None and delta_mv > 50.0:
        _add_finding("NJ-33", "VETO", "battery", f"Battery cell delta {delta_mv:.1f} mV > 50.0 mV threshold")

    cycles = _finite_float(metrics.get("battery_cycles"))
    if cycles is not None and cycles > 300.0:
        _add_finding("NJ-31", "WARN", "battery", f"High battery cycle count ({int(cycles)} > 300): apply aging discount")

    sym_mm = _finite_float(metrics.get("frame_symmetry_mm"))
    if sym_mm is not None and sym_mm > 2.0:
        _add_finding("NJ-02", "VETO", "structural", f"Frame symmetry deviation {sym_mm:.2f} mm > 2.0 mm limit")

    zero_deg = _finite_float(metrics.get("zero_offset_deg"))
    if zero_deg is not None and abs(zero_deg) > 1.0:
        _add_finding("NJ-09", "FAIL", "actuators", f"Joint zero offset {zero_deg:.2f} deg > +-1.0 deg limit")

    cur_diff = _finite_float(metrics.get("symmetric_current_diff_pct"))
    if cur_diff is not None and cur_diff > 15.0:
        _add_finding("NJ-13", "FAIL", "actuators", f"Symmetric actuator current delta {cur_diff:.1f}% > 15.0% limit")

    burnin_min = _finite_float(metrics.get("burnin_minutes"))
    if burnin_min is not None and burnin_min < 30.0:
        _add_finding("NJ-47", "VETO", "dynamic_burnin", f"Burn-in duration {burnin_min:.1f} min < 30.0 min mandatory floor")

    # 3. Aggregate scores & condition grade
    dim_scores: Dict[str, float] = {}
    for dkey, pts in dim_pts.items():
        dim_scores[dkey] = round((sum(pts) / len(pts) * 100.0) if pts else 0.0, 1)

    total_items = len(CHECKLIST_48)
    completeness_pct = (evaluated / total_items) * 100.0
    raw_score = (sum(dim_scores.values()) / len(dim_scores)) if dim_scores else 0.0
    # Deduct extra penalty for quantitative findings not already deducted in check matrix
    quant_warns = sum(1 for f in findings if f.severity == "WARN")
    quant_fails = sum(1 for f in findings if f.severity in ("FAIL", "VETO"))
    score = max(0, min(100, int(round(raw_score - quant_warns * 2.0 - max(0, quant_fails - failed) * 8.0))))

    if veto_triggered or failed > 0 or (strict_completeness and missing_codes):
        verdict = "REJECT"
        grade = "REJECT"
    elif warned > 0 or quant_warns > 0:
        verdict = "CONDITIONAL"
        grade = "B" if score >= 82 else "C"
    else:
        verdict = "PASS"
        if score >= 97 and (cycles is None or cycles <= 50) and (soh is None or soh >= 90.0):
            grade = "S"
        elif score >= 90:
            grade = "A"
        else:
            grade = "B"

    return InspectionAuditResult(
        unit_id=unit_id,
        model=model,
        verdict=verdict,
        condition_grade=grade,
        score=score,
        completeness_pct=completeness_pct,
        checks_evaluated=evaluated,
        checks_passed=passed,
        checks_warned=warned,
        checks_failed=failed,
        checks_na=na_cnt,
        missing_codes=missing_codes,
        dimension_scores=dim_scores,
        findings=findings,
        metadata={
            "inspector": payload.get("inspector"),
            "inspected_date": payload.get("inspected_date"),
            "video_nameplate_date_verified": payload.get("video_nameplate_date_verified"),
            "metrics": metrics,
        },
    )


def audit_inspection_file(path: Path, *, strict_completeness: bool = True) -> InspectionAuditResult:
    """Load an inspection JSON file and evaluate all 48 checkpoints."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    return audit_inspection_dict(payload, strict_completeness=strict_completeness)
