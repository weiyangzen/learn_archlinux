# Research: sources/arch-packaging/packages/mkinitcpio-archiso/PKGBUILD

## Purpose
Authoritative Arch packaging recipe describing how to fetch, verify, check, and install `mkinitcpio-archiso`.

## Important symbols/config
- Core identity: `pkgname=mkinitcpio-archiso`, `pkgver=73`, `pkgrel=1`, `arch=(any)`
- Runtime deps: `bash`, `device-mapper`, `mkinitcpio`
- Build/check deps: `git`, `shellcheck`, `shfmt`
- Optional feature deps: `curl`, `gnupg`, `mkinitcpio-nfs-utils`, `nbd`, `openssl`, `pv`
- Source fetch: signed git tag `v$pkgver` from `$url.git`
- Supply-chain checks: SHA-512, BLAKE2b, and explicit maintainer PGP fingerprints
- Functions:
  - `check()`: `make -k check -C $pkgname`
  - `package()`: `make DESTDIR="$pkgdir/" PREFIX=/usr install -C $pkgname`

## Dependencies
Depends on upstream repository Makefile targets (`check`, `install`) and Arch makepkg tooling.

## Integration role
Primary build contract for Arch package generation; `.SRCINFO` and monitoring files are derived/adjacent metadata around this file.

## Risks
- Source URL shape differs from `.SRCINFO`/`.nvchecker.toml` path convention; this should be intentionally validated.
- `-k` in `check()` keeps make going after failures, which can reduce immediate signal clarity if multiple test/lint issues exist.

## Study notes
For version bumps: update `pkgver`, regenerate checksums and `.SRCINFO`, and verify signing keys remain current.
