# Research: sources/arch-packaging/packages/efibootmgr/PKGBUILD

## Purpose
Primary Arch build recipe defining how to fetch, build, package, and declare dependencies for `efibootmgr`.

## Important symbols/config
- Identity/version: `pkgname=efibootmgr`, `pkgver=18`, `pkgrel=4`
- Source: signed git tag `#tag=$pkgver` from `https://github.com/rhboot/efibootmgr`
- Trust anchors: two `validpgpkeys` for signed tag verification
- Build settings: `make libdir=/usr/lib sbindir=/usr/bin EFIDIR=arch`
- Package-time deps append: `efivar`, `libefiboot.so`, `libefivar.so`
- Installs documentation files (`AUTHORS`, `README`, `README.md`, `TODO`) into `/usr/share/doc/efibootmgr/`

## Dependencies
- Runtime baseline: `glibc`, `popt`
- Build-time: `efivar`, `git`
- Runtime extended in `package()`: `efivar` and soname deps
- External toolchain expectation: `make`, standard Arch packaging environment

## Integration role
Core integration point translating upstream project build system into Arch filesystem conventions and dependency metadata consumable by pacman/repo tooling.

## Risks
- `sha512sums=('SKIP')` means provenance depends on signed git tag and key management.
- `EFIDIR=arch` affects boot entry/vendor path behavior; changes may impact user EFI menu naming conventions.
- Soname-based dependencies can break when ABI transitions happen before coordinated rebuilds.

## Study notes
- Recipe uses unmodified upstream make targets with explicit path overrides, indicating low patch burden.
- Maintainer metadata suggests long-lived package stewardship and contributor history.
