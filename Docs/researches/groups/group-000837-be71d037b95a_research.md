# Group Research Trace: group-000837-be71d037b95a

## Group Summary
This group covers BlueZ unit tests focused on protocol conformance and shared utility correctness across AVDTP, AVRCP, BASS, battery smoothing, CRC, cryptography, ECC, and EIR/AD parsing. Most files are deterministic vector/script harnesses that emulate peer traffic over local socketpairs or ATT IO scripts and assert exact byte-level behavior.

## Cross-File Integration Notes
- `test-avdtp.c` and `test-avrcp.c` are large TP-style protocol matrices; both use scripted PDU arrays and callback-driven state machines.
- `test-bass.c` uses ATT/GATT scripting and CCC state emulation to validate server-side BASS behavior.
- `test-crypto.c`, `test-ecc.c`, `test-crc.c` provide vector-heavy correctness checks for security/integrity primitives.
- `test-eir.c` validates parser correctness with real captures and encoding edge cases, then cross-checks against `bt_ad` API behavior.
- `test-battery.c` targets behavior smoothing/heuristic correctness for charge-report streams.

## Risks Across Group
- Large raw-byte fixture tables are precise but hard to maintain and easy to regress during manual edits.
- Several tests branch logic by literal test-name strings; renaming can silently alter behavior.
- Coverage is broad but mostly deterministic; randomized/fuzz edge coverage is limited outside ECC random pair loop.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/unit/test-avdtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-avrcp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-bass.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-battery.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-crc.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-ecc.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-eir.c_research.md`
