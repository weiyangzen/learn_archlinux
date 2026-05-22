# Research: sources/arch-packaging/archinstall/pyproject.toml

## Purpose
Canonical Python project metadata and tooling configuration hub (build system, dependencies, lint/type/test policy).

## Important symbols/config
- Build backend: `setuptools.build_meta`; `requires = ["setuptools>=77"]`.
- Project metadata: `name=archinstall`, `version=4.3`, `requires-python=>=3.14`, console script `archinstall = archinstall.main:main`.
- Pinned runtime deps: `pyparted`, `pydantic`, `cryptography`, `textual`, `markdown-it-py`, `linkify-it-py`.
- Optional extras: `log`, `dev`, `doc`.
- Strict static-analysis posture: `mypy strict = true`, broad Ruff rule selection, Pylint profile, pytest options.
- Packaging includes locale/catalog JSON assets via setuptools package-data globbing.

## Dependencies
- Central dependency authority for package managers and dev tooling.
- Coupled to `renovate.json` custom managers for Arch repo-based version tracking.

## Integration role
Unifies build and quality gates across local dev, pre-commit, CI, and downstream packaging.

## Risks
- `requires-python >=3.14` is aggressive and can reduce ecosystem compatibility.
- Potential metadata inconsistency: `[project].readme = "README.md"` plus `[tool.setuptools.dynamic].readme` referencing `README.rst`/`USAGE.rst` (files may not exist/overlap intent).
- Heavy version pinning increases maintenance churn and update coordination cost.

## Study notes
This file is the project’s most important technical control plane; changes here ripple across packaging, lint, CI, and contributor experience.
