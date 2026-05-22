# Research: sources/arch-packaging/packages/mkinitcpio/PKGBUILD

## Purpose
Primary Arch packaging build script for `mkinitcpio`; defines metadata, source acquisition, patching, build/test/install workflow.

## Important Symbols / Config
- Identity/version:
  - `pkgname=mkinitcpio`, `pkgver=41`, `pkgrel=3`, `arch=('any')`.
- Source and trust:
  - Tarball + `.sig` from `https://sources.archlinux.org/other/mkinitcpio/`.
  - Local patch `patch-udev.patch`.
  - `validpgpkeys` for Giancarlo Razzolini and Morten Linderud.
  - `sha512sums` and `b2sums` enforce source integrity.
- Dependency model:
  - Runtime includes base tooling (`bash`, `grep`, `findutils`, etc.), plus `mkinitcpio-busybox`, `kmod`, `systemd`, `zstd`.
  - Optional compressors (`xz`, `bzip2`, `lzop`, `lz4`), NFS support, and `systemd-ukify`.
  - `makedepends=('meson')`, test deps `bats` stack.
- Build pipeline functions:
  - `prepare()`: applies `patch-udev.patch` with `patch -Np1`.
  - `build()`: `arch-meson -Dsystemd_hooks=true ../build` then `meson compile`.
  - `check()`: `meson test`.
  - `package()`: `meson install` into `DESTDIR`.

## Dependencies
Strongly tied to Arch packaging toolchain (`makepkg`, `arch-meson`, `meson`) and upstream release tarball/signing process.

## Integration Role
Defines reproducible package creation for repository publication; `.SRCINFO` is generated from this and consumed by downstream infra.

## Risks
- Patch maintenance burden across upstream updates (hunk drift/failures).
- `systemd_hooks=true` is an explicit feature choice that can affect runtime behavior if upstream defaults change.
- Test reliability depends on bats environment availability.

## Study Notes
- Script is clean and conventional for Arch package standards.
- Cross-check with `.SRCINFO` indicates metadata consistency for this revision.
