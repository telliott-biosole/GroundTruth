# Monorepo Architecture

Shared constitutional contracts live in `shared/`.

Each platform remains independently testable:

- GTES validates.
- GTBS builds.
- GTSDK enables implementation.
- GTCP assesses conformance.
- Bio_Sole implements the reference architecture.

No project may redefine shared constitutional contracts locally.
