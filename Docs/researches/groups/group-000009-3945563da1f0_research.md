# Group Research: group-000009-3945563da1f0

## Scope summary
This group covers repository-control, contribution policy, packaging metadata, CI/CD automation, release/update governance, documentation build config, and installer configuration schema for `sources/arch-packaging/archinstall`.

## Cross-file observations
- Tooling policy is centralized in `pyproject.toml` with supporting overlays in `.flake8`, `.editorconfig`, and pre-commit.
- Distribution is dual-path: Arch package (`PKGBUILD`) plus Python publishing/CI (`.pypirc`, GitLab publish job).
- ISO build appears in both CI (`.gitlab-ci.yml`) and local script (`build_iso.sh`) with slight implementation differences.
- Governance/docs emphasize guided installer UX while preserving library-first architecture intent.
- Several potential consistency risks exist: version/config duplication, strict Python floor, and schema validity concerns.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/archinstall/.editorconfig_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.flake8_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.git_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.gitignore_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.gitlab-ci.yml_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.pre-commit-config.yaml_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.pypirc_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/.readthedocs.yaml_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/CONTRIBUTING.md_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/LICENSE_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/PKGBUILD_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/README.md_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/build_iso.sh_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/pyproject.toml_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/renovate.json_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/schema.json_research.md`
