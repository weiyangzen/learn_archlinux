# Research: sources/arch-packaging/devtools/test/fixture/version/setup/codeberg-tarball/PKGBUILD

## Purpose
This fixture PKGBUILD models a package whose canonical project URL and release tarball live on Codeberg. It is used by devtools version-check test setup to verify handling of Codeberg-hosted tarball sources and version extraction behavior.

## Important symbols and configuration
- `pkgname=xmobar`, `pkgver=1.0`, `pkgrel=1`: fixed test values for deterministic fixture behavior.
- `url='https://codeberg.org/xmobar/xmobar'`: declares Codeberg upstream project page.
- `source=(...)`:
  - `dynamic-compilation.patch` (local patch artifact expected in fixture context).
  - `${pkgname}-${pkgver}.tar.gz::https://codeberg.org/xmobar/xmobar/archive/${pkgver}.tar.gz`:
    explicit renamed source entry binding package version to Codeberg archive URL.
- `sha512sums=(...)`: includes checksums for both patch and remote tarball, ensuring reproducibility.
- `package() { : }`: no-op package function, signaling this file is for metadata/testing rather than building output.

## Dependencies
- PKGBUILD parser/consumer in Arch devtools tests.
- Codeberg archive URL format (`/archive/<tag-or-version>.tar.gz`).
- Companion fixture files (patch file and nvchecker assertion config) in the same setup scenario.

## Integration role
This file is one half of a fixture pair used in version-related test flow:
- PKGBUILD provides source-of-truth package metadata and download template.
- `nvchecker.assert.toml` validates the expected upstream version discovery path for the same project.
Together they exercise consistency between package source URL patterns and version checker configuration.

## Risks
- `pkgver=1.0` is synthetic; if test logic assumes real upstream tags, fixture brittleness may appear.
- Hardcoded checksum values must remain aligned with fixture tarball expectations; stale sums break tests.
- Local source `dynamic-compilation.patch` is referenced but not validated here; missing file in fixture context would fail source checks.

## Study notes
- The `source` rename syntax (`dest::url`) is key for tests that parse archive naming conventions.
- Using `arch=(any)` and no-op `package()` minimizes unrelated build variability, keeping fixture focused on version/source behavior.
