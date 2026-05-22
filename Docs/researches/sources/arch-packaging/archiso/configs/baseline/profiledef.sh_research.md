# Research: sources/arch-packaging/archiso/configs/baseline/profiledef.sh

## Purpose
Defines baseline archiso profile metadata and build-time behavior (identity, boot modes, image format, permissions).

## Important Symbols / Config
- Image identity:
- `iso_name="archlinux-baseline"`
- `iso_label="ARCH_...%Y%m"` and `iso_version="...%Y.%m.%d"` generated from `SOURCE_DATE_EPOCH` or current time.
- `iso_publisher`, `iso_application`, `install_dir="arch"`.
- Build/boot mode:
- `buildmodes=('iso')`
- `bootmodes=('bios.syslinux' 'uefi.grub')` for BIOS + UEFI coverage.
- Packaging/config hooks:
- `pacman_conf="pacman.conf"` binds this profile to local pacman settings.
- Root filesystem image:
- `airootfs_image_type="erofs"`
- `airootfs_image_tool_options=('-zlzma,109' -E 'ztailpacking')` compression/packing tuning.
- Bootstrap artifact:
- `bootstrap_tarball_compression=(xz -9e)`.
- Security permission override:
- `file_permissions[("/etc/shadow")="0:0:400"]` (root-owned, read-only by root).

## Dependencies
- Uses GNU `date` behavior for `--date` formatting and reproducible timestamp derivation.
- Consumed directly by archiso tooling as profile definition.
- Coupled with local `pacman.conf` and package manifests in same baseline profile directory.

## Integration Role
Central control file orchestrating how the baseline ISO is named, booted, compressed, and secured.

## Risks
- Tooling incompatibility with `erofs` or chosen options can break image generation on older build environments.
- Dynamic time-based label/version may reduce reproducibility unless `SOURCE_DATE_EPOCH` is set.
- Misconfigured permission map could weaken or block authentication behavior.

## Study Notes
- Explicit `SC2034` suppression indicates variables are intentionally consumed externally by archiso, not shell-local usage.
- Profile favors broad boot compatibility and compressed immutable rootfs.
