# Group Research Trace: `group-000767-b3a05081efdc`

## Scope Summary
This group covers BlueZ client-side control surfaces under `sources/base-system/bluez/client`:
- `main.c`: D-Bus-centric interactive `bluetoothctl` orchestration, command menus, proxy/state management.
- `mgmt.c`: kernel management socket submenu implementation with extensive opcode/event handling.
- `mgmt.h`: exported lifecycle/index API for management submenu integration.

## Cross-File Integration Notes
- `main.c` owns top-level shell lifecycle and adds/removes mgmt submenu through `mgmt_add_submenu()` / `mgmt_remove_submenu()`.
- `mgmt.c` provides the low-level management command plane that complements `main.c`’s D-Bus command plane.
- `mgmt.h` is the narrow contract boundary between the two.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/bluez/client/main.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/mgmt.c_research.md`
- `Docs/researches/sources/base-system/bluez/client/mgmt.h_research.md`

