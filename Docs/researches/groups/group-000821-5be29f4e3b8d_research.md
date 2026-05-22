# Group Research Trace: group-000821-5be29f4e3b8d

Worker slot: 2
Scope: BlueZ shared Bluetooth stack modules for GATT DB/server/client helpers, GMAP profile support, HCI transport/crypto helpers, and HFP AT/session engine.

## Group summary
- `gatt-db.*` defines the central in-memory attribute database, async read/write completion model, service notifications, and hash support.
- `gatt-helpers.*` provides client-side ATT procedure orchestration and result iterators.
- `gatt-server.*` binds ATT request handling to database semantics with permission/security enforcement and prepare/execute write logic.
- `gmap.*` adds profile-specific GMAP client/server convenience over generic GATT APIs.
- `hci.*` and `hci-crypto.*` provide low-level controller command/event transport and LE crypto helpers.
- `hfp.*` provides both HFP gateway and hands-free AT processing plus SLC and call-state management.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-db.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-db.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-helpers.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-helpers.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gatt-server.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gmap.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/gmap.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hci-crypto.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hci-crypto.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hci.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hci.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hfp.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/shared/hfp.h_research.md`

## Notes
All manifest files were read locally and covered. No binary/unreadable files were present in this manifest.
