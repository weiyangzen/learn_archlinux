# Folder Research: sources/arch-packaging/aurweb

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 28
- Recursive files: 522
- Direct child folders: 19

## Direct Child Folders

- `sources/arch-packaging/aurweb/.gitlab`
- `sources/arch-packaging/aurweb/.tx`
- `sources/arch-packaging/aurweb/LICENSES`
- `sources/arch-packaging/aurweb/aurweb`
- `sources/arch-packaging/aurweb/cache`
- `sources/arch-packaging/aurweb/ci`
- `sources/arch-packaging/aurweb/conf`
- `sources/arch-packaging/aurweb/doc`
- `sources/arch-packaging/aurweb/docker`
- `sources/arch-packaging/aurweb/examples`
- `sources/arch-packaging/aurweb/logs`
- `sources/arch-packaging/aurweb/migrations`
- `sources/arch-packaging/aurweb/po`
- `sources/arch-packaging/aurweb/schema`
- `sources/arch-packaging/aurweb/static`
- `sources/arch-packaging/aurweb/templates`
- `sources/arch-packaging/aurweb/test`
- `sources/arch-packaging/aurweb/upgrading`
- `sources/arch-packaging/aurweb/util`

## Direct File Signals

### `sources/arch-packaging/aurweb/.dockerignore`

- Status: `OK`
- Defines files and directories excluded from Docker build context to keep images smaller and avoid leaking local artifacts.
- - Excludes runtime config files under `conf/` (`config`, sqlite variants, docker config).

### `sources/arch-packaging/aurweb/.editorconfig`

- Status: `OK`
- Sets repository-wide baseline text formatting defaults across editors.
- - `root = true` prevents parent `.editorconfig` inheritance.

### `sources/arch-packaging/aurweb/.env`

- Status: `OK`
- Provides default environment values for local Docker Compose/development runs.
- - Backend/runtime: `FASTAPI_BACKEND`, `FASTAPI_WORKERS`.

### `sources/arch-packaging/aurweb/.git`

- Status: `OK`
- Submodule gitdir pointer file linking this working tree to parent repository’s `.git/modules/...` storage.
- - Single directive: `gitdir: ../../../.git/modules/sources/arch-packaging/aurweb`.

### `sources/arch-packaging/aurweb/.git-blame-ignore-revs`

- Status: `OK`
- Lists revisions Git blame should ignore to preserve semantic attribution when style-only commits rewrite many lines.
- - Contains one commit hash labeled `# style: Run pre-commit`.

### `sources/arch-packaging/aurweb/.gitignore`

- Status: `OK`
- Defines untracked artifacts to exclude from Git, covering build outputs, local configs, test artifacts, and dev tooling caches.
- - Ignores runtime/config outputs: `conf/config*`, `aur.git/`, sqlite files.

### `sources/arch-packaging/aurweb/.gitlab-ci.yml`

- Status: `OK`
- Defines GitLab CI pipeline for linting, testing, and review-environment deployment/provisioning/teardown.
- - Global image: `archlinux:base-devel`; caches `.pkg-cache`, `.venv`, `.pre-commit`.

### `sources/arch-packaging/aurweb/.mailmap`

- Status: `OK`
- Normalizes contributor identity mappings (name/email aliases) for Git history reporting.
- - Maps legacy usernames and alternate emails to canonical maintainer identities.

### `sources/arch-packaging/aurweb/.pre-commit-config.yaml`

- Status: `OK`
- Configures pre-commit hooks for baseline repository hygiene and Python lint/format enforcement.
- - Uses `pre-commit-hooks` set (large file check, merge conflict check, TOML check, whitespace/newline cleanup, debug statements).

### `sources/arch-packaging/aurweb/AUTHORS`

- Status: `OK`
- Human-readable project credits: current/past maintainers, contributors workflow note, and legacy translation acknowledgments.
- - Maintainer sections with active year ranges.

### `sources/arch-packaging/aurweb/CONTRIBUTING.md`

- Status: `OK`
- Defines contribution channels, coding/testing expectations, and local development entry points.
- - Submission paths: aur-dev mailing list or GitLab merge requests.

### `sources/arch-packaging/aurweb/COPYING`

- Status: `OK`
- Contains the full GNU GPL v2 license text governing redistribution/modification rights and obligations.
- - License version: GPL-2.0 (June 1991), with “or later” language shown in guidance template.

### `sources/arch-packaging/aurweb/Dockerfile`

- Status: `OK`
- Builds the `aurweb:latest` container image used by compose services, tests, and CI-like local environments.
- - Base image: `archlinux:base-devel`.

### `sources/arch-packaging/aurweb/INSTALL`

- Status: `OK`
- Provides bare-metal deployment instructions for a full aurweb installation (web, DB, git/ssh, optional cache/services).
- - Nginx examples for FastAPI proxying, cgit integration, and smart HTTP git backend.

### `sources/arch-packaging/aurweb/README.md`

- Status: `OK`
- Top-level project overview: what aurweb is, repository layout, key documentation links, and communication channels.
- - Defines aurweb scope (web UI, SSH/Git interface, community/package-maintainer workflows).

### `sources/arch-packaging/aurweb/TESTING`

- Status: `OK`
- Step-by-step guide for setting up development/testing environments via Docker or bare metal, then running full and targeted tests.
- - Docker workflow: build image, bring up stack, optional dummy data generation.

### `sources/arch-packaging/aurweb/alembic.ini`

- Status: `OK`
- Base Alembic configuration for database migrations and migration-related logging.
- - `script_location = migrations` points Alembic to migration scripts.

### `sources/arch-packaging/aurweb/cliff.toml`

- Status: `OK`
- Configures `git-cliff` changelog generation using conventional commit parsing and grouped output formatting.
- - Custom body template groups commits by parser-defined categories.

### `sources/arch-packaging/aurweb/docker-compose.aur-dev.yml`

- Status: `OK`
- Production-leaning compose overlay for aur-dev-like deployments, mostly adjusting restart policy and persistent volume wiring.
- - Enables `restart: always` on core long-running services (`redis`, `mariadb`, `git`, `smartgit`, `cgit-fastapi`, `fastapi`, `nginx`).

### `sources/arch-packaging/aurweb/docker-compose.override.yml`

- Status: `OK`
- Local development override for base compose stack, favoring bind mounts and host-visible data for rapid iteration.
- - Binds `./data` into multiple services for local artifact visibility.

### `sources/arch-packaging/aurweb/docker-compose.yml`

- Status: `OK`
- Defines the full multi-service aurweb container topology for app runtime, tests, and observability helpers.
- - Core runtime chain: `mariadb`/`mariadb_init` -> `git`/`smartgit`/`cgit-fastapi`/`cron`/`redis` -> `fastapi` -> `nginx`.

### `sources/arch-packaging/aurweb/gunicorn.conf.py`

- Status: `OK`
- Provides Gunicorn lifecycle hook required for Prometheus multiprocess metric cleanup.
- - Defines `child_exit(server, worker)` calling `multiprocess.mark_process_dead(worker.pid)`.

### `sources/arch-packaging/aurweb/logging.conf`

- Status: `OK`
- Default logging configuration for development/general runtime with INFO-level service logs and debug-capable handlers.
- - Loggers configured: `root`, `aurweb`, `uvicorn`, `hypercorn`, `alembic`.

### `sources/arch-packaging/aurweb/logging.prod.conf`

- Status: `OK`
- Production-leaning logging profile with quieter third-party server/migration logs.
- - Keeps `aurweb` at INFO.

### `sources/arch-packaging/aurweb/logging.test.conf`

- Status: `OK`
- Testing-focused logging profile with increased aurweb verbosity to support assertions and debugging.
- - `aurweb` logger level set to DEBUG with explicit comment explaining test expectation.

### `sources/arch-packaging/aurweb/poetry.lock`

- Status: `OK`
- `poetry.lock` is the fully resolved dependency lock for the `aurweb` Python project, generated by Poetry 2.2.1. It pins exact versions, wheel/sdist hashes, and environment markers to guarantee deterministic installs a...
- - `[metadata]`

### `sources/arch-packaging/aurweb/pyproject.toml`

- Status: `OK`
- `pyproject.toml` is the primary project configuration for `aurweb`: build metadata, runtime/dev dependencies, script entry points, and key toolchain policies (coverage, Ruff, pytest, mypy).
- - Build/versioning:

### `sources/arch-packaging/aurweb/renovate.json`

- Status: `OK`
- `renovate.json` defines automated dependency-update behavior for Renovate Bot in the `aurweb` repository.
- - `"$schema": "https://docs.renovatebot.com/renovate-schema.json"`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
