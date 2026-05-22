# Research: sources/arch-packaging/packages/kmod/PKGBUILD

## Purpose
Primary Arch package recipe for building, testing, and installing `kmod` and its ALPM integration artifacts.

## Important symbols/config
- Identity/version: `pkgname=kmod`, `pkgver=34.2`, `pkgrel=1`
- Runtime deps: `glibc zlib openssl xz zstd`
- Build/check deps: `git meson scdoc` and `linux-headers libelf`
- Source set:
  - Signed upstream git tag: `v${pkgver}`
  - Local files: `depmod-search.conf`, `depmod.hook`, `depmod.script`
- Trust/integrity:
  - `validpgpkeys` pinned to Lucas DeMarchi
  - SHA-256 for each source entry
- Build flags (`arch-meson`): tests enabled, manpages enabled, compression/crypto backends explicitly enabled
- `package()` installs:
  - meson outputs
  - extra dirs under `/etc` and `/usr/lib/{depmod,modprobe}.d`
  - search config at `/usr/lib/depmod.d/search.conf`
  - ALPM hook and script under `/usr/share/libalpm/...`

## Dependencies
- External build toolchain: meson + Arch helper macros.
- Test runtime requires usable kernel headers tree.
- Hook/script behavior depends on pacman ALPM hook execution model.

## Integration role
Central orchestrator linking upstream kmod build system with Arch-specific post-transaction depmod behavior and module search policy.

## Risks
- Upstream build option changes can silently alter binary features.
- Kernel header assumptions may make `check()` flaky in constrained build environments.
- Hook/script installation paths are contract points with pacman; path drift breaks post-transaction module metadata updates.

## Study notes
Most operational behavior comes from this file plus `depmod.hook` and `depmod.script`; review these together for packaging-side module dependency refresh logic.
