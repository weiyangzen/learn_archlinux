# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/nvchecker.assert.toml

## Purpose
This assertion fixture defines expected `nvchecker` configuration for the companion PKGBUILD: version tracking from a Git source with a required `v` prefix.

## Important symbols and configuration
- Table: `[vim]`
- `source = "git"`
- `git = "https://github.com/vim/vim.git"`
- `prefix = "v"`

The `prefix` key is the important part for this fixture scenario.

## Dependencies
- Depends on nvchecker-compatible parsing rules for git sources.
- Logically coupled to the companion PKGBUILD’s source tag format (`v${pkgver}`).

## Integration role
Located in the same test fixture directory as the PKGBUILD, this file is likely consumed by assertion or reconciliation tests that compare extracted setup against expected nvchecker TOML structure.

## Risks and edge cases
- If upstream tag naming drops the `v` prefix, this assertion becomes stale.
- The fixture key `[vim]` must stay aligned with any parser conventions mapping package identity.

## Study notes
- Minimal file by design: it isolates one behavior (`prefix = "v"`) without unrelated configuration noise.
