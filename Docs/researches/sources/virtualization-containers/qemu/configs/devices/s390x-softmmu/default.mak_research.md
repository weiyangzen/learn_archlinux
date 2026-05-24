# Research: sources/virtualization-containers/qemu/configs/devices/s390x-softmmu/default.mak

Source group: `group-036129-9bb49b3b8e78`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/configs/devices/s390x-softmmu/default.mak`

### Purpose
Defines default device/build feature toggles for the QEMU `s390x-softmmu` target.  
This file is mostly a policy surface for what device-related configs are included unless explicitly disabled.

### Important symbols / configuration
Commented `CONFIG_*=n` lines indicate **optional features that can be disabled** by uncommenting:
- `CONFIG_TERMINAL3270`
- `CONFIG_VFIO_AP`
- `CONFIG_VFIO_CCW`
- `CONFIG_VIRTIO_PCI`
- `CONFIG_WDT_DIAG288`
- `CONFIG_PCIE_DEVICES`

Board selection note:
- `CONFIG_S390_CCW_VIRTIO=n` is commented with guidance that boards are selected by default, and this can be uncommented to exclude that board from build.

### Dependencies and coupling
- Implicitly coupled to QEMU’s Kconfig/Make-style build configuration processing for `s390x-softmmu`.
- Symbols reference subsystems/devices (VFIO AP/CCW, virtio-pci, PCIe devices, watchdog, 3270 terminal) that must exist elsewhere in the source tree/build system.

### Integration role
Acts as a target-specific default override layer for device inclusion in `s390x-softmmu`; likely consumed during configure/build to determine compiled feature set.

### Risks / gotchas
- Easy to misread commented lines as active disables; they are currently inactive comments.
- Disabling `VIRTIO_PCI`/`PCIE_DEVICES` can remove broad functionality and break expected guest/device scenarios.
- Disabling board config (`S390_CCW_VIRTIO`) may exclude default machine support unexpectedly.

### Study notes
- Treat this as a “knob list” for minimal/custom builds.
- When auditing feature availability for `s390x-softmmu`, check this file alongside the corresponding Kconfig symbol definitions and target build manifests.

