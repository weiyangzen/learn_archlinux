# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-git-as-platform/nvchecker.assert.toml

## Purpose
This assertion fixture defines the expected nvchecker config emitted/interpreted for the companion PKGBUILD case: GitHub treated as the source platform.

## Important symbols and configuration
- Table: `[minisign]`
- `source = "github"`
- `github = "jedisct1/minisign"`
- `use_max_tag = true`

Key behavior marker is `source = "github"`, which distinguishes this case from plain `source = "git"` fixtures.

## Dependencies
- Depends on nvchecker TOML schema support for `github` source entries.
- Coupled to parser/test logic that converts PKGBUILD VCS source patterns into GitHub project identifiers.

## Integration role
This file serves as expected-output/expected-state data for version setup tests in `devtools`, paired with the local PKGBUILD fixture in the same directory.

## Risks and edge cases
- If repository ownership/name changes, fixture expectation becomes stale.
- `use_max_tag = true` can hide ordering nuances if tag strategy changes upstream.
- Tight coupling to package key `[minisign]`; parser keying changes would require fixture updates.

## Study notes
- Minimal fixture by design, isolating platform classification rather than broader nvchecker options.
- It documents intended canonical mapping: `git+github URL` -> `source="github"` with `owner/repo` tuple.
