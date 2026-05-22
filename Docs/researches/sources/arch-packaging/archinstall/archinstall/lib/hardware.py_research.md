# Research: sources/arch-packaging/archinstall/archinstall/lib/hardware.py

- Purpose: Hardware/environment introspection for installer decisions (UEFI, CPU vendor, GPU family, VM detection, memory, battery, network types).
- Important symbols/config: `CpuVendor`, `GfxPackage`, `GfxDriver` enums; cached `_SysInfo` collectors (`cpu_info`, `mem_info`, `loaded_modules`, `graphics_devices`); static facade `SysInfo`.
- Dependencies: `/proc`, `/sys`, shell commands (`lspci`, `systemd-detect-virt`), networking helpers.
- Integration role: Influences package selection (microcode/GPU stacks), bootloader paths (UEFI), and feature toggles (e.g., VM logic, accessibility-adjacent assumptions).
- Risks: Host-provided command/file availability assumptions; cached properties can stale if hardware state changes mid-run.
- Study notes: `GfxDriver.gfx_packages()` encodes practical package bundles and is useful when auditing graphics profile defaults.
