# Research: `sources/arch-packaging/packages/tzdata/PKGBUILD`

## Purpose
Primary Arch build recipe for packaging IANA timezone code/data (`tzdata`) into installable filesystem artifacts.

## Important Symbols/Config
- Identity/version:
  - `pkgname=tzdata`, `pkgver=2026b`, `_tzcode=2026b`, `_tzdata=2026b`, `pkgrel=1`
- Packaging metadata:
  - `arch=('x86_64')`, `license=('LicenseRef-tz')`, `url`, optional deps (`bash`, `glibc`)
- Sources:
  - IANA `tzcode` and `tzdata` tarballs + detached signatures
  - `validpgpkeys` pins Paul Eggert fingerprint
  - `sha512sums` pins content for tarballs; `.asc` files use `SKIP`
- Build-time region set:
  - `_timezones=(africa antarctica asia australasia europe northamerica southamerica etcetera backward factory)`
- Functions:
  - `prepare()`: rewrites `Makefile` install path (`sbin` -> `bin`)
  - `build()`: `make LFLAGS="${LDFLAGS} ${LTOFLAGS}"`
  - `package()`: installs tzcode tools, compiles zoneinfo via `zic` for default/`posix`/`right`, installs tables/security metadata, removes `/etc/localtime`, installs license

## Dependencies
- Toolchain/build env: `make`, compiler toolchain, Arch packaging environment variables.
- Runtime optional dependencies: `glibc` utilities and `bash` for helper script usage.
- Upstream inputs: IANA release endpoints and leapsecond/timezone source files.

## Integration Role
Converts upstream timezone source/data into standard Arch package layout under `/usr/share/zoneinfo` and binaries/docs from tzcode install targets. It is the authoritative source for `.SRCINFO` generation and package reproducibility controls.

## Risks
- Manual duplication of version fields (`pkgver`, `_tzcode`, `_tzdata`) can desynchronize.
- Architecture hardcoding (`x86_64`) may be stricter than technically necessary.
- Comment notes a deprecated `zone.tab` install path; future upstream removal may break install line if not updated.
- `sed` Makefile rewrite is simple but brittle if upstream Makefile format changes.

## Study Notes
- `zic -b fat` strategy preserves broad compatibility (fat binaries with 32/64-bit transitions).
- Explicit creation of `posixrules` using `America/New_York` is documented inline to satisfy POSIX expectation.
- Cleanup removal of `${pkgdir}/etc/localtime` avoids shipping host-specific symlink/file state.
