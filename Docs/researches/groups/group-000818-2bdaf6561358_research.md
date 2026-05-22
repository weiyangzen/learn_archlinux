# Group Research Trace: `group-000818-2bdaf6561358` (Worker slot 27)

## Scope Summary
This group covers 11 BlueZ shared files centered on:
- BLE advertising payload modeling/parsing/serialization (`ad.c/.h`)
- ATT transport core and protocol constants (`att.c/.h`, `att-types.h`)
- LE Audio protocol definitions and debug tooling (`ascs.h`, `bap-defs.h`, `bap-debug.c/.h`)
- ASHA hearing-aid GATT control helper (`asha.c/.h`)

## Cross-cutting Findings
- Several implementation-level risk points were identified in `ad.c`, `asha.c`, `att.c`, and `bap-debug.c` (allocation checks, type mismatches, return-type mismatches, likely logic bugs).
- Protocol-definition headers (`ascs.h`, `att-types.h`, `bap-defs.h`) are central contracts reused broadly by shared/profile code.
- `att.c` is a high-impact integration point that underpins client/server behavior and robust-caching-related recovery paths.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/bluez/src/shared/ad.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ad.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ascs.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/asha.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/asha.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/att-types.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/att.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/att.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bap-debug.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bap-debug.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bap-defs.h_research.md`
