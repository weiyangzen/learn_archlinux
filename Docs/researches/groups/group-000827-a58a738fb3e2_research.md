# Group Research Trace: group-000827-a58a738fb3e2

## Scope summary
This group covers 10 BlueZ `tools/` artifacts centered on legacy HCI admin CLIs (`hciconfig`, `hcitool`), helper generators (`hcieventmask`, `hcisecfilter`, `hwdb`), firmware conversion (`hex2hcd`), HID-to-HCI switching (`hid2hci` + udev rules), LE beacon testing (`ibeacon`), and ioctl regression testing (`ioctl-tester`).

Key cross-cutting findings:
- The tooling mix is strongly legacy/low-level, relying on direct HCI ioctl and raw command/event sockets.
- LE support appears in both old utility paths (`hcitool`, `hciconfig`) and newer shared-mainloop style (`ibeacon`).
- `hid2hci` + `hid2hci.rules` form a mechanism/policy pair for vendor-specific mode switching.
- `ioctl-tester` is the most modern quality gate, using emulation to validate kernel ioctl contracts.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/tools/hciconfig.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hcieventmask.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hcisecfilter.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hcitool.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hex2hcd.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hid2hci.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hid2hci.rules_research.md`
- `Docs/researches/sources/base-system/bluez/tools/hwdb.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/ibeacon.c_research.md`
- `Docs/researches/sources/base-system/bluez/tools/ioctl-tester.c_research.md`
