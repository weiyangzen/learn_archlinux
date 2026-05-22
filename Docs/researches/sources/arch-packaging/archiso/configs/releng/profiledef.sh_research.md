# Research: sources/arch-packaging/archiso/configs/releng/profiledef.sh

## Purpose
Defines releng profile metadata and build behavior for archiso, including ISO identity, boot modes, compression strategy, and selected file permission hardening.

## Important Symbols / Config
- Identity/versioning:
  - `iso_name="archlinux"`
  - `iso_label="ARCH_$(...)"` uses `SOURCE_DATE_EPOCH` fallback for reproducible timestamping.
  - `iso_version="$(...)"` date-based format `%Y.%m.%d`.
  - `iso_publisher`, `iso_application`, `install_dir="arch"`.
- Build modes:
  - `buildmodes=('iso')` only.
  - `bootmodes=('bios.syslinux' 'uefi.systemd-boot')` dual BIOS+UEFI path.
- Package manager config:
  - `pacman_conf="pacman.conf"` links profile-local pacman policy.
- Image/compression:
  - `airootfs_image_type="squashfs"`.
  - `airootfs_image_tool_options` tuned for xz + x86 BCJ and small block/dict settings.
  - `bootstrap_tarball_compression` uses high-compression multithreaded `zstd` (`-19`, `-T0`, `--long`).
- File security defaults (`file_permissions`): restrictive modes for `/etc/shadow`, `/root`, GnuPG directory, and executable utility scripts.

## Dependencies
- Consumed by archiso tooling when building the releng profile.
- Expects referenced utilities/scripts and paths to exist in assembled `airootfs`.
- Compression options assume compatible squashfs/xz/zstd tooling in build environment.

## Integration Role
This is the profile control plane: it connects package policy (`pacman.conf`), boot strategy, reproducible version labeling, and security-sensitive permission finalization.

## Risks
- Mis-specified file paths in `file_permissions` can silently weaken hardening or break runtime scripts.
- Aggressive compression presets can trade build time for artifact size; can impact CI throughput.
- Boot mode list constrains firmware compatibility; changes require coordinated bootloader asset updates.

## Study Notes
- `SOURCE_DATE_EPOCH` usage is a key reproducibility hook worth preserving in downstream forks.
- Because this file is declarative and compact, small edits can have broad build/runtime effects.
