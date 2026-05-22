# Group Research Trace: `group-000160-e4e5e0f97583`

## Scope summary
This group covers 14 aurweb Docker helper scripts under `sources/arch-packaging/aurweb/docker/scripts/`. The set spans:
- environment/bootstrap installers (`install-deps.sh`, `install-python-deps.sh`);
- service entrypoints (CA, FastAPI, nginx, cgit, valkey/redis, smartgit, sshd, cron);
- test orchestration (`run-sharness.sh`, `run-pytests.sh`, `run-tests.sh`);
- CA JSON mutation utility (`update-step-config`).

Across files, the integration pattern is container-first process replacement via `exec`, with shared assumptions around Arch package layout, `/data` volume artifact export, and companion runtime config paths.

## Cross-cutting observations
- Dependency/bootstrap scripts intentionally trade strict reproducibility for convenience (`pacman -Syu`, system-level Poetry installs).
- Test scripts export CI artifacts and include permissive file modes to support host-container sharing.
- Several launchers omit argument/config validation, delegating correctness to orchestrator and image provisioning.
- Security-sensitive defaults appear in a few places (world-writable sockets/files, exposed bind addresses/ssh port), acceptable for dev but notable for hardened deployments.

## Per-file research docs
1. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/install-deps.sh_research.md`
2. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/install-python-deps.sh_research.md`
3. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-ca.sh_research.md`
4. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-cgit.sh_research.md`
5. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-cron.sh_research.md`
6. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-fastapi.sh_research.md`
7. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-nginx.sh_research.md`
8. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-pytests.sh_research.md`
9. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-redis.sh_research.md`
10. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-sharness.sh_research.md`
11. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-smartgit.sh_research.md`
12. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-sshd.sh_research.md`
13. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/run-tests.sh_research.md`
14. `Docs/researches/sources/arch-packaging/aurweb/docker/scripts/update-step-config_research.md`
