# Research: sources/virtualization-containers/qemu/configs/devices/mips64el-softmmu/default.mak

Source group: `group-036121-fd6895dc6a44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/configs/devices/mips64el-softmmu/default.mak`

### Purpose
Defines the default device/board build configuration entry point for the `mips64el-softmmu` QEMU target, primarily by inheriting shared MIPS softmmu defaults.

### Important symbols / configuration
- `include ../mips-softmmu/common.mak`
  - Pulls in the common MIPS softmmu configuration baseline.
- Commented optional exclusions:
  - `CONFIG_FULOONG=n`
  - `CONFIG_LOONGSON3V=n`
  - `CONFIG_JAZZ=n`
  - `CONFIG_MIPS_BOSTON=n`
- The comment indicates these boards are currently enabled by default unless explicitly set to `n`.

### Dependencies
- Hard dependency on relative include file: `../mips-softmmu/common.mak`.
- Functional dependency on QEMU’s build-system convention where `CONFIG_*` toggles control board/device compilation.

### Integration role
- Acts as a thin target-specific overlay in the device config tree.
- Integrates with QEMU’s make-based configuration pipeline for `mips64el-softmmu`, delegating most logic to shared MIPS config and allowing board-level pruning when needed.

### Risks
- Relative include fragility: directory layout changes can silently break inherited defaults.
- Easy to misread current behavior: commented `CONFIG_*=n` lines are inactive, so boards remain included unless uncommented.
- Board-pruning changes here can reduce test/build coverage for affected machine targets.

### Study notes
- To understand effective config, inspect `../mips-softmmu/common.mak` next; this file alone is declarative and minimal.
- Treat this file as a policy switchpoint (what to exclude), not as the source of core MIPS target feature definitions.

