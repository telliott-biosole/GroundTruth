from __future__ import annotations

def assess(validation_status: str, health_index: int) -> str:
    if validation_status == "PASS" and health_index >= 90:
        return "Certified"
    if validation_status != "FAIL" and health_index >= 70:
        return "Certified with Conditions"
    return "Not Certified"
