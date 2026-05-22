# Group Research: group-000840-66f1f22bf1a9 (worker slot 10)

## Scope Summary
This group covers 11 BlueZ unit test source files under `sources/base-system/bluez/unit/`, focused on protocol-level and utility-level validation.

- Heavy protocol suites: Mesh crypto (`test-mesh-crypto.c`), SDP (`test-sdp.c`), RAP (`test-rap.c`), MICP/MICS (`test-micp.c`), MGMT (`test-mgmt.c`).
- Utility/component suites: queue, ring buffer, tester harness, textfile helper, profile sorting, BLE MIDI conversion.
- Common integration pattern: scripted byte-level I/O over local socket abstractions plus GLib/tester assertion frameworks.

## Cross-File Observations
- `src/shared/tester` is central for most files; `test-mgmt.c` uniquely uses GLib `g_test_*` directly.
- Several suites encode conformance transcripts with hardcoded binary payloads; these are powerful but brittle when protocol details or attribute layouts shift.
- Some tests explicitly document current limitations (disabled or approximated scenarios), which is important when interpreting “pass” as full spec compliance.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/unit/test-mesh-crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-mgmt.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-micp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-midi.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-profile.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-queue.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-rap.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-ringbuf.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-sdp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-textfile.c_research.md`
