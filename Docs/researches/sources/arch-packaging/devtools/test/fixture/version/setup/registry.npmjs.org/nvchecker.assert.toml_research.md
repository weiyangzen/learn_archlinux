## Source
`sources/arch-packaging/devtools/test/fixture/version/setup/registry.npmjs.org/nvchecker.assert.toml`

## Purpose
Minimal nvchecker assertion fixture that declares how the `node-gyp` package version should be resolved (from npm).

## Important Symbols / Config
- `[node-gyp]`: table key matching the package identity expected by the test fixture set.
- `source = "npm"`: explicitly selects nvchecker’s npm backend.
- `npm = "node-gyp"`: npm package name to query.

## Dependencies
- nvchecker TOML schema and npm source plugin/backend.
- Name alignment with the fixture `PKGBUILD` (`pkgname=node-gyp`) for consistent cross-file assertions.

## Integration Role
Provides expected version-source configuration for tests in `devtools/test/fixture/version/setup/registry.npmjs.org/`, complementing `PKGBUILD` so test logic can compare package metadata and updater source behavior.

## Risks
- Extremely concise fixture: missing optional knobs (e.g., custom registry, regex constraints) means limited coverage.
- Any mismatch between table name/npm key and PKGBUILD naming would break fixture coherence.

## Study Notes
- This is a directed assertion fixture, not a general nvchecker config.
- Its value is in verifying source selection (`npm`) and package mapping, not advanced update policies.
