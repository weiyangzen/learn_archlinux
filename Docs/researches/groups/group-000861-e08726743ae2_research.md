# Group Research: group-000861-e08726743ae2

## Scope Summary
This group covers the openSUSE Leap 15.3 CI image toolkit for `btrfs-progs`: one Dockerfile plus four helper scripts that build the image, run the container with required privileges/devices, fetch and build source branches, and execute a selected test suite.

## Cross-File Integration Notes
- `docker-build` guarantees `devel.tar.gz` exists for Docker context compatibility with `Dockerfile` `COPY`.
- `Dockerfile` installs toolchain/test dependencies and sets default `CMD` to `test-build devel --disable-documentation --disable-zoned`.
- `test-build` can use seeded local tarball or fetch from GitHub, then runs upstream `ci/build-default`.
- `docker-run` provides privileged execution and `/dev` bind mount needed for low-level storage tests.
- `run-tests` executes a deterministic sequence of make-based test targets with verbose dump logging.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/Dockerfile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-15.3-x86_64/test-build_research.md`
