## Source
`sources/arch-packaging/devtools/test/fixture/version/setup/registry.npmjs.org/PKGBUILD`

## Purpose
Fixture `PKGBUILD` for Arch devtools version-check tests, modeling a package (`node-gyp`) that is sourced from the npm registry tarball endpoint.

## Important Symbols / Config
- `pkgname=node-gyp`, `pkgver=10.0.1`, `pkgrel=1`: canonical Arch package identity fields used by tooling.
- `depends=('nodejs' 'nodejs-nopt' 'python' 'semver')`: runtime dependency expectations for the packaged tool.
- `makedepends=('npm')`: build-time dependency used for registry/tarball workflow.
- `source=("https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz")`: dynamic source URL template that binds `pkgname` and `pkgver`.
- `noextract=("$pkgname-$pkgver.tgz")`: avoids extraction in this fixture context.
- `sha512sums=(...)`: integrity pin for the tarball.
- `package() { : }`: no-op packaging body, indicating this file is for metadata/validation behavior rather than producing artifacts.

## Dependencies
- Arch packaging semantics (`makepkg` field conventions).
- npm registry tarball layout for package source retrieval.

## Integration Role
Acts as test input under `devtools/test/fixture/version/setup/registry.npmjs.org/`, likely paired with nvchecker assertions to validate version-source detection and/or registry-backed package update checks.

## Risks
- `pkgver` and checksum are static; fixture can drift from live npm content if reused outside controlled tests.
- Empty `package()` would fail real packaging expectations; safe only as a fixture.
- URL template assumes npm path format stability.

## Study Notes
- This fixture emphasizes metadata parsing and source mapping, not build output.
- Tight coupling with companion `nvchecker.assert.toml` confirms intended update source is npm.
