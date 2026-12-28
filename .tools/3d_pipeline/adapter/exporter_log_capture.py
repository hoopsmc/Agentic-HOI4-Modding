"""Record HOI4 Blender Tools issues and Python warnings from the same export call."""

from __future__ import annotations

import warnings
from typing import Any, Dict, List, Mapping, Optional


def run_captured(pdx: Mapping[str, Any], name: str, *args: Any, **kwargs: Any) -> Dict[str, Any]:
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        result = pdx[name](*args, **kwargs)
    records = [
        {"channel": "python_warnings", "level": "WARNING", "message": f"{w.category.__name__}: {w.message}"}
        for w in caught
    ]
    issues = result.get("issues") if isinstance(result, dict) else None
    captured = isinstance(issues, list) and all(
        isinstance(issue, dict) and issue.get("severity") in ("error", "warning", "info") for issue in issues
    )
    if captured:
        for issue in issues:
            records.append({
                "channel": "hoi4_blender_tools",
                "level": issue["severity"].upper(),
                "message": f"{issue.get('code', 'EXPORT')} at {issue.get('where', 'file')}: {issue.get('message', issue)}",
            })
        if result.get("ok") is not True:
            raise RuntimeError(f"HOI4 Blender Tools refused the export: {issues}")
    return {
        "status": "captured" if captured else "not_captured",
        "reason": None if captured else "HOI4 Blender Tools returned no usable issue list.",
        "channels": ["python_warnings"] + (["hoi4_blender_tools"] if captured else []),
        "records": records,
        "warning_count": sum(item["level"] == "WARNING" for item in records),
        "error_count": sum(item["level"] == "ERROR" for item in records),
    }


def exporter_warnings(report: Dict[str, Any]) -> Optional[List[str]]:
    """Only a successful capture can legitimately return an empty list."""
    if report.get("status") != "captured":
        return None
    return [f"{i['level']}: {i['message']}" for i in report["records"] if i["level"] != "INFO"]
