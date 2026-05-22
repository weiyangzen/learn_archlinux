# Group Research Trace: group-000778-6828d73e49a8

## Scope summary
This group covers eight BlueZ Bluetooth qualification documents under `sources/base-system/bluez/doc/qualification`, spanning:
- PTS result ledgers: `gatt-pts`, `gavdp-pts`, `hid-pts`, `hogp-pts`.
- ICS/PICS capability declarations: `gavdp-pics`, `hid-pics`, `hogp-pics`, `hsp-pics`.

The files collectively encode conformance claims (`TSPC_*` selections with `M/O/C.x` constraints) and evidence of tested behavior (PASS matrices tied to PTS builds and minimum kernel/BlueZ versions).

## Group-level observations
- Qualification docs consistently state tested baseline as oldest known pass without backports.
- PTS files are operator-runbook-heavy and rely on manual synchronization with prompts.
- ICS/PICS files are declarative and condition-dense; they are sensitive to role changes.
- Main recurring tooling dependencies are `bluetoothctl`, `btgatt-client`, `btgatt-server`, `btmgmt`, plus PTS/UHID environments.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/doc/qualification/gatt-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/gavdp-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/gavdp-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/hid-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/hid-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/hogp-pics.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/hogp-pts.rst_research.md`
- `Docs/researches/sources/base-system/bluez/doc/qualification/hsp-pics.rst_research.md`
