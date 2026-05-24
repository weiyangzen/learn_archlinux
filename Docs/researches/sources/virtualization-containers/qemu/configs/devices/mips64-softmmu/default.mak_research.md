# Research: sources/virtualization-containers/qemu/configs/devices/mips64-softmmu/default.mak

Source group: `group-036120-c64b334c7a83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/devices/mips64-softmmu/default.mak`

### Purpose
Defines the default device/build configuration entrypoint for QEMU’s `mips64-softmmu` target by layering target-specific defaults on top of shared MIPS softmmu settings.

### Important symbols / configuration
- `include ../mips-softmmu/common.mak`
  - Pulls in the shared MIPS softmmu baseline configuration.
- `# CONFIG_JAZZ=n` (commented)
  - Optional exclusion flag for the JAZZ board.
  - As commented, it is inactive; default board selection behavior remains unchanged.

### Dependencies
- Directly depends on:
  - `../mips-softmmu/common.mak` (relative include path).
- Indirect behavior depends on whatever board/device defaults and toggles are defined in that included file and downstream build scripts that consume `CONFIG_*` flags.

### Integration role
- Acts as a thin target-level overlay in QEMU’s device config stack.
- Lets maintainers override/trim board set for `mips64-softmmu` without duplicating shared MIPS config logic.
- Fits into build-time configuration resolution for device/board compilation scope.

### Risks / pitfalls
- Relative include fragility: directory moves/renames can break config resolution.
- Commented toggles are easy to miss; intended exclusions won’t apply unless explicitly uncommented.
- Divergence risk if target-specific exclusions are added here without synchronized rationale/tests across related MIPS targets.

### Study notes
- Trace what `common.mak` enables first; this file mostly delegates.
- To understand effective board set, inspect:
  1. Included `common.mak`
  2. Any higher-level make/config generation logic consuming `default.mak`
  3. Board-level `CONFIG_*` handling for `mips64-softmmu`.

