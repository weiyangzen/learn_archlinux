# Research: sources/arch-packaging/mkinitcpio/PKGBUILD

## Purpose
Arch packaging recipe for `mkinitcpio-git` development package.

## Important symbols/config
- `pkgname=mkinitcpio-git`, `conflicts=('mkinitcpio')`, `provides=("mkinitcpio=$pkgver" "initramfs")`.
- Runtime deps include busybox, kmod, util-linux, libarchive, systemd, zstd, core GNU userland.
- Optional deps include alt compressors, NFS support, `systemd-ukify`.
- `build()/package()` currently call `make` targets at `$startdir`.

## Dependencies
- Assumes make-based install interface remains available; may lag behind meson-first migration.

## Integration role
- Documents package-level runtime graph and optional feature toggles for initramfs generation.

## Risks
- Potential staleness: build/install commands may diverge from current meson install flow.
- URL uses older git host form.

## Study notes
- Useful as dependency inventory, but verify against live packaging in distro tree before reuse.
