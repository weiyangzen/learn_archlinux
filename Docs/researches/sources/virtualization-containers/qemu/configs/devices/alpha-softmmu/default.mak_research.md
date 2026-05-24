# Research: sources/virtualization-containers/qemu/configs/devices/alpha-softmmu/default.mak

Source group: `group-036111-4dd5e2da5d83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/devices/alpha-softmmu/default.mak`

### Purpose
Default per-target build configuration stub for QEMU’s `alpha-softmmu` target. It documents optional feature toggles and board-selection exclusions for this architecture-specific softmmu build.

### Important symbols / configuration
- `CONFIG_PCI_DEVICES=n` (commented): if uncommented, disables PCI device support for this target build.
- `CONFIG_TEST_DEVICES=n` (commented): if uncommented, excludes test devices.
- `CONFIG_DP264=n` (commented with spacing variant): if uncommented, removes the `DP264` board from build output.
- Current effective behavior: all listed options remain enabled/included by default because lines are commented.

### Dependencies
- Consumed by QEMU’s build/config system (`*.mak`-driven target configuration).
- Symbol effects depend on upstream Kconfig/Make logic that maps `CONFIG_*` to compiled devices/boards.

### Integration role
- Acts as a target-scoped override point under `configs/devices/alpha-softmmu/`.
- Lets maintainers shrink or specialize `alpha-softmmu` builds without editing global config logic.
- Supports reproducible minimal builds by explicitly disabling device families/boards when needed.

### Risks / caveats
- Comment-only defaults can hide intent; easy to assume a device is disabled when it is actually enabled.
- Disabling broad sets like PCI may break machine definitions or expected guest hardware for Alpha boards.
- Board exclusion (`CONFIG_DP264=n`) can impact tests, docs, or scripts that assume board availability.

### Study notes
- This file is mostly a policy hint template, not an active config change in current form.
- To understand real impact, trace where each `CONFIG_*` symbol is referenced in QEMU build scripts and board/device source registration.
- Useful next comparison: other `*-softmmu/default.mak` files to see architecture-specific deltas in default device policy.

