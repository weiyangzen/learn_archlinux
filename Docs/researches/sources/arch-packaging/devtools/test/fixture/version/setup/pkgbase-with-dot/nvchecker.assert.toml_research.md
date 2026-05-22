# Research: `sources/arch-packaging/devtools/test/fixture/version/setup/pkgbase-with-dot/nvchecker.assert.toml`

## Purpose
Fixture assertion/config for nvchecker-based version lookup, targeting the same dotted package identity as the companion PKGBUILD (`git.smash`).

## Important Symbols / Config
- TOML table key: `["git.smash"]`.
  - Uses quoted key syntax to legally represent dotted package names without nested-table interpretation.
- `source = "git"`: version source backend is git tags/refs.
- `git = "https://github.com/anthraxx/git-smash.git"`: upstream repository endpoint.
- `prefix = "v"`: expected tag prefix normalization (e.g., `v0.1.0` -> `0.1.0`).

## Dependencies
- Coupled with the fixture `PKGBUILD` fields (`pkgname`, `pkgver`, `url`) in the same directory.
- Interpreted by devtools/nvchecker assertion workflow in version tests.

## Integration Role
Defines how automated version discovery should resolve the package version for a dotted identifier; validates parser correctness for quoted TOML keys and prefix-stripped git tags.

## Risks
- If upstream tag conventions or repo URL change, fixture expectations may no longer reflect reality.
- Mis-handling of quoted dotted keys would silently map to wrong package identity in tooling.
- Prefix assumptions (`v`) can cause false mismatch if upstream switches tagging format.

## Study Notes
- The key quoting strategy is the core edge-case behavior this file carries.
- Minimal config intentionally isolates source-resolution semantics from broader nvchecker options.
