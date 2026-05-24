# Research: sources/virtualization-containers/qemu/configs/devices/riscv32-softmmu/default.mak

Source group: `group-036126-573798412a7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/configs/devices/riscv32-softmmu/default.mak`

**Purpose**
- Defines default device/board build configuration for QEMU’s `riscv32-softmmu` target.
- Serves as a toggle surface for optional device families and board machines via commented `CONFIG_*` flags.

**Important symbols / configuration**
- `CONFIG_PCI_DEVICES=n` (commented): would disable PCI device support if uncommented.
- `CONFIG_TEST_DEVICES=n` (commented): would disable test-only devices.
- Board toggles (all commented, meaning currently not excluded by this file):
  - `CONFIG_SPIKE=n`
  - `CONFIG_SIFIVE_E=n`
  - `CONFIG_SIFIVE_U=n`
  - `CONFIG_RISCV_VIRT=n`
  - `CONFIG_OPENTITAN=n`
- Comments indicate boards are enabled/selected by default unless explicitly set to `n`.

**Dependencies**
- Consumed by QEMU’s build/config generation flow for the `riscv32-softmmu` target.
- Effective behavior depends on upstream config machinery that interprets `CONFIG_*` variables (not shown in this snippet).

**Integration role**
- Acts as a per-target default policy file in the device config tree.
- Lets maintainers shrink build scope (or feature matrix) by uncommenting selective disables without editing deeper source logic.

**Risks**
- Accidental uncommenting can silently remove machine/device support from builds.
- Disabling key boards (e.g., `RISCV_VIRT`) may break expected CI/test coverage or downstream usage patterns.
- Comment-only defaults can make effective config less obvious unless combined output is inspected.

**Study notes**
- Treat this file as “negative selection” (opt-out) rather than explicit opt-in.
- For impact analysis, trace where these `CONFIG_*` values are merged and emitted into final build artifacts for `riscv32-softmmu`.
- If changing flags, validate resulting target list and runtime machine availability in the built QEMU binary.

