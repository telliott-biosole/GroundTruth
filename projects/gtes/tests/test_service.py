from pathlib import Path
from projects.gtes.src.gtes.service import validate_repository

def test_validate_repository(tmp_path: Path) -> None:
    result = validate_repository(tmp_path)
    assert result["status"] == "PASS"
