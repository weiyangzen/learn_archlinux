# Group Research Trace: group-000159-5b73aaf9d091

## Scope Summary
This group covers 10 Docker healthcheck scripts under `sources/arch-packaging/aurweb/docker/health/`. The set implements lightweight liveness/readiness checks for core aurweb services (`ca`, `redis`, `mariadb`, `git/sshd`, `smartgit`, `cgit-fastapi`, `fastapi`, `nginx`) and observability services (`prometheus`, `tempo`).

Common patterns:
- `exec` is used in all scripts to propagate real exit status directly.
- Two probe styles dominate:
  - Process-based (`pgrep`) for low overhead.
  - Network/HTTP-based (`curl`, `wget`, `/dev/tcp`) for endpoint reachability.
- Most healthchecks are configured with `interval: 3s` in compose, favoring quick orchestration feedback.

Cross-cutting risks:
- Process-based probes can miss app-level failure modes.
- Several HTTPS checks use insecure TLS (`-k`) for local certificate bootstrap.
- Prometheus/Tempo scripts include compose TODO hints that status endpoint choice may need refinement.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/ca.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/cgit.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/fastapi.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/mariadb.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/nginx.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/prometheus.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/redis.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/smartgit.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/sshd.sh_research.md`
- `Docs/researches/sources/arch-packaging/aurweb/docker/health/tempo.sh_research.md`
