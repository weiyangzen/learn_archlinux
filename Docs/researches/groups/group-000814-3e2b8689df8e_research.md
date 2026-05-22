# Group Research Trace: group-000814-3e2b8689df8e

## Scope summary
This group covers BlueZ daemon core adapter contracts plus LE advertising, advertisement monitor offload, agent handling, battery/provider plumbing, bearer interfaces, D-Bus helpers, and service/policy/linker configuration artifacts.

## Cross-file integration highlights
- `adapter.h` and `btd.h` define major shared contracts and global options consumed by most implementation files in this group.
- `advertising.c` and `adv_monitor.c` are parallel subsystems: both translate external D-Bus objects into kernel mgmt operations and maintain async state machines.
- `agent.c`, `battery.c`, and `bearer.c` each expose D-Bus interfaces and bridge them to device/adapter internals with queue/timer based lifecycle handling.
- `dbus-common.*` provides foundational marshalling/connection utilities reused throughout the set.
- `bluetooth.conf`, `bluetooth.service.in`, and `bluetooth.ver` define runtime permissioning, service hardening, and symbol visibility boundaries.

## Per-file research docs written
- `Docs/researches/sources/base-system/bluez/src/adapter.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/adv_monitor.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/adv_monitor.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/advertising.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/advertising.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/agent.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/agent.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/backtrace.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/backtrace.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/battery.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/battery.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/bearer.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/bearer.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/bluetooth.conf_research.md`
- `Docs/researches/sources/base-system/bluez/src/bluetooth.service.in_research.md`
- `Docs/researches/sources/base-system/bluez/src/bluetooth.ver_research.md`
- `Docs/researches/sources/base-system/bluez/src/btd.h_research.md`
- `Docs/researches/sources/base-system/bluez/src/dbus-common.c_research.md`
- `Docs/researches/sources/base-system/bluez/src/dbus-common.h_research.md`
