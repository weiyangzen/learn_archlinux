# Research: sources/arch-packaging/aurweb/pyproject.toml

## Purpose
`pyproject.toml` is the primary project configuration for `aurweb`: build metadata, runtime/dev dependencies, script entry points, and key toolchain policies (coverage, Ruff, pytest, mypy).

## Important Symbols / Config
- Build/versioning:
- `[tool.poetry]` project metadata (`name = "aurweb"`, `version = "v6.3.4"`, repository/homepage/docs URLs).
- `[tool.poetry-dynamic-versioning]` with `enable = true`, `vcs = "git"`.
- `[build-system]` uses `poetry.masonry.api` and requires `poetry-dynamic-versioning`.
- Runtime policy:
- `[tool.poetry.dependencies]` sets `python = ">=3.10,<3.15"`.
- Includes ASGI, SQL, tracing, Redis, and Arch-specific dependencies (`pyalpm`, `python-alpm`, `srcinfo`, `pygit2`).
- Dev/test policy:
- `[tool.poetry.group.dev.dependencies]` includes coverage/pytest stack.
- `[tool.pytest.ini_options]` enforces coverage flags and parallelized `xdist` execution.
- Quality gates:
- `[tool.coverage.report] fail_under = 95`.
- Ruff target is `py312`, line length 88, selected lint families and explicit ignores.
- mypy is configured with overrides for many third-party imports.
- Operational scripts:
- `[tool.poetry.scripts]` exposes CLI tasks for git auth/serve/update and maintenance jobs (`aurblup`, `notify`, `pkgmaint`, `usermaint`, etc.).

## Dependencies
- Heavy dependency graph spans web serving (`fastapi`, `uvicorn`, `Hypercorn`), DB (`SQLAlchemy`, `alembic`, `mysqlclient`), auth/security (`Authlib`, `bcrypt`), observability (`opentelemetry-*`, Prometheus), and ecosystem tooling.
- `greenlet` is explicitly pinned/commented for Python 3.13 support, indicating proactive compatibility management.

## Integration Role
This file is the control plane for how `aurweb` is built, tested, linted, typed, versioned, and executed in both developer and production contexts. It feeds dependency resolution into `poetry.lock` and defines the command surface used by maintenance and deployment automation.

## Risks
- High `coverage` threshold plus parallelized pytest settings can cause fragile CI if tests are flaky or split behavior changes.
- Large mypy `ignore_missing_imports` override list reduces type-check strictness around critical integrations.
- Coexistence of both WSGI/ASGI-related servers and broad dependency scope increases operational complexity and upgrade coordination burden.

## Study Notes
- The project is clearly production-focused: strong testing standards, explicit linting/typing config, and extensive operational scripts.
- Arch ecosystem integration appears first-class via ALPM and `.SRCINFO` tooling dependencies.
- Dynamic git-based versioning means release/tag hygiene directly impacts produced package versions.
