# Group Research Trace: `group-000815-23a653f1096e`

## Scope Summary
This group covers six BlueZ source files centered on device lifecycle management and its support libraries:
- `device.c` / `device.h`: Device1 implementation, dual-bearer state machine, pairing/discovery/connect flows, storage synchronization.
- `eir.c` / `eir.h`: EIR/AD parsing and OOB generation utilities feeding device metadata.
- `error.c` / `error.h`: standardized D-Bus error construction and errno mapping.

## Cross-File Integration Highlights
- `device.c` consumes `eir` parsed outputs to populate advertisement-related Device1 properties and profile probing hints.
- `device.c` relies on `error` helpers for stable D-Bus failure semantics across connection and pairing methods.
- `device.h`, `eir.h`, and `error.h` define contracts used by surrounding adapter/profile/agent/gatt layers.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/src/device.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/device.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/eir.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/eir.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/error.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/error.h_research.md`
