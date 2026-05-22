# Group Research: group-000862-d65fc8a45850

## Scope Summary
This group covers the `btrfs-progs` CI image toolkit for `ci-openSUSE-Leap-16.0-x86_64`: one Dockerfile plus four helper scripts for build, run, and test orchestration.

## Cross-File Integration
- `docker-build` builds/tagges the image and guarantees `devel.tar.gz` exists for Docker `COPY` compatibility.
- `Dockerfile` provisions all packages and sets default container command to `./test-build devel --disable-documentation --disable-zoned`.
- `test-build` resolves source tarball (local cache or download) and invokes `ci/build-default` in extracted tree.
- `docker-run` executes container with privileged mode and host `/dev` bind mount to support device-oriented tests.
- `run-tests` executes a curated `make` test target sequence with dump logging.

## Main Risk Themes
- Reproducibility drift from unpinned distro packages and mutable container base tag.
- Security exposure from privileged container execution with host `/dev` passthrough.
- Limited integrity checks for downloaded source archives.
- Potential coverage blind spots due to forced `--disable-zoned` in default path.

## Per-File Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/Dockerfile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-openSUSE-Leap-16.0-x86_64/test-build_research.md`
