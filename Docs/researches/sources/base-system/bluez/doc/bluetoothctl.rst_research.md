# Research: sources/base-system/bluez/doc/bluetoothctl.rst

- Purpose: Top-level manual for `bluetoothctl(1)` interactive shell and common adapter/device operations.
- Important symbols/config: Global flags (`-a`, `-e`, `-m`, `-t`) and core commands (`list/show/select/devices/power/scan/pair/agent/connect/disconnect/info/bearer`), plus pointers to all submenus.
- Dependencies: Broad D-Bus surface (`org.bluez.Adapter`, `Device`, `AgentManager`, `LEAdvertisingManager`, etc.) and daemon/controller runtime state.
- Integration role: Main operator interface spanning discovery, pairing, trust/block policy, profile connection, and submenu entry points.
- Risks: Commands have contextual defaults (current controller/device) that can cause accidental operations on wrong targets.
- Study notes: In automation, explicitly select controller/device and avoid relying on implicit current selection.
