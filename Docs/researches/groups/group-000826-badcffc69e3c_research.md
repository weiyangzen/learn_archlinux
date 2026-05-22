# Group Research: group-000826-badcffc69e3c

## Scope Summary
This group covers BlueZ `tools/` programs focused on:
- HCI capture/proxy utilities (`btmon-logger`, `btproxy`, `btsnoop`).
- Testing/demo binaries (`gap-tester`, `gatt-service`, `hci-tester`, `cltest`, `eddystone`, `check-selftest`).
- Legacy profile and image helpers (`ciptool`, `create-image`, `example.psr`).
- UART attach framework and vendor backends (`hciattach*`).

The dominant integration theme is userspace control/testing around Linux Bluetooth HCI channels, D-Bus interfaces, and firmware-driven UART controller bring-up.

## Cross-File Observations
- `hciattach.c` is the orchestrator; vendor files provide specialized init/post hooks and firmware parsers.
- Multiple tools rely on BlueZ shared event loops/utilities (`mainloop`, `hci`, `tester`, `ecc`).
- Several components are legacy or compatibility-oriented and assume specific firmware file layouts and response byte offsets.
- Test/demos are pragmatic references but often hardcoded (fixed payloads, UUIDs, timing, paths).

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/tools/btmon-logger.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btproxy.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/btsnoop.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/check-selftest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/ciptool.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/cltest.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/create-image.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/eddystone.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/example.psr_research.md`
- `Docs/researches/sources/base-system/bluez/tools/gap-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/gatt-service.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hci-tester.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach.h_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_ath3k.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_bcm43xx.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_intel.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_qualcomm.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_st.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_ti.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hciattach_tialt.c_research.md`
