# Research: sources/arch-packaging/devtools/test/fixture/version/setup/git-custom/PKGBUILD

## Purpose
This fixture PKGBUILD defines a minimal Arch package recipe for `libfakekey` using a `git://` source URL. In the `devtools` test suite context, it appears to be used to validate version/source handling logic against VCS-style sources while keeping build behavior inert.

## Important Symbols / Config
- `pkgname=libfakekey`
- `pkgver=0.3`, `pkgrel=1`
- Metadata fields: `pkgdesc`, `arch=('x86_64')`, `url`, `license=('GPL')`
- Runtime dependency: `depends=('libxtst')`
- Source declaration: `source=("git://git.yoctoproject.org/libfakekey")`
- Integrity pin: `sha256sums=('d282fa6481a5b85f71e36e8bad4cfa938cc8eaac4c42ffa27f9203ac634813f4')`
- `package()` is a no-op (`:`), reinforcing fixture-only usage.

## Dependencies
- Arch packaging toolchain semantics for PKGBUILD parsing.
- Network-referenced upstream git daemon endpoint (`git.yoctoproject.org`) in source metadata.
- Tight coupling with sibling test fixture config (`nvchecker.assert.toml`).

## Integration Role
This file acts as input data for `sources/arch-packaging/devtools/test/fixture/version/setup/git-custom` tests. It provides the package-side declaration that should be correlated with nvchecker assertions and version-check tooling behavior.

## Risks
- Uses `git://` (unencrypted, increasingly deprecated), so real-world fetch reliability/security may be weak.
- `sha256sums` on a VCS source may be toolchain-sensitive depending on how snapshots are materialized.
- Fixture metadata can drift from upstream repo reality if endpoint or project structure changes.

## Study Notes
- The PKGBUILD is intentionally minimal and non-buildable, signaling parser/metadata testing rather than package production.
- Name alignment (`libfakekey`) with nvchecker config is a key test invariant.
