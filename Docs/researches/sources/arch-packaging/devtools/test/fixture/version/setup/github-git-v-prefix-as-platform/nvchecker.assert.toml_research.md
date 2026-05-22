# Research: `nvchecker.assert.toml`

## Purpose
This assertion/config fixture defines how version checking should interpret upstream tags for the paired `PKGBUILD` fixture. It encodes GitHub-based lookup with a required `v` tag prefix.

## Important Symbols and Config
- `[vim]`: package key under test; should map to `pkgname=vim` in paired fixture data.
- `source = "github"`: uses GitHub release/tag provider logic.
- `github = "vim/vim"`: repository coordinate used for tag scanning.
- `use_max_tag = true`: selects the maximal available tag under configured constraints.
- `prefix = "v"`: critical rule that constrains/normalizes tags like `v9.1.0131`.

## Dependencies
- Logical dependency on nvchecker-compatible parser and assertion harness in devtools tests.
- Data dependency on reachable tag metadata from `vim/vim` (in real execution; fixture itself is static text).

## Integration Role
- Acts as expected-behavior companion to `PKGBUILD` in `test/fixture/version/setup/github-git-v-prefix-as-platform/`.
- Drives verification that version setup for GitHub sources correctly handles `v`-prefixed tags when determining candidate versions.

## Risks and Observations
- If test code ignores `prefix`, it may compare raw tags incorrectly and fail this scenario.
- `use_max_tag=true` can surface edge ordering bugs when tag formats vary.
- Tight coupling to section name `[vim]`; renaming fixture package without updating this file can break assertions.

## Study Notes
- Minimal but high-signal fixture: all lines directly influence version-discovery behavior.
- Best interpreted together with source URL fragment `#tag=v${pkgver}` from the sibling `PKGBUILD`.
