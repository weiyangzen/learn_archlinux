# Group Research Trace: `group-000819-56ea2ee1eb05`

## Scope Summary
This group covers BlueZ shared Bluetooth audio/control modules in `sources/base-system/bluez/src/shared/`:
- BAP core implementation and API (`bap.c`, `bap.h`).
- BASS implementation and API (`bass.c`, `bass.h`).
- Battery smoothing helper (`battery.c`, `battery.h`).
- Bluetooth Tester Protocol transport and protocol definitions (`btp.c`, `btp.h`).

The files form a layered split between:
- Rich stateful audio profile orchestration (BAP/BASS).
- Small utility logic (battery filter).
- Test/control transport protocol surface (BTP).

## Cross-File Integration Notes
- `bap.c` and `bass.c` are callback-heavy, queue-driven state engines built on the same shared ATT/GATT/util primitives.
- `bap.h`/`bass.h` expose opaque handles + callback registration patterns consistent with BlueZ shared APIs.
- `btp.c`/`btp.h` are independent from BAP/BASS runtime but relevant for exercising these services in test environments.
- `battery.c` is isolated utility logic with no GATT coupling.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/src/shared/bap.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bap.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bass.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/bass.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/battery.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/battery.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/btp.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/btp.h_research.md`
