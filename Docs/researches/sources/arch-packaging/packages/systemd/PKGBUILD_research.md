# Research: sources/arch-packaging/packages/systemd/PKGBUILD

## Purpose
Primary Arch packaging recipe for systemd split packages, build flags, source acquisition, patching, and install layout.

## Important symbols/config
- Core identifiers: `pkgbase=systemd`, `pkgver=260.1`, `pkgrel=2`, split `pkgname` array of six packages.
- Source model: signed upstream Git tag plus Arch-local patch/config/hook files with fixed SHA-512 sums.
- `prepare()`: applies backports/reverts lists and Arch group-name patch.
- `build()`: extensive Meson options (bootloader enabled, sysupdated enabled, DNS defaults, SBAT metadata, BPF framework, tests enabled).
- `package_systemd()`: performs staging, file moves into subpackages, hook/script/PAM installation, preset policy, bootctl examples.
- Additional package functions define payload and deps for `systemd-libs`, `-resolvconf`, `-sysvcompat`, `-tests`, `-ukify`.

## Dependencies
- Heavy makedepends including toolchain, crypto, PAM, kernel headers, Meson, LLVM/clang, Python tooling.
- Runtime dependencies split by package; direct coupling to local files in same directory.

## Integration role
- Central integration point translating upstream systemd sources into Arch policy-compliant binary packages.

## Risks
- High maintenance complexity: patch rebases, backport window drift, and split-package file moves can break builds.
- Broad meson option set increases regression surface across feature releases.
- Hooks/install scripts can affect live systems during upgrades; failures are operationally visible.

## Study notes
- Review `prepare()` backport range and `package_systemd()` move/remove logic first during version bumps.
