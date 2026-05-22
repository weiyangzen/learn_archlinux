# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/PKGBUILD

## Purpose
This is a test fixture `PKGBUILD` used by devtools version-check/test logic. It models a split package (`kicad-library` and `kicad-library-3d`) whose source tarball comes from a GitLab archive URL in a nested/grouped project path (`kicad/libraries/...`), likely to validate parsing and mapping behavior for GitLab tarball sources.

## Important Symbols / Config
- `pkgbase=kicad-library`
- `pkgname=($pkgbase{,-3d})`: split package expansion.
- `pkgver=7.0.10`, `pkgrel=1`
- `source=( https://gitlab.com/kicad/libraries/kicad-packages3D/-/archive/8.0.0/kicad-packages3D-8.0.0.tar.gz )`
- `sha512sums=('SKIP')`: fixture avoids checksum pinning.
- Empty package functions:
  - `package_kicad-library()`
  - `package_kicad-library-3d()`

## Dependencies
- Declared `makedepends=('git' 'cmake')` for package metadata realism.
- Consumed by repository test tooling rather than by actual build pipeline in this fixture context.

## Integration Role
- Pairs with `nvchecker.assert.toml` in the same fixture folder.
- Provides a source URL pattern that should correspond to upstream git repository detection.
- Supports tests around multi-group GitLab namespace handling and split-package PKGBUILD parsing.

## Risks / Edge Cases
- `pkgver` (`7.0.10`) and tarball version (`8.0.0`) intentionally differ; tooling must not assume they match.
- `sha512sums=('SKIP')` is acceptable for fixture data but unsafe for production packaging.
- Placeholder package functions may hide behavior if reused outside tests.

## Study Notes
- The key test signal is the GitLab archive URL path structure (`/kicad/libraries/kicad-packages3D/-/archive/...`).
- Split package syntax (`$pkgbase{,-3d}`) is relevant for parsers that derive package identifiers.
