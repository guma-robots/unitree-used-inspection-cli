"""Zero-dependency 48-point pre-owned Unitree & embodied robot hardware inspection validator."""

from .auditor import InspectionAuditResult, audit_inspection_dict, audit_inspection_file, build_template_dict
from .checklist import CHECKLIST_48, DIMENSIONS, InspectionItem, get_check_item

__all__ = [
    "CHECKLIST_48",
    "DIMENSIONS",
    "InspectionAuditResult",
    "InspectionItem",
    "audit_inspection_dict",
    "audit_inspection_file",
    "build_template_dict",
    "get_check_item",
]

__version__ = "1.0.0"
