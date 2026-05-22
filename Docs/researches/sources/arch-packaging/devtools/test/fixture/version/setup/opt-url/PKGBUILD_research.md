# Research: sources/arch-packaging/devtools/test/fixture/version/setup/opt-url/PKGBUILD

## Purpose
This file is a **test fixture PKGBUILD** for `devtools` version-related setup tests (path indicates `test/fixture/version/setup/opt-url`). It models a real Arch package recipe for `git-smash` while keeping `package()` as a no-op, so tooling can parse metadata without performing a build.

## Important symbols and config
- `pkgname=git-smash`, `pkgver=0.1.0`, `pkgrel=1`: baseline package identity/version fields.
- `url='https://github.com/anthraxx/git-smash'`: canonical upstream URL used again in `source=()` interpolation.
- `source=()`:
  - `${url}/archive/${pkgver}/${pkgname}-${pkgver}.tar.gz`
  - `${url}/releases/download/${pkgver}/${pkgname}-${pkgver}.tar.gz.sig`
  This demonstrates URL templating behavior and release-signature pairing.
- Integrity/signature controls:
  - `sha512sums` and `b2sums` include one concrete checksum and one `SKIP` (for `.sig`).
  - `validpgpkeys` pins the signer key `E240B57E2C4630BA768E2F26FC1B547C8D8172C8`.
- Build/runtime metadata:
  - `depends=('glibc' 'gcc-libs' 'git')`
  - `makedepends=('cargo' 'scdoc')`
  - `options=('!makeflags')`
- `package() { : }`: explicit no-op, indicating fixture intent rather than full packaging behavior.

## Dependencies
- Runtime: `glibc`, `gcc-libs`, `git`.
- Build-time: `cargo`, `scdoc`.
- External provenance/signing dependencies: GitHub release artifacts and the declared PGP key.

## Integration role
Within `devtools` tests, this PKGBUILD provides structured metadata for parsers/setup logic that extract upstream/version data and/or generate companion config (e.g., nvchecker-related fixtures). The `url` + `source` interpolation pattern appears central to this fixture scenario (`opt-url`).

## Risks and edge cases
- `pkgver` is static and old; fixture freshness does not track upstream and should not be treated as production packaging data.
- `package()` no-op means behavior dependent on real build/package phases is untested here.
- `SKIP` for signature checksum is acceptable in fixture context but weak for strict integrity modeling.
- Any tooling that assumes source names match project naming conventions may be confused by companion fixture assertions (see `nvchecker.assert.toml` mismatch with `shotgun`).

## Study notes
- Good sample for parsing URL-templated `source` arrays in PKGBUILDs.
- Useful to test whether setup logic derives upstream location from `url` versus direct source URL scanning.
- Pair this with `nvchecker.assert.toml` to understand expected transformation/output in version-setup tests.
