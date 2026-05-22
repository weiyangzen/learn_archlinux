# Group Research Trace: `group-000858-bebbdd7418a7`

## Scope Summary
This group covers the CentOS 8 CI image toolchain for `btrfs-progs` under `sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64`. The files collectively implement image build, container run policy (privileged with `/dev` bind), branch source acquisition, and a deterministic test target sequence.

## Key Integration Flow
1. `docker-build` builds `kdave/<image>` from `Dockerfile`.
2. Container defaults to executing `test-build` (branch build path).
3. `docker-run` allows custom docker args and command override while preserving required device access.
4. `run-tests` executes the selected `make` test suites against the built tree.

## Per-file Research Docs Written
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/Dockerfile_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-build_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/docker-run_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/run-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/images/ci-centos-8-x86_64/test-build_research.md`

## Notes
No binary/unreadable inputs were present in this manifest; all sources were plain text and reviewed directly.
