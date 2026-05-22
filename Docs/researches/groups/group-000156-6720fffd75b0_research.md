# Group Research: group-000156-6720fffd75b0

## Scope Summary
This group covers the `sources/arch-packaging/aurweb/docker/` subtree, focused on dockerized aurweb operational bootstrap. The files divide into:
- Operator docs (`README.md`).
- Service entrypoints for CA, nginx, MariaDB, git+SSH, FastAPI, cron, redis/valkey, and tests.
- Small static config artifacts (`hypercorn.env`, `localhost.ext`, `logging.conf`).

Across the set, the dominant pattern is lightweight shell initialization with strict mode and `exec "$@"` handoff. Cross-cutting integration points are shared `aurweb-config` mutation, MariaDB socket defaults, TLS cert material in `/data`, and compose-network service naming (e.g., `redis`).

## Cross-File Risks
- Dev-oriented security defaults (world-writable cert artifacts, weak/static DB creds, disabled Redis protected mode) must not be reused in production.
- Some scripts suppress errors (`initdb`), append config repeatedly (`sshd_config`), or make destructive assumptions (`rm -rf` on metrics path, lockfile deletion).
- Tight coupling to container filesystem paths and environment variable presence can cause brittle startups if compose definitions drift.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/docker/README.md_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/ca-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/cgit-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/cron-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/fastapi-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/git-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/hypercorn.env_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/localhost.ext_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/logging.conf_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/mariadb-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/mariadb-init-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/nginx-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/redis-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/sharness-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/smartgit-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/test-mysql-entrypoint.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/tests-entrypoint.sh_research.md`
