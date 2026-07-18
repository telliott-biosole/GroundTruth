from projects.gtsdk.src.gtsdk.factory import create_element

def test_create_element() -> None:
    element = create_element("GT-OBJ-1", "TestObject", "GTAO")
    assert element.element_id == "GT-OBJ-1"
