# Research: sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/PKGBUILD

## Purpose
This `PKGBUILD` is a test fixture for devtools version-check logic. It models a split package (`kicad-library` and `kicad-library-3d`) whose sources are fetched from multiple GitLab repositories under a nested group path (`kicad/libraries/*`), validating GitLab multi-group parsing when git URLs are used.

## Important symbols and config
- `pkgbase=kicad-library`, `pkgname=($pkgbase{,-3d})`: split-package shape.
- `pkgver=7.0.10`, `pkgrel=1`: fixed test version baseline.
- `makedepends=('git' 'cmake')`: indicates VCS source retrieval context.
- `source=(...)`: four `git+https://gitlab.com/kicad/libraries/...` entries pinned by `#commit=...`.
- `sha512sums=('SKIP' ...)`: typical for VCS sources in fixtures.
- `package_kicad-library()` and `package_kicad-library-3d()` are no-op (`:`), confirming this file is for metadata/version extraction tests, not real package build behavior.

## Dependencies
- External platform semantics: GitLab URL structure and group/subgroup path handling.
- Tooling expectations: Arch packaging parser + devtools test harness reading `PKGBUILD` metadata.
- Paired assertion input: companion `nvchecker.assert.toml` in same fixture directory.

## Integration role
This fixture provides the packaging side of a two-file test setup. Devtools likely parses `source` URLs and correlates package identity against nvchecker config, specifically checking behavior when GitLab path depth exceeds one segment and the fixture is interpreted in "as-platform" mode.

## Risks and edge cases
- Only one repo (`kicad-packages3D`) is represented in nvchecker assert config; divergence from other source entries is intentional for focused assertion but can confuse readers.
- Commit-pinned VCS URLs bypass tag discovery; tests depending on tag semantics must rely on nvchecker fixture, not `PKGBUILD` alone.
- `url='http://kicad.org/'` is non-TLS; harmless in fixture context but not best-practice for production metadata.

## Study notes
- Multi-group cue is `kicad/libraries/...` in source URLs.
- Split-package plus no-op package functions signals metadata-oriented fixture design.
- When extending tests, keep path depth and source host constant to isolate parser behavior.
