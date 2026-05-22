# Research: sources/base-system/bluez/doc/bluetoothctl-mgmt.rst

- Purpose: Large command reference for the mgmt submenu that talks directly to kernel Bluetooth Management API.
- Important symbols/config: Covers controller state toggles, discovery/pairing/security, OOB, key loading, UUID/class, advertising instances (legacy/extended), PHY/appearance, experimental features, sysconfig, device flags.
- Dependencies: Kernel mgmt socket support, controller feature support, privilege/net-admin context, and address-type correctness.
- Integration role: Power-user/diagnostic plane mirroring kernel-level mgmt operations that underpin higher-level daemon behavior.
- Risks: Bypasses normal D-Bus mediation; conflicting with `bluetoothd` or issuing unsupported combinations can yield unstable/undefined behavior.
- Study notes: This file is breadth-heavy; group commands by domain (pairing, adv, PHY, experimental) before operational use.
