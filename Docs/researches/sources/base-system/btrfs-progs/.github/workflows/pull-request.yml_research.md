# Research: sources/base-system/btrfs-progs/.github/workflows/pull-request.yml

## Purpose
Run a simplified but meaningful build-and-test pipeline for pull requests targeting `devel` or `master`.

## Important Symbols/Config
- Workflow name: `Pull request build and tests`.
- Trigger: `pull_request` on `devel`, `master`.
- Build config: `./configure --disable-documentation --enable-experimental`.
- Build checks include normal and static targets (`static`, `btrfs.box.static`).
- Runtime suites: `test-cli`, `test-mkfs`, `test-check`, `test-check-lowmem`, `test-misc`, `test-fuzz`.
- Failure logs uploaded via wildcard `tests/*-results.txt`.
- Musl container build step is present but commented out.

## Dependencies
- Actions: checkout, upload-artifact.
- APT deps: full compile/test set incl. `attr`, `jq`, `libaio-dev`, `liburing-dev`.
- Requires `modprobe btrfs` and `sudo` for runtime tests.

## Integration Role
Provides early contributor feedback with moderate cost, front-running heavier post-merge workflows.

## Risks
- Narrower than `devel.yml`; some regressions surface only after merge.
- Experimental mode always enabled may not represent conservative downstream builds.
- Commented-out musl job means no PR-time libc portability signal.

## Study Notes
- Well balanced for PR latency, with strong core functional checks.
