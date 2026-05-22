# Group Research: group-000250-9dd9561e68d4

## Scope summary
This group covers a devtools version-test fixture pair for GitLab git sources with multi-group namespace handling in "as-platform" mode. The files jointly encode package-source metadata (`PKGBUILD`) and expected nvchecker interpretation (`nvchecker.assert.toml`).

## Cross-file integration
- `PKGBUILD` provides split-package metadata and multiple commit-pinned GitLab VCS sources under `kicad/libraries/*`.
- `nvchecker.assert.toml` asserts the normalized version-check mapping for `kicad-library` to `kicad/libraries/kicad-packages3D` with `use_max_tag = true`.
- Together they test parser correctness for GitLab subgroup paths and package-to-source mapping.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/devtools/test/fixture/version/setup/gitlab-git-multi-group-as-platform/nvchecker.assert.toml_research.md`

## Noted risks at group level
- Partial assertion coverage: one nvchecker target vs multiple GitLab sources in `PKGBUILD`.
- Potential maintenance drift if `pkgbase`/repo paths change without synchronized fixture updates.
