# Research: sources/arch-packaging/packages/coreutils/PKGBUILD

## Purpose
Canonical Arch package build recipe for `coreutils` defining sources, trust material, build/test/package steps, and localization handling.

## Important symbols/config
- Identity/version:
  - `pkgname=coreutils`, `pkgver=9.11`, `pkgrel=1`
  - `arch=('x86_64')`
  - `url='https://www.gnu.org/software/coreutils/'`
- Licensing declared for package metadata: `GPL-3.0-or-later`, `GFDL-1.3-or-later`
- Runtime deps: `acl attr glibc gmp libcap openssl`
- Build deps: `git gperf python wget`
- Sources:
  - Signed git tag checkout for coreutils (`?signed#tag=v${pkgver}`)
  - Gnulib git repo as submodule source
  - Official release tarball and `.sig`
- Trust/integrity:
  - `validpgpkeys` contains Pádraig Brady key ID `6C37...37D9`
  - `b2sums` verify tarball and gnulib source; `SKIP` used for git and detached sig entries
- Build behavior:
  - `options=(!lto)`
  - `prepare()` sets `SKIP_PO=1` and `GNULIB_TOOL_IMPL=sh` for deterministic bootstrap behavior
  - `git submodule` rebinds gnulib URL to local source checkout
  - Patch auto-apply loop for any `*.patch` present in source array
  - `build()` configures with `--with-openssl`, then builds
  - Generates `.mo` files from release tarball `po/` directory
  - `check()` runs `make check`
  - `package()` installs binaries and installs generated locale files to both `LC_MESSAGES` and `LC_TIME`

## Dependencies
Hard-coupled to GNU build tooling and gettext (`msgfmt` assumed present via build environment). Requires Git submodule operations to succeed with local protocol enabled during update.

## Integration role
Primary integration point between Arch packaging infrastructure and upstream coreutils/gnulib code. It also bridges deterministic VCS builds with stable translation artifacts from tarball sources.

## Risks
- Complex dual-source flow (VCS + tarball) can fail if versions diverge or tarball layout changes.
- Submodule bootstrap behavior is sensitive to gnulib tooling semantics; environment overrides are critical.
- `make check` can be environment-sensitive and may produce flaky CI if host constraints vary.
- Locale installation into both `LC_MESSAGES` and `LC_TIME` duplicates artifacts intentionally; packaging policy changes could require adjustment.

## Study notes
The recipe is tuned for reproducibility and translation completeness: it avoids unstable PO downloads during bootstrap and explicitly rebuilds/installs localization files from the signed release tarball.
