# Research: sources/arch-packaging/devtools/test/fixture/version/setup/github-tarball/nvchecker.assert.toml

## Purpose
This file is a compact assertion/config fixture for nvchecker-related version detection in the same GitHub tarball test setup. It defines where to track versions for `git-smash`.

## Important Symbols / Config
- Table: `[git-smash]` binds configuration to package identity.
- `source = "git"`: instructs version lookup from Git tags/refs rather than release API or static pages.
- `git = "https://github.com/anthraxx/git-smash.git"`: upstream repository endpoint.
- `prefix = "v"`: expected tag prefix normalization (e.g., `v0.1.0` -> `0.1.0`).

## Dependencies
- Consumed by nvchecker-compatible logic or test harness that interprets TOML.
- Semantically linked to neighboring `PKGBUILD` fixture through shared project (`git-smash`) and version format expectations.

## Integration Role
- Serves as expected assertion/config input for version setup tests under `devtools/test/fixture/version/setup/github-tarball`.
- Validates that version extraction from Git tags with `v` prefix can be reconciled against PKGBUILD `pkgver` conventions.

## Risks
- Tag scheme mismatch risk if upstream drops/changes `v`-prefixed tags.
- If tests assume network or current upstream state, fixture determinism can degrade over time.
- Minimal config surface means edge cases (pre-releases, annotated tags, alternate branches) are not represented here.

## Study Notes
- This is intentionally minimal and focused on one normalization rule (`prefix`).
- Best read together with `PKGBUILD` fixture to understand end-to-end expected version mapping.
