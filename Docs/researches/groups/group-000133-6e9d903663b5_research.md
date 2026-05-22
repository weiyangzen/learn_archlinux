# Group Research: group-000133-6e9d903663b5

## Group Summary
This group covers dependency and maintenance governance for `sources/arch-packaging/aurweb`: the resolved lock graph (`poetry.lock`), project/toolchain declaration (`pyproject.toml`), and update automation policy (`renovate.json`). Together they define reproducibility, quality gates, runtime surface, and dependency upgrade flow.

## Cross-File Observations
- `pyproject.toml` declares broad, production-oriented runtime and tooling constraints.
- `poetry.lock` realizes those constraints into exact pinned artifacts with hashes and marker-based platform handling.
- `renovate.json` controls how dependency changes are surfaced, with conservative policy for Python version movement.
- The stack mixes web/API, DB, Arch packaging libraries, and telemetry, so upgrade coordination is a recurring concern.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/aurweb/poetry.lock_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/pyproject.toml_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/renovate.json_research.md`
