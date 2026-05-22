# Research: sources/arch-packaging/pacman/proto/PKGBUILD-split.proto

## Purpose
Template PKGBUILD showing how to produce multiple binary packages (`pkg1`, `pkg2`) from a single source tree (`pkgbase`). It is a teaching scaffold for split packaging in Arch `makepkg` workflows.

## Important Symbols and Configuration
- Global metadata: `pkgname` array, `pkgbase`, `pkgver`, `pkgrel`, `epoch`, `arch`, `license`, `source`, checksums/signing keys.
- Dependency vectors: `depends`, `makedepends`, `checkdepends`, `optdepends` plus conflict/provide/replaces declarations.
- Build lifecycle functions: `prepare()`, `build()`, `check()`.
- Per-output packaging functions: `package_pkg1()` and `package_pkg2()`; these can override metadata and install behavior per split package.
- Uses staged install convention: `make DESTDIR="$pkgdir/" install-pkg1|install-pkg2`.

## Dependencies
- Tooling assumptions: `patch`, `configure`, `make`, shell builtins.
- Arch packaging runtime: interpreted by `makepkg` and consumed by pacman package metadata rules.
- Source layout assumption mismatch appears in template (`$pkgname-$pkgver` vs `$pkgbase-$pkgver` paths), intended for manual adaptation.

## Integration Role
Acts as a prototype reference under pacman docs/examples for packagers creating split packages. It is not production package logic itself; it seeds new PKGBUILDs that users customize.

## Risks and Footguns
- `pkgname` is an array; direct path use like `cd "$pkgname-$pkgver"` is invalid unless edited to a specific entry.
- Mixed use of `$pkgname` and `$pkgbase` in `cd` paths can break builds if copied verbatim.
- Empty arrays/fields encourage placeholders; leaving them unset in real packages can produce poor metadata or policy violations.
- Shared top-level `source` entries may not be adequate for all split outputs without per-package overrides.

## Study Notes
- Core split-package mechanism is naming convention: `package_<splitname>()`.
- Global fields are defaults; per-package blocks are override points.
- Good next study anchor: compare with non-split template (`PKGBUILD.proto`) to isolate split-specific mechanics.
