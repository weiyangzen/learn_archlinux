# Research: sources/arch-packaging/devtools/test/fixture/version/setup/cpan.org/nvchecker.assert.toml

## Purpose
Assertion/config fixture for nvchecker-based version detection using CPAN as upstream source for `perl-locale-po`.

## Important Symbols / Config
- `[perl-locale-po]`: section key matching the package identity under test.
- `source = "cpan"`: selects nvchecker CPAN backend.
- `cpan = "Locale-PO"`: upstream CPAN distribution name expected by checker logic.

## Dependencies
- Depends on nvchecker TOML schema and its `cpan` source plugin semantics.
- Coupled to sibling `PKGBUILD` fixture through package/distribution identity mapping.

## Integration Role
- Acts as expected-check input for version test setup in `devtools/test/fixture/version/setup/cpan.org`.
- Provides deterministic source-selection data so test logic can verify correct CPAN resolution behavior.

## Risks
- Distribution name mismatch (`Locale-PO` vs pkgname conventions) would cause false failures or incorrect lookup.
- If nvchecker backend semantics change, this minimal config may become insufficient without additional keys.

## Study Notes
- File is intentionally minimal; likely meant to isolate CPAN backend wiring.
- The decisive linkage is package key `perl-locale-po` to CPAN distribution `Locale-PO`.
