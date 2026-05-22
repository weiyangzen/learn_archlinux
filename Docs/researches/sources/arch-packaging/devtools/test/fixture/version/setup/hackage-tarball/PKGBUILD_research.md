# Research: sources/arch-packaging/devtools/test/fixture/version/setup/hackage-tarball/PKGBUILD

## Purpose
This file is a fixture `PKGBUILD` used by devtools version-check tests. It models a Haskell package (`haskell-implicit-hie`) sourced from a Hackage tarball so test logic can parse package metadata and compare it with nvchecker expectations.

## Important Symbols / Config
- `_hkgname=implicit-hie`: Canonical upstream Hackage package name used in source URL interpolation.
- `pkgname=haskell-implicit-hie`: Arch package identity under test.
- `pkgver=0.1.2.7`: Version anchor expected to align with nvchecker assertion data.
- `pkgrel=114`: Deliberately high release value, likely chosen to ensure tooling only updates `pkgver` semantics during tests.
- `source=("https://hackage.haskell.org/packages/archive/$_hkgname/$pkgver/$_hkgname-$pkgver.tar.gz")`: Key fixture expression for Hackage tarball URL pattern validation.
- `sha512sums=(...)`: Integrity checksum for deterministic fixture behavior.
- `package() { : }`: No-op packaging function, confirming fixture intent is metadata/version parsing rather than build output.

## Dependencies
- Runtime deps: `ghc-libs`, `haskell-attoparsec`, `haskell-filepattern`, `haskell-yaml`.
- Make deps: `ghc`, `haskell-hspec`, `haskell-hspec-attoparsec`.
- External source system: Hackage (`hackage.haskell.org`).

## Integration Role
Sits under `test/fixture/version/setup/hackage-tarball`, paired with `nvchecker.assert.toml`. Together they form a controlled input set for tests that verify version-source mapping from Arch PKGBUILD metadata to nvchecker Hackage configuration.

## Risks
- `pkgdesc` contains a typo (`cradles` context string includes "cradles" but "Auto generate" grammar and possible typo); mostly harmless in fixture context, but can create noisy diffs if text normalization is tested.
- Hardcoded checksum can become stale if fixture tarball URL/version is changed without synchronized checksum refresh.
- If test logic assumes meaningful `package()` behavior, this no-op may hide integration issues.

## Study Notes
- Key relationship to validate: `_hkgname` + `pkgver` URL composition should correspond exactly to nvchecker’s `hackage = "implicit-hie"`.
- This fixture is intentionally minimal; metadata fields are likely the true test surface, not packaging phases.
