# Research: sources/arch-packaging/devtools/test/fixture/version/setup/pypi.io/PKGBUILD

## Purpose
This `PKGBUILD` is a minimal fixture used by `devtools` version-check test setup for a PyPI-hosted package (`python-pyaml`). It models a realistic Arch package recipe while intentionally stubbing the build body.

## Important Symbols and Config
- `pkgname=python-pyaml`
- `pkgver=23.9.0`, `pkgrel=1`
- `url="https://pypi.python.org/pypi/pyaml"`
- `license=('BSD')`, `arch=('any')`
- Runtime dependency: `depends=('python-yaml')`
- Build dependency: `makedepends=('python-setuptools')`
- Check dependency: `checkdepends=('python-unidecode')`
- Optional dependency: `optdepends=('python-unidecode: Needed if same-id objects or recursion is used within serialized data')`
- Source tarball URL template points to PyPI file index: `https://pypi.io/packages/source/p/pyaml/pyaml-$pkgver.tar.gz`
- Integrity: one `sha512sums` entry
- `package()` function is a no-op (`:`), indicating fixture-only behavior.

## Dependencies
- Depends on standard Arch packaging semantics (`PKGBUILD` keys and function hooks).
- Coupled with nvchecker fixture data in the same directory for package version source resolution.
- Consumed by tests under `sources/arch-packaging/devtools/test/fixture/version/setup`.

## Integration Role
- Serves as fixture input for tooling that parses package metadata, especially package name/version/source relationship for PyPI-backed packages.
- Acts as a deterministic baseline for version-check/assertion tests without invoking real build steps.

## Risks
- `pkgver` and hardcoded `sha512sums` can become stale relative to upstream release history; acceptable for a fixture but can confuse maintainers if interpreted as production packaging.
- Legacy URL form (`pypi.python.org`) in `url` may differ from modern canonical project pages.
- No-op `package()` means this file cannot validate full packaging pipelines, only metadata parsing paths.

## Study Notes
- The key testing signal is the alignment of:
  - `pkgname=python-pyaml`
  - source tarball path using `pyaml-$pkgver`
  - nvchecker project key `[python-pyaml]` with `pypi = "pyaml"`
- This fixture is designed for version-source mapping correctness, not package build correctness.
