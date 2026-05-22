# Group Research: group-000243-e235fbfc8ec5

## Scope summary
Group `group-000243-e235fbfc8ec5` contains two text fixtures under `sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/`. Together they validate version-source setup behavior for GitHub tags that include a leading `v`.

## Cross-file integration notes
- `PKGBUILD` expresses the source tag pattern as `#tag=v${pkgver}`.
- `nvchecker.assert.toml` encodes the equivalent expectation as `prefix = "v"` for a git source.
- The pair forms a parser/assertion fixture set for tooling in `devtools` test paths.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/github-git-v-prefix/nvchecker.assert.toml_research.md`
