# Research: `sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/PKGBUILD`

## Purpose
Fixture PKGBUILD used by devtools version-check tests to validate handling of package bases and names containing a dot (`pkgname=git.smash`). It models a real Arch package metadata shape while keeping `package()` inert.

## Important Symbols / Config
- `pkgname=git.smash`, `pkgver=0.1.0`, `pkgrel=1`: canonical version tuple and dot-containing name under test.
- `url='https://github.com/anthraxx/git-smash'`: base URL reused in both archive and signature sources.
- Runtime deps: `glibc`, `gcc-libs`, `git`.
- Build deps: `cargo`, `scdoc`.
- Optional deps: `skim`, `fzf` (selection menu alternatives).
- `source=(.../${pkgname}-${pkgver}.tar.gz ... .sig)`: tests substitution against dotted `pkgname` and signed release asset.
- Integrity: both `sha512sums` and `b2sums` provided, with `SKIP` for detached signature.
- `validpgpkeys` includes maintainer key fingerprint for signature verification context.
- `options=('!makeflags')`: explicit build flag behavior present for realism.
- `package() { : }`: no-op body indicates fixture intent (metadata-focused, not build-focused).

## Dependencies
- Semantically paired with `nvchecker.assert.toml` in the same fixture directory for version-source assertions.
- Consumed by devtools test harness under `test/fixture/version/setup/...` (not a production package build script here).

## Integration Role
Provides representative Arch packaging metadata so version/setup tests can parse and cross-check package identity/version inputs, especially edge-case naming with `.` in `pkgname`/pkgbase contexts.

## Risks
- Hardcoded upstream URLs, checksums, and key IDs can drift from real upstream state; acceptable for fixtures but brittle if tests assume live artifacts.
- Empty `package()` prevents exercising build/install phases, so coverage is limited to metadata/version resolution logic.
- `SKIP` on signature checksum mirrors common packaging practice but reduces strict fixture validation for that artifact field.

## Study Notes
- The notable test signal is dotted naming plus templated `source` paths.
- Presence of both hash families suggests parser paths may validate multi-checksum arrays.
- Keep this fixture synchronized with nvchecker assertion key (`["git.smash"]`) to avoid false negatives in version tests.
