from projects.biosole.src.biosole.models import create_participant

def test_create_participant() -> None:
    participant = create_participant("BS-OBJ-1", "P-001")
    assert participant.participant_reference == "P-001"
