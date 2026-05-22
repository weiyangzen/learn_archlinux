# Research: `sources/arch-packaging/archiso/archiso/mkarchiso`

## Purpose
`mkarchiso` is the top-level Archiso build orchestrator script. It reads a profile, validates host/tool/profile prerequisites, stages an airootfs with `pacstrap`, configures boot loaders, creates rootfs artifacts (`squashfs`, `ext4+squashfs`, or `erofs`), then emits build outputs for `iso`, `netboot`, and/or `bootstrap` modes.

## Important symbols and configuration
- Core environment and reproducibility setup:
  - `set -e -u`, `umask 0022`, `LC_ALL=C.UTF-8`.
  - `SOURCE_DATE_EPOCH` exported and reused across build date UUIDs and timestamps.
- Primary globals/options:
  - Build selectors: `buildmodes`, `bootmodes`, `airootfs_image_type`.
  - Paths: `work_dir`, `out_dir`, `pacman_conf`, `packages`, `bootstrap_packages`, `pacstrap_dir`, `isofs_dir`.
  - Identity metadata: `iso_name`, `iso_label`, `iso_uuid`, `iso_version`, `iso_publisher`, `iso_application`, `install_dir`, `arch`.
  - Signing: `gpg_key`, `gpg_sender`, `cert_list`.
- Key orchestration functions:
  - `_read_profile`, `_set_overrides`, `_validate_options`, `_build`.
  - `_build_buildmode_iso`, `_build_buildmode_netboot`, `_build_buildmode_bootstrap`.
  - `_build_iso_base` as shared assembly path.
- Image creation:
  - `_mkairootfs_squashfs`, `_mkairootfs_ext4+squashfs`, `_mkairootfs_erofs`.
  - `_mkchecksum`, `_mk_pgp_signature`, `_cms_sign_artifact`.
- Boot setup:
  - BIOS: `_make_bootmode_bios.syslinux`.
  - UEFI/systemd-boot: `_make_bootmode_uefi.systemd-boot`.
  - UEFI/GRUB: `_make_bootmode_uefi.grub`.
  - ISO options: `_add_xorrisofs_options_*` helpers.
- One-time execution guard:
  - `_run_once` with marker files `${work_dir}/${run_once_mode}.${func}` prevents duplicate work between dependent buildmodes.

## Dependencies
- Required binaries vary by mode, checked dynamically in `_validate_requirements_*`:
  - Base: `pacman`, `pacstrap`, `find`, `gzip`, `awk`.
  - ISO/rootfs: `mksquashfs` or `mkfs.erofs` or `mkfs.ext4`/`tune2fs`.
  - UEFI handling: `mkfs.fat`, `mtools` (`mmd`, `mcopy`).
  - GRUB flow: `grub-mkstandalone`.
  - Packaging/media: `xorriso`, `bsdtar` (bootstrap).
  - Signing: `gpg`, `openssl`.
- Profile dependencies:
  - `profiledef.sh` plus mode-specific config trees (`grub/`, `syslinux/`, `efiboot/loader/entries/`) and package lists.

## Integration role in repository
- Serves as the central integration point between profile configuration and output artifact generation.
- Bridges multiple packaging/build steps:
  - Host package manager + `pacstrap` staging.
  - Bootloader config templating via `sed` placeholder substitution.
  - ISO assembly via `xorriso -as mkisofs`.
  - Optional signing for rootfs and netboot artifacts.
- Supports compatibility/deprecation handling for older boot mode names by remapping to current modes.

## Risks and edge cases
- Root-only execution (`EUID == 0`) increases impact of path mistakes despite guardrails.
- Extensive external command reliance means host tooling drift can break builds; mitigated by preflight validation but still operationally fragile.
- Deprecated path support may hide stale profile usage if warnings are ignored.
- Security-sensitive operations depend on correct certificate/key ordering in `cert_list` and valid profile files.
- `realpath` checks reduce traversal risk in permission-setting and skel-copy logic, but profile-defined paths still deserve strict review.

## Study notes
- Execution order is: CLI parse -> profile read -> override resolution -> validation -> per-buildmode build.
- `iso_uuid` is deterministic from `SOURCE_DATE_EPOCH` (`UTC %F-%H-%M-%S-00`) and reused for GRUB search marker file under `/boot/*.uuid`.
- `iso` and `netboot` share most build stages via `_build_iso_base`; netboot then exports subset artifacts and optionally signs kernel/initramfs/ucode.
- Bootmode mixing rule is explicit: `uefi.systemd-boot` and `uefi.grub` are mutually exclusive.
