# Group Research Trace: group-000856-504831cb9cb7

## Scope summary
This group covers CI image orchestration scripts for `btrfs-progs` under `sources/base-system/btrfs-progs/ci/images`. Together they implement a lifecycle of:
1. Base image refresh (`images-base-update`)
2. Image rebuild (`images-build-all` + `docker-build`)
3. Optional containerized execution (`docker-run`)
4. Source branch build/test workflow (`test-build`, `run-tests`)
5. Optional registry publish (`images-push-all`)

Key operational themes are directory-driven conventions (`ci-*`), Docker-centric workflows, and privileged execution requirements for filesystem/device-level tests.

## Cross-cutting risks
- Shell portability inconsistencies (notably Bash-specific expansion under `/bin/sh` in `images-push-all`).
- High-privilege container execution (`--privileged` and `/dev` bind mount).
- Mutable caching/tagging behaviors (`/tmp` tar cache, Docker `latest` tag).
- Limited strict-mode/error hardening in orchestration scripts.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/images-base-update_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/images-build-all_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/images-push-all_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/test-build_research.md`
