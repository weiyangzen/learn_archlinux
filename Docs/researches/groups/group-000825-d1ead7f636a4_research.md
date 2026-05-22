# Group Research Trace: group-000825-d1ead7f636a4

## Group Summary
This group covers 19 BlueZ `tools/` sources focused on low-level Bluetooth diagnostics, protocol exercisers, emulation-based testers, firmware/vendor utilities, and shell/systemd integration wrappers. The set spans BR/EDR, LE, AVDTP/AVCTP, BNEP, 6LoWPAN, and GATT client/server workflows.

Common patterns across files:
- Direct HCI/L2CAP socket control with BlueZ shared abstractions.
- Event/callback-driven asynchronous flow via `mainloop` or GLib loops.
- Explicit CLI-driven troubleshooting behavior rather than production service logic.
- Several high-impact utilities (address/firmware writes) that require careful operator discipline.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/tools/3dsp.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/6lowpan-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/advtest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/avinfo.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/avtest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bcmfw.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bdaddr.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bluemoon.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bluetooth-logger.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bluetooth-player.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bnep-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/bneptest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btattach.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btconfig.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btgatt-client.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btgatt-server.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btinfo.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btiotest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btmgmt.c_research.md`
