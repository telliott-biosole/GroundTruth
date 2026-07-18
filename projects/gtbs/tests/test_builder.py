from pathlib import Path
from projects.gtbs.src.gtbs.builder import build_release

def test_build_release(tmp_path: Path) -> None:
    source = tmp_path / "repo"
    source.mkdir()
    (source / "a.txt").write_text("x")
    result = build_release(source, tmp_path / "release.zip")
    assert result["file_count"] >= 1
