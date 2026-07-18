from projects.gtcp.src.gtcp.assessment import assess

def test_assessment() -> None:
    assert assess("PASS", 100) == "Certified"
    assert assess("FAIL", 100) == "Not Certified"
