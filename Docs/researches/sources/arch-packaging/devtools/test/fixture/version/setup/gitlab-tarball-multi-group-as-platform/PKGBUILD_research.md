# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group-as-platform/PKGBUILD

## Purpose
This `PKGBUILD` is a test fixture for devtools version-detection logic. It intentionally combines a package base (`kicad-library`) with a GitLab tarball URL that points to a subgroup/project path (`kicad/libraries/kicad-packages3D`) and a tarball version (`8.0.0`) that differs from `pkgver` (`7.0.10`). That mismatch appears designed to validate source-based version parsing rather than trusting `pkgver`.

## Important Symbols and Config
- `pkgbase=kicad-library`
- `pkgname=($pkgbase{,-3d})`: emits split packages `kicad-library` and `kicad-library-3d`.
- `pkgver=7.0.10`, `pkgrel=1`
- `arch=('any')`, `license=('GPL')`, `options=('!strip')`
- `makedepends=('git' 'cmake')`: present but unused in fixture package functions.
- `source=(https://gitlab.com/kicad/libraries/kicad-packages3D/-/archive/8.0.0/kicad-packages3D-8.0.0.tar.gz)`
- `sha512sums=('SKIP')`: avoids checksum strictness for fixture convenience.
- `package_kicad-library()` and `package_kicad-library-3d()` are no-op (`:`), reinforcing fixture-only intent.

## Dependencies
- Declared build dependencies: `git`, `cmake`.
- External source host dependency: GitLab tarball endpoint with subgroup path semantics.
- Functional dependency on test harness behavior: expected to be consumed with nearby `nvchecker` assertion data.

## Integration Role
This file acts as the input fixture for tests in `sources/arch-packaging/devtools/test/fixture/version/setup/...`, specifically scenarios where GitLab project identifiers include multiple path components and where detected upstream version may come from source URL/tag rules instead of `pkgver`.

## Risks and Edge Cases
- `pkgver` and source tarball version divergence may confuse readers if interpreted as production packaging.
- `sha512sums=('SKIP')` is insecure for real packaging, acceptable only in test fixtures.
- URL path parsing for GitLab subgroup projects is brittle if matcher logic assumes two-level `group/project` only.

## Study Notes
- Cross-check with `nvchecker.assert.toml`: both reference the same GitLab project path, confirming this fixture targets multi-group path handling.
- Useful for validating tooling that canonicalizes GitLab archive URLs into project IDs and max-tag version strategy.
