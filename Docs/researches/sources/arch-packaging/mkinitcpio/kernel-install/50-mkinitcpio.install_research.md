# Research: sources/arch-packaging/mkinitcpio/kernel-install/50-mkinitcpio.install

## Purpose
`50-mkinitcpio.install` is a `kernel-install` plugin script that conditionally invokes `mkinitcpio` during kernel `add` operations to generate either an initramfs (`bls` layout) or a unified kernel image path (`uki` layout workflow), depending on environment variables set by `kernel-install`.

## Important Symbols and Config
- `COMMAND="${1:?}"`: required first positional argument; only `add` is handled.
- `KERNEL_VERSION="${2:?}"`: required kernel version argument (currently assigned for interface compatibility).
- `ENTRY_DIR_ABS="$3"`: required entry directory argument (kept for contract compatibility).
- `KERNEL_IMAGE="$4"`: kernel image path used for `mkinitcpio -k` and optional `--kernelimage`.
- `KERNEL_INSTALL_INITRD_GENERATOR`: gates execution; exits unless value is `mkinitcpio` (default fallback is `mkinitcpio`).
- `KERNEL_INSTALL_LAYOUT`: dispatches behavior:
  - `bls`: emits initrd to `$KERNEL_INSTALL_STAGING_AREA/initrd`.
  - `uki`: either emits initrd (if another UKI generator is selected) or builds UKI output at `$KERNEL_INSTALL_STAGING_AREA/uki.efi`.
  - other values: no-op exit.
- `KERNEL_INSTALL_UKI_GENERATOR`: when `uki` layout is active, controls whether this script builds UKI directly or only stages initrd.
- `KERNEL_INSTALL_VERBOSE`: enables `mkinitcpio -v` and logs expanded command.
- `GENERATOR_CMD`: array-form command assembly (safer quoting than string eval).
- `BLS_ARGS`: reusable initrd output args `(-g "$KERNEL_INSTALL_STAGING_AREA/initrd")`.

## Dependencies
- Runtime dependency on `bash` features (`[[ ]]`, arrays, arithmetic `(( ))`, `case`).
- Runtime dependency on `mkinitcpio` binary and a working kernel image path.
- Relies on `kernel-install`-provided environment (`KERNEL_INSTALL_*`) and positional argument contract.

## Integration Role
- Installed under `lib/kernel/install.d` (as configured in Meson) and executed by `kernel-install` during lifecycle events.
- Designed to be layout-aware and cooperate with alternative generators by short-circuiting when generator selection does not target mkinitcpio.
- Uses `--nopost` to avoid post hooks here, suggesting post-processing is handled elsewhere in the packaging/boot pipeline.

## Risks
- Silent no-op on unsupported `COMMAND`/`KERNEL_INSTALL_LAYOUT` can hide configuration mistakes.
- Assumes staging environment variables are present and valid; missing or malformed paths may cause `mkinitcpio` failures late.
- UKI branch behavior depends on `KERNEL_INSTALL_UKI_GENERATOR`; misconfiguration may generate initrd when UKI was expected, or vice versa.

## Study Notes
- Script prioritizes compatibility with `kernel-install` plugin API by accepting all standard positional parameters even when some are currently unused.
- Array-based command construction and explicit branching reduce shell injection and quoting hazards.
- This file is an execution control point for Arch kernel artifact generation when systemd `kernel-install` is in use.
