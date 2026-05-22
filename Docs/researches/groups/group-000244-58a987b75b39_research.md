# Group Research Trace: `group-000244-58a987b75b39`

## Scope
Worker slot `14` processed two version-fixture files in:
- `sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix-as-platform/`

The fixture pair models GitHub tag-based version resolution where upstream tags use a `v` prefix and max-tag selection is enabled.

## Group Summary
- The `PKGBUILD` fixture encodes a VCS source URL with `#tag=v${pkgver}`, making prefix-sensitive parsing the central test condition.
- The `nvchecker.assert.toml` fixture configures `source=github`, `github=vim/vim`, `use_max_tag=true`, `prefix=v`, establishing expected updater behavior for the same scenario.
- Together they validate consistency between packaging version fields and nvchecker tag filtering/selection logic.

## Per-file Research Docs Written
1. `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix-as-platform/PKGBUILD_research.md`
2. `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix-as-platform/nvchecker.assert.toml_research.md`
