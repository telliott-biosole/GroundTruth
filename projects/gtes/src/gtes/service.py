from __future__ import annotations
from pathlib import Path

def validate_repository(repository: Path) -> dict[str, object]:
    exists = repository.exists() and repository.is_dir()
    return {
        "repository": str(repository),
        "status": "PASS" if exists else "FAIL",
        "checks": {"repository_exists": exists},
    }
