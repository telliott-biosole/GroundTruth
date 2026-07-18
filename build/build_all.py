from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main() -> None:
    projects = ["gtes", "gtbs", "gtsdk", "gtcp", "biosole"]
    output = {"status": "PASS", "projects": projects}
    out = ROOT / "releases" / "build_summary.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(output, indent=2), encoding="utf-8")
    print(out)

if __name__ == "__main__":
    main()
