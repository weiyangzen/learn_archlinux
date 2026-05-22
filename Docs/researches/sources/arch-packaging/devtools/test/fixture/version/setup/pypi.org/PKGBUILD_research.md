# Research: sources/arch-packaging/devtools/test/fixture/version/setup/pypi.org/PKGBUILD

## Purpose
Fixture `PKGBUILD` used by `devtools` version-check tests to model an Arch package whose upstream source/version comes from PyPI (`bleach`). It provides realistic package metadata while keeping `package()` inert for test isolation.

## Important Symbols / Config
- `pkgname=python-bleach`
- `pkgver=6.1.0`, `pkgrel=1`
- `url="https://pypi.org/project/bleach/"`
- `source=(https://pypi.org/packages/source/b/bleach/bleach-$pkgver.tar.gz)`
- `sha256sums=('0a31f1837963c41d46bbf1331b8778e1308ea0791db03cc4e7357b97cf42a8fe')`
- Dependency declarations:
  - `depends`: `python-packaging`, `python-six`, `python-webencodings`
  - `makedepends`: `python`, `python-setuptools`
  - `checkdepends`: `python-pytest`
  - `optdepends`: `python-tinycss2` for CSS sanitization
- `package() { : }` indicates no build/install action; metadata-only fixture behavior.

## Dependencies
- External artifact path is PyPI source tarball parameterized by `$pkgver`.
- Semantic coupling with corresponding nvchecker fixture (`nvchecker.assert.toml`) for version-source expectations.

## Integration Role
- Serves as test input for logic that detects/parses upstream versioning setup in Arch packaging files.
- Demonstrates the PyPI URL/source pattern that tooling can infer against nvchecker assertions.

## Risks
- `pkgver` and pinned checksum can become stale if test logic expects updated upstream references; this is intentional in fixtures but can confuse contributors.
- No executable packaging steps means this file cannot validate build-time assumptions; scope is metadata parsing only.

## Study Notes
- This fixture emphasizes mapping between Arch `source` URL conventions and nvchecker source declarations.
- The minimal `package()` body is a strong signal this belongs to test fixtures, not production packaging workflow.
