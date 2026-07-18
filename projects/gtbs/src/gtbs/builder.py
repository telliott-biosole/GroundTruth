from __future__ import annotations
import hashlib, json
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

def build_release(source: Path, output_zip: Path) -> dict[str, object]:
    files = [p for p in sorted(source.rglob("*")) if p.is_file() and p != output_zip]
    manifest = []
    for p in files:
        manifest.append({
            "path": p.relative_to(source).as_posix(),
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
        })
    (source / "generated_manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    with ZipFile(output_zip, "w", ZIP_DEFLATED) as z:
        for p in sorted(source.rglob("*")):
            if p.is_file() and p != output_zip:
                z.write(p, arcname=f"{source.name}/{p.relative_to(source).as_posix()}")
    return {"file_count": len(files), "output": str(output_zip)}
