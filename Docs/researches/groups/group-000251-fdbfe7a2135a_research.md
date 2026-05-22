# Group Research: group-000251-fdbfe7a2135a

## Scope Summary
This group contains two tightly-coupled test fixture files under `sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/`. Together they validate source/version metadata extraction for a split PKGBUILD that references a GitLab tarball in a multi-group namespace, with expected nvchecker git mapping.

## Cross-File Integration
- `PKGBUILD` provides package metadata and a GitLab archive tarball URL.
- `nvchecker.assert.toml` provides expected normalized upstream (`source = "git"`, `.git` URL).
- Main test concern is correct translation from tarball source form to git source form in grouped GitLab paths.

## Potential Risks Observed
- Version mismatch between `pkgver` and tarball version could break simplistic comparators.
- Split package (`pkgname` expansion) versus single assertion table may be a deliberate test constraint requiring careful interpretation.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group/nvchecker.assert.toml_research.md`
