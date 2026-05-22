# Research: sources/arch-packaging/packages/arch-install-scripts/PKGBUILD

## Purpose
Primary Arch packaging recipe that defines how to fetch, build, test, and install `arch-install-scripts`.

## Important symbols/config
- Identity/version: `pkgname=arch-install-scripts`, `pkgver=31`, `pkgrel=1`
- Source origin: `url=https://gitlab.archlinux.org/archlinux/arch-install-scripts`
- Source retrieval: `source=("git+$url.git#tag=v${pkgver}?signed")`
- Signature trust: `validpgpkeys` contains Morten Linderud key fingerprint.
- Integrity pin: fixed `sha256sums` entry.
- Runtime deps: `awk bash coreutils grep pacman util-linux`
- Build deps: `asciidoc git`
- Lifecycle functions:
  - `build()`: `make -C "$pkgname"`
  - `check()`: `make -C "$pkgname" check`
  - `package()`: `make ... PREFIX=/usr DESTDIR="$pkgdir" install`

## Dependencies
Depends on upstream Makefile targets (`all/check/install` behavior), Arch makepkg environment, and Git tag signature verification.

## Integration role
Central artifact from which `.SRCINFO` is derived and package build automation executes.

## Risks
- Build/check/package assume upstream target stability; target renames break packaging.
- PGP key rotation or revoked signature key causes source verification failures.
- `sha256sums` must stay synchronized with fetched signed tag snapshot behavior.

## Study notes
- `arch=('any')` and tool deps indicate script package, not compiled binaries.
- Inclusion of `check()` enforces upstream test execution during package validation.
