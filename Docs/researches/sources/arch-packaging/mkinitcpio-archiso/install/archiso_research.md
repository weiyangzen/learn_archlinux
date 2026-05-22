# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso

## Purpose
Defines the mkinitcpio install hook for core `archiso` boot support. Its `build()` function populates initramfs with block/loop/overlay capabilities, helper binaries, udev rules, and optional trust material for signature/TLS verification workflows.

## Important Symbols And Config
- `build()`: main install-time entrypoint used by mkinitcpio.
- `add_module "cdrom"`, `"loop"`, `"dm-snapshot"`, `"overlay"`: enables ISO media and layered root handling.
- `add_runscript`: ensures matching runtime hook script is included.
- `add_binary blockdev dmsetup losetup openssl lsblk`: supplies required userspace tools in early boot.
- Optional `pv` inclusion with fallback warning if absent.
- `add_udev_rule 60-cdrom_id.rules`, `10-dm.rules`, `95-dm-notify.rules`: required device discovery/DM handling in initramfs.
- Env-guarded inputs:
- `ARCHISO_GNUPG_FD`: imports GPG key material into `/gpg` (0700) and includes `gpg` binary.
- `ARCHISO_TLS_FD`: writes `/codesign.crt`.
- `ARCHISO_TLSCA_FD`: writes `/codesign_CA.crt`.

## Dependencies
- mkinitcpio install-hook API (`add_module`, `add_binary`, `add_udev_rule`, `add_file`, `add_dir`, `warning`, `add_runscript`).
- Runtime binaries: `blockdev`, `dmsetup`, `losetup`, `openssl`, `lsblk`, optional `pv`, optional `gpg`.
- Host udev rules present at build time.

## Integration Role
Base hook for Arch ISO-style initramfs construction. Other archiso runtime paths (loop, PXE variants) depend on this baseline to provide general media and overlay plumbing before transport-specific hooks mount root images.

## Risks
- If `pv` is missing, copy-to-RAM remains functional but may be slower/less observable.
- FD-driven trust material import assumes caller passes valid, trusted descriptors; malformed content can break verification path.
- Missing host udev rules or binaries during build can produce incomplete initramfs and boot failure.

## Study Notes
- This file has no `help()` block; it is a foundational hook rather than a transport-specialized one.
- Security-sensitive behavior is concentrated in the three `ARCHISO_*_FD` branches.
