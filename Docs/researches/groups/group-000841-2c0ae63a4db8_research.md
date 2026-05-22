# Group Research: group-000841-2c0ae63a4db8

## Scope Summary
This group covers BlueZ unit-test sources under `sources/base-system/bluez/unit` focused on profile/protocol regression harnesses and shared test utilities.

- `test-tmap.c`: scripted ATT validation for TMAP client/server role behavior.
- `test-uhid.c`: uHID command/event framing tests with socket emulation and optional privileged device path.
- `test-util.c`: utility macro checks for cleanup attributes and MIN/MAX behavior.
- `test-uuid.c`: UUID parse/format/compare/compress/malformed coverage.
- `test-vcp.c`: extensive conformance-style ATT scripts for VOCS/AICS behavior, including large counter loops.
- `util.c` / `util.h`: shared OBEX test scaffolding and state model used by unit tests.

## Cross-File Integration Notes
- BlueZ tester framework (`tester_add`, `tester_run`) is the common execution spine.
- Most files rely on deterministic byte-level ATT/UHID/OBEX transcript checking.
- `test-vcp.c` is the densest and highest-maintenance artifact due to very large hand-written fixture macros and explicit dependency on default profile states in `src/shared/vcp.c`.

## Risks Across Group
- Handle/order coupling in ATT scripts can produce broad regressions after internal DB changes.
- Large literal macro fixtures are typo-prone and difficult to review.
- Some conformance cases are intentionally disabled pending specific runtime initial states.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/unit/test-tmap.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-uhid.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-util.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-uuid.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-vcp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/util.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/util.h_research.md`
