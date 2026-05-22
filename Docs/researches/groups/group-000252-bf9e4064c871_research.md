# Group Research Trace: group-000252-bf9e4064c871

## Scope Summary
Group `group-000252-bf9e4064c871` covers one devtools fixture pair under `gitlab-tarball-multi-group-as-platform`: a `PKGBUILD` input and an `nvchecker.assert.toml` expected-assertion output. The pair validates GitLab subgroup path handling and max-tag interpretation in version discovery workflows.

## Per-File Docs Written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group-as-platform/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-tarball-multi-group-as-platform/nvchecker.assert.toml_research.md`

## Group Observations
- The fixture intentionally separates `pkgver` (`7.0.10`) from tarball version (`8.0.0`) to exercise source-based version logic.
- Assertion config preserves full GitLab path `kicad/libraries/kicad-packages3D` and enables `use_max_tag`.
- This group is test-oriented metadata and not production package behavior.
