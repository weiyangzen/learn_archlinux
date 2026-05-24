# Research: sources/virtualization-containers/qemu/configs/devices/ppc64-softmmu/default.mak

Source group: `group-036125-915f8fabfb4c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/configs/devices/ppc64-softmmu/default.mak`

### Purpose
Defines the default device/board build configuration baseline for QEMU’s `ppc64-softmmu` target, primarily by reusing the 32-bit PowerPC softmmu defaults and documenting optional board exclusions.

### Important symbols / configuration
- `include ../ppc-softmmu/default.mak`
  - Pulls in the default config from the 32-bit PPC softmmu target.
- Commented toggles:
  - `# CONFIG_POWERNV=n`
  - `# CONFIG_PSERIES=n`
  - These indicate board configs are enabled by default; uncommenting would explicitly disable those boards from build selection.

### Dependencies
- Direct dependency on `../ppc-softmmu/default.mak` for inherited defaults.
- Implicit dependency on QEMU’s Kconfig/Make-based config resolution for `CONFIG_*` symbols.

### Integration role
- Acts as a thin target-specific overlay in QEMU’s config tree.
- Ensures `ppc64-softmmu` inherits broad PPC board coverage while allowing maintainers to opt out of specific boards (`POWERNV`, `PSERIES`) without editing shared base files.

### Risks / caveats
- Hidden inheritance risk: most effective defaults come from the included 32-bit file, so behavior changes may be non-obvious when only reading this file.
- Drift risk: if `ppc-softmmu/default.mak` changes significantly, `ppc64-softmmu` behavior may change unintentionally.
- Commented disable flags can be misunderstood as active settings; they are documentation/placeholders unless uncommented.

### Study notes
- For accurate target behavior, read this file together with `sources/virtualization-containers/qemu/configs/devices/ppc-softmmu/default.mak`.
- Verify where `CONFIG_POWERNV` and `CONFIG_PSERIES` are consumed in board registration/build scripts to understand compile-time impact.

