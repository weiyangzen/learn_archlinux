# Research: sources/arch-packaging/devtools/test/fixture/version/setup/static.crates.io/PKGBUILD

## Purpose
This fixture PKGBUILD is a controlled test input for devtools version-checking logic. It intentionally points `source` at a crates.io crate tarball while the package metadata (`pkgname=shotgun`) resembles an Arch package context, enabling tests to validate parser behavior and source-origin handling.

## Important Symbols / Config
- `pkgname=shotgun`, `pkgver=0.3.5`, `pkgrel=8`: baseline version tuple used by tests.
- `source=("https://static.crates.io/crates/shotgun/shotgun-$pkgver.crate")`: key line under test; binds source URL to `pkgver`.
- `depends=('ruby')`, `url='http://polyglot.rubyforge.org/'`: metadata appears Ruby-centric and not aligned with crates.io source, likely intentional for fixture realism/noise.
- `noextract=("${pkgname#*-}-${pkgver}.gem")`: inert/odd for `.crate` source; useful to exercise tooling tolerance for irrelevant fields.
- `sha256sums=('59d66ef5e3c166431c39cb8b7c1d02af419051352f27912f6a43981b3def16af')`: fixed checksum for deterministic fixture behavior.
- `package() { : }`: no-op package function; confirms file is not meant for actual build output.

## Dependencies
- Semantic dependency on Arch PKGBUILD field parsing rules.
- Test-coupled dependency on crates.io URL format and `pkgver` interpolation.
- Logical pair with `nvchecker.assert.toml` in the same fixture directory for version assertion.

## Integration Role
This file acts as the source-of-truth package manifest fixture for version-detection tests in `devtools/test/fixture/version/setup/static.crates.io/`. Test code likely reads this PKGBUILD, extracts upstream hints, and compares resolved version behavior against expected assertions.

## Risks
- Mixed ecosystem signals (Ruby metadata vs Rust crate source) may confuse future maintainers if fixture intent is undocumented in tests.
- External host pattern assumptions (`static.crates.io`) can become stale if upstream URL conventions change.
- `noextract` `.gem` mismatch may be misread as accidental error, causing unnecessary cleanup that could alter test coverage.

## Study Notes
- Treat as synthetic fixture, not production package spec.
- Most test value sits in `pkgver` + crates.io `source` interaction and its relationship to assertion config.
- If version tests fail, inspect this file and the paired assertion TOML together first.
