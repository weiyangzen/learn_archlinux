# Group Research Trace: `group-000836-d5c4f8e18157`

## Group summary
This group covers BlueZ unit-level AVRCP/AVCTP/AVDTP protocol stack components plus a daemon-stub and AVCTP test harness. The files define protocol constants and APIs (`*.h`), transport/session engines (`avctp.c`, `avdtp.c`), AVRCP protocol codec/dispatcher (`avrcp-lib.c`), HAL bridge/service orchestration (`avrcp.c`), and support test scaffolding (`btd.c`, `test-avctp.c`).

## Cross-file integration observations
- `avrcp-lib.c` builds directly on `avctp.c` APIs for AV/C vendor and browsing PDUs.
- `avrcp.c` bridges HAL IPC <-> `avrcp-lib` callbacks and request APIs, with SDP-based feature negotiation.
- `avdtp.c` is independent from AVRCP files but follows similar GLib-driven queued request/state-machine design patterns.
- `btd.c` exists only to satisfy unit-test linkage for daemon globals/functions.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/unit/avctp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avctp.h_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avdtp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avdtp.h_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avrcp-lib.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avrcp-lib.h_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avrcp.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/avrcp.h_research.md`
- `Docs/researches/sources/base-system/bluez/unit/btd.c_research.md`
- `Docs/researches/sources/base-system/bluez/unit/test-avctp.c_research.md`
