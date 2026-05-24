# Research: sources/virtualization-containers/qemu/configs/devices/ppc-softmmu/default.mak

Source group: `group-036124-620857fe6c8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/configs/devices/ppc-softmmu/default.mak`

### Purpose
Default device/board build configuration template for QEMU’s `ppc-softmmu` target.  
It documents what is enabled by default and provides commented toggles to exclude optional components.

### Important symbols / configuration
- Global optional device gates (commented out, so default behavior applies):
  - `CONFIG_PCI_DEVICES=n`
  - `CONFIG_TEST_DEVICES=n`
- Board-family exclusions (all commented; uncomment to remove from build):
  - Embedded PPC: `CONFIG_E500PLAT`, `CONFIG_MPC8544DS`, `CONFIG_PPC405`, `CONFIG_PPC440`, `CONFIG_VIRTEX`
  - AmigaNG: `CONFIG_AMIGAONE`, `CONFIG_PEGASOS`, `CONFIG_SAM460EX`
  - Mac: `CONFIG_MAC_OLDWORLD`, `CONFIG_MAC_NEWWORLD`
  - PReP: `CONFIG_PREP`

### Dependencies
- Consumed by QEMU’s configure/build machinery that interprets `CONFIG_*` flags for target-specific compilation.
- Effective behavior depends on matching Kconfig/meson/build definitions for these symbols elsewhere in the source tree.

### Integration role
- Acts as the per-target default policy file for `ppc-softmmu` device/board inclusion.
- Serves as a lightweight build-pruning mechanism (mostly by uncommenting `...=n` lines).

### Risks
- Easy to misread: commented lines are documentation/examples, not active settings.
- Excluding board/device groups can silently reduce supported machine coverage if changed without validation.
- Staleness risk if symbol names evolve elsewhere and this file is not updated.

### Study notes
- Verify how this file is loaded in the build path for `ppc-softmmu` (configure/meson stage).
- Cross-check each `CONFIG_*` symbol definition/use sites before changing defaults.
- Treat this as a “negative list template”: uncommenting is the active operation.

