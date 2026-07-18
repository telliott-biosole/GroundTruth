from __future__ import annotations
from datetime import datetime, timezone
from shared.python.gtsdk_common.models import GroundTruthElement, LifecycleState

def create_element(element_id: str, element_type: str, owner: str) -> GroundTruthElement:
    return GroundTruthElement(
        element_id=element_id,
        element_type=element_type,
        version="0.1.0",
        lifecycle_state=LifecycleState.DRAFT,
        owner=owner,
        created_at=datetime.now(timezone.utc),
        provenance_reference="GTSDK",
        security_classification="Internal",
    )
