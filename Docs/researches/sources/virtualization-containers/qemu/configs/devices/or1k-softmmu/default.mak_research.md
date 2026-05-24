# Research: sources/virtualization-containers/qemu/configs/devices/or1k-softmmu/default.mak

Source group: `group-036123-837d50d97713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/devices/or1k-softmmu/default.mak`

### Purpose
Default per-target device/board configuration stub for QEMU’s `or1k-softmmu` build. It documents optional feature toggles rather than actively setting them.

### Important Symbols / Configuration
- `CONFIG_PCI_DEVICES`
- `CONFIG_TEST_DEVICES`
- `CONFIG_OR1K_SIM`
- `CONFIG_OR1K_VIRT`

All are shown as commented examples with `=n`, meaning this file currently leaves defaults unchanged unless someone explicitly uncomments lines.

### Dependencies
- QEMU build system logic that reads `default.mak` for target-specific config.
- Kconfig/meson/make integration (exact parser path not shown in this snippet) that interprets `CONFIG_*` values.
- Corresponding device/board source code guarded by these symbols.

### Integration Role
Acts as a lightweight override point for OpenRISC (`or1k`) softmmu target defaults. Maintainers can quickly disable classes of devices (PCI/test) or specific boards (`OR1K_SIM`, `OR1K_VIRT`) without editing broader global config.

### Risks / Gotchas
- Because all lines are commented, readers may incorrectly assume these options are disabled when they are not.
- Manual uncommenting in tracked files can cause environment-specific drift across developers/CI.
- Disabling board symbols can break expected test/build coverage for that target.

### Study Notes
- Verify where `default.mak` is merged in the current QEMU build flow and precedence versus other config layers.
- Cross-check whether `or1k-softmmu` board/device defaults are also defined elsewhere to avoid conflicting assumptions.
- If doing reproducible research/builds, capture explicit effective values (not just this template file).

