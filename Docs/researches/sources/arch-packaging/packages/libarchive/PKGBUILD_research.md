# Research: sources/arch-packaging/packages/libarchive/PKGBUILD

## Purpose
Executable Arch build recipe for `libarchive` package (`3.8.7-1`) including source retrieval, optional patch hooks, build/test/install steps, and signature policy.

## Important symbols/config
- Core identifiers: `pkgname=libarchive`, `pkgver=3.8.7`, `pkgrel=1`, `arch=('x86_64')`
- Source: signed git tag `v${pkgver}` from GitHub with pinned SHA-256 checksum.
- Trust: `validpgpkeys` includes two Martin Matuska signing keys.
- Runtime deps include package and SONAME entries for ACL, bzip2, glibc, libxml2, lz4, openssl, xz, zlib, zstd.
- `prepare()` supports local `_backports` and `_reverts` arrays via `git cherry-pick` / `git revert` before `autoreconf -fiv`.
- `build()` configures with `--without-nettle` and `--disable-static`.
- `check()` executes `make check`.
- `package()` installs and stages `COPYING` into `/usr/share/licenses/libarchive/COPYING`.

## Dependencies
- Build tooling: `git`, autotools (`autoreconf`), compiler toolchain (implicit makepkg environment).
- Linked libraries from `depends` list.
- `.SRCINFO` and `.nvchecker.toml` must remain semantically aligned with version/source fields.

## Integration role
Primary integration point between upstream libarchive source and Arch binary package production; defines reproducible input, trust anchors, ABI exposure (`provides=libarchive.so`), and QA gate (`make check`).

## Risks
- Empty `_backports`/`_reverts` arrays are safe now but create sharp edges if populated incorrectly (wrong commit range/mainline).
- Git tag + checksum dual-lock is strong, but checksum must be refreshed whenever source archive representation changes.
- Test suite failures in constrained build environments can block packaging if not reproducible locally.
- Disabling static libs and nettle backend may affect consumers expecting those features.

## Study notes
- Recipe is conservative and standard for Arch core-style packaging.
- Signed source tags plus explicit keyring are a strong supply-chain control.
- Keeping `.SRCINFO` regenerated after any variable change is critical for metadata correctness.
