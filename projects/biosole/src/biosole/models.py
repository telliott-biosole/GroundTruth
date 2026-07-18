from __future__ import annotations
from datetime import datetime, timezone
from shared.python.gtsdk_common.models import GroundTruthElement, LifecycleState

class BioSoleParticipant(GroundTruthElement):
    participant_reference: str

def create_participant(element_id: str, participant_reference: str) -> BioSoleParticipant:
    return BioSoleParticipant(
        element_id=element_id,
        element_type="BioSoleParticipant",
        version="0.1.0",
        lifecycle_state=LifecycleState.DRAFT,
        owner="Bio_Sole International Group",
        created_at=datetime.now(timezone.utc),
        provenance_reference="BSIA-001",
        security_classification="Restricted",
        participant_reference=participant_reference,
    )
