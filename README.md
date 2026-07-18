# Ground Truth Engineering Monorepo v0.1.0

This monorepo is the production engineering scaffold for:

- GTES — Ground Truth Engineering System validator
- GTBS — Ground Truth Build System
- GTSDK — Ground Truth Software Development Kit
- GTCP — Ground Truth Conformance Platform
- Bio_Sole — flagship Ground Truth reference implementation

## Engineering principles

- The governed repository is authoritative.
- Generated artifacts are derivative outputs.
- Every project must preserve constitutional traceability.
- CI must block releases on critical validation failures.
- Shared contracts must remain versioned and implementation-independent.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
python build/build_all.py
```
