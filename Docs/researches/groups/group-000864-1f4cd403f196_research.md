# Group Research: group-000864-1f4cd403f196 (Worker slot 13)

## Scope Summary
This group covers the Rocky Linux 9 CI container toolchain for `btrfs-progs`, including image definition plus helper scripts for image build, container run, source build, and test execution.

## Group-Level Integration View
- `Dockerfile` defines the full build/test runtime and default build command.
- `docker-build` ensures required build-context artifacts and creates the image tag.
- `docker-run` executes the image with privileged `/dev` access needed by filesystem/device tests.
- `test-build` acquires and compiles a selected branch.
- `run-tests` performs targeted test suites with verbose logs.

## Cross-Cutting Risks
- Reproducibility drift from unpinned packages and moving branch tarballs.
- Security exposure from privileged container runtime and host `/dev` bind.
- Environmental sensitivity: kernel/device semantics influence test stability.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/Dockerfile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-rockylinux-9-x86_64/test-build_research.md`
