# Group Research Trace: group-000857-a43f6830f7c5

## Scope summary
This group covers the AlmaLinux 10 x86_64 CI image workflow for `btrfs-progs`: image build (`docker-build` + `Dockerfile`), container execution with privileged device access (`docker-run`), source build/bootstrap (`test-build`), and post-build test suite execution (`run-tests`).

## Cross-file integration notes
- `docker-build` ensures `devel.tar.gz` exists so Docker `COPY` in `Dockerfile` succeeds.
- `Dockerfile` packages toolchain/runtime deps and sets default command to `./test-build devel --disable-documentation`.
- `test-build` reuses local tarball or downloads branch tarball, extracts, and runs `ci/build-default`.
- `docker-run` is the intended launcher for privileged `/dev`-aware runs and optional command overrides.
- `run-tests` executes ordered make-based test targets against built tree.

## Key systemic risks
- Security posture is intentionally permissive (`--privileged`, `/dev` bind mount) for low-level filesystem tests.
- Dependency/repository drift in `yum` installs and unpinned branch tarball downloads can reduce reproducibility.
- Build and test are split stages; orchestration must explicitly invoke tests after successful build.

## Per-file research docs written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/Dockerfile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-almalinux-10-x86_64/test-build_research.md`
