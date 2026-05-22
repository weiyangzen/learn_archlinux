# Research: sources/base-system/bluez/doc/btmgmt.rst

- Purpose: Man page for `btmgmt`, the interactive kernel management socket tool.
- Important symbols/config: Options include index selection, monitor mode, timeout, init script; commands delegated to `bluetoothctl-mgmt(1)` and monitor command set.
- Dependencies: Kernel mgmt socket, appropriate privileges (net-admin often required), and coexistence with bluetoothd.
- Integration role: Scriptable/interactive low-level management front-end for controller operations.
- Risks: Direct mgmt use is explicitly discouraged for normal applications due to potential unexpected behavior.
- Study notes: Automation section (here-doc and init script) is important for reproducible regression tests.
