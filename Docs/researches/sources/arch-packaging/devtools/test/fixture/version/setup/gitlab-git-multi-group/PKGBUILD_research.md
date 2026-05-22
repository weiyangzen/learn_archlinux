# Research: `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group/PKGBUILD`

## Purpose
Fixture PKGBUILD used by `devtools` version-check tests to model a `pkgbase` split package that pulls multiple GitLab repositories from one group (`kicad/libraries`). It gives parser/test coverage for multi-source git URLs with pinned commits.

## Important Symbols / Config
- `pkgbase=kicad-library`, `pkgname=($pkgbase{,-3d})`: split package pattern.
- `pkgver=7.0.10`, `pkgrel=1`: static version/release values for fixture behavior.
- `source=(...)`: four `git+https://gitlab.com/kicad/libraries/...#commit=...` entries.
- `sha512sums=('SKIP' ...)`: expected for VCS source fixtures; integrity bypassed in favor of commit pinning.
- `package_kicad-library()` and `package_kicad-library-3d()`: no-op bodies (`:`), indicating metadata-focused test fixture rather than build logic.

## Dependencies
- Declared `makedepends=('git' 'cmake')`; practically, the fixture’s key dependency is Git URL parsing logic in surrounding tests.
- External endpoints are GitLab repositories under one group namespace.

## Integration Role
- Serves as input data for test setup under `sources/arch-packaging/devtools/test/fixture/version/setup/...`.
- Likely paired with `nvchecker.assert.toml` to validate how tooling identifies the canonical version source among multiple VCS entries.

## Risks
- Pinned commit hashes can become unavailable if upstream history is force-pushed or repos are removed, reducing fixture longevity.
- Fixture only covers one `nvchecker`-tracked repo despite four git sources; this may hide edge cases for multi-repo version coordination.
- `http://kicad.org/` URL is non-HTTPS and stale style, though likely irrelevant in test context.

## Study Notes
- Good reference for detecting git source arrays with shared host/group patterns.
- Demonstrates minimal split-package skeleton useful for parser fixtures without build noise.
- If extending tests, consider adding assertions for all four sources or documenting why only one source is tracked.
