# Group Research Trace: group-000782-1e4718aab71a

## Scope Summary
This group covers the BlueZ emulator subsystem centered on controller/host emulation, transport frontends (VHCI, server, serial), LE radio simulation, and SMP security flows.

## Key Architectural Takeaways
- `bthost.c` and `smp.c` form the protocol/secure-session core for host-side behavior.
- `hciemu.c` composes VHCI central + socket-bridged client peers for deterministic test topologies.
- `le.c` + `phy.c` implement a lightweight LE controller and pseudo-air medium for advertising/scan scenarios.
- `server.c` and `serial.c` expose alternative ingress paths for external tooling.

## Per-File Docs Written
- `Docs/researches/sources/base-system/bluez/emulator/bthost.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/bthost.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/hciemu.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/hciemu.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/hfp.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/le.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/le.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/main.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/phy.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/phy.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/serial.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/serial.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/server.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/server.h_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/smp.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/vhci.c_research.md`
- `Docs/researches/sources/base-system/bluez/emulator/vhci.h_research.md`

## Notes
All manifest files were read locally and documented with purpose, key symbols/config, dependencies, integration role, risks, and study notes.
