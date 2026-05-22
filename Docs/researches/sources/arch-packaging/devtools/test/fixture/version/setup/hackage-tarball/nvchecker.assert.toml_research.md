# Research: sources/arch-packaging/devtools/test/fixture/version/setup/hackage-tarball/nvchecker.assert.toml

## Purpose
This TOML fixture defines expected nvchecker source configuration for the paired Haskell PKGBUILD fixture. It asserts that version tracking should use Hackage for `implicit-hie`.

## Important Symbols / Config
- `[haskell-implicit-hie]`: Table key matches PKGBUILD `pkgname`, enabling name-based association in tests.
- `source = "hackage"`: Declares nvchecker backend/provider.
- `hackage = "implicit-hie"`: Upstream package identifier expected to align with PKGBUILD `_hkgname`.

## Dependencies
- Consumed by version-check test harness in devtools.
- Semantically depends on nvchecker configuration schema (`source` provider + provider-specific key).
- Coupled to sibling `PKGBUILD` fixture values (`pkgname`, `_hkgname`, `pkgver`).

## Integration Role
Acts as the assertion-side counterpart to the PKGBUILD input fixture. Test code can parse both files and verify generated or inferred nvchecker config matches this expected table.

## Risks
- Tight string coupling: any rename of `pkgname` or `_hkgname` in PKGBUILD requires synchronized updates here.
- Very compact schema means missing optional metadata may not catch richer real-world config regressions.

## Study Notes
- This file is intentionally minimal and deterministic; it is best read as a golden assertion artifact rather than a reusable nvchecker template.
- The table naming pattern (`[pkgname]`) appears to be a key convention worth confirming across adjacent fixture directories.
