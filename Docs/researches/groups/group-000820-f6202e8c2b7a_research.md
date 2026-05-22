# Group Research: group-000820-f6202e8c2b7a (Worker slot 70)

## Group Summary
This group covers BlueZ shared-layer components for trace logging (`btsnoop`), profile modules (`CCP`, `CSIP`), security primitives (`crypto`, `ecc`), management bootstrap (`gap`), and the core asynchronous GATT client engine. Together, these files show the dependency chain from low-level ATT/GATT transport and cryptography up to profile-specific state handling.

## Cross-File Integration Notes
- `gatt-client.[ch]` is the central async request/notification/discovery substrate used by `ccp.c` and `csip.c`.
- `crypto.[ch]` and `ecc.[ch]` provide Bluetooth security primitives consumed by higher layers (directly or via callbacks in profile code).
- `gap.[ch]` prepares controller capabilities and identity context outside of GATT profile flows.
- `btsnoop.[ch]` is orthogonal logging infrastructure for Bluetooth packet capture/replay.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/src/shared/btsnoop.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/btsnoop.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ccp.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ccp.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/crypto.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/csip.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/csip.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ecc.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/ecc.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gap.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gap.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-client.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-client.h_research.md`
