# Group Research: group-000198-5a1af9da4db2

## Scope Summary
This group covers three aurweb testing Jinja2 templates under `sources/arch-packaging/aurweb/templates/testing/`. Together they generate synthetic packaging metadata for two test pipelines:
- git-repository fixture generation (`PKGBUILD` and `.SRCINFO`) in `aurweb/testing/git.py`
- mock ALPM database construction (`desc` records) in `aurweb/testing/alpm.py`

The templates prioritize deterministic, minimal fixtures over full Arch packaging fidelity.

## Cross-File Observations
- All templates hard-code `pkgrel=1` semantics.
- Test metadata intentionally simplifies architecture handling (`any` / `arch`).
- Rendering contracts depend on model-field naming consistency (`PackageBase.Name` vs `PackageBase.name`).
- Output validity relies on caller-side context shaping (quoting arrays, provides list quality).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/templates/testing/PKGBUILD.j2_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/testing/SRCINFO.j2_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/templates/testing/alpm_package.j2_research.md`
