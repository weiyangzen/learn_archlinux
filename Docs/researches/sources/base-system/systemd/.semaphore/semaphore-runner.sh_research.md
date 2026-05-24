# Research: sources/base-system/systemd/.semaphore/semaphore-runner.sh

Source group: `group-008411-7954642ae884`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/.semaphore/semaphore-runner.sh`

### Purpose
CI driver script for Semaphore that provisions an LXC container, prepares a Debian build/test environment, builds a source package from upstream `systemd` + Debian packaging, then runs Debian `autopkgtest` inside that container.

### Important Symbols / Configuration
- `set -eux -o pipefail`: strict/trace mode; fail fast on command errors and pipeline failures.
- Env-tunable defaults:
  - `DISTRO=debian`, `RELEASE=trixie`, `ARCH=amd64`
  - `SALSA_URL`, `BRANCH=debian/master` for packaging fetch
  - `CACHE_DIR`, `AUTOPKGTEST_DIR`, `ARTIFACTS_DIR`
  - `PHASES=(${@:-SETUP RUN})` supports phased execution.
- `create_container()`:
  - Creates LXC via `lxc-create ... -t download`.
  - Writes `config.systemd_upstream` to unconfine AppArmor, adjust mount auto behavior, and force unified cgroup hierarchy via `lxc.init.cmd`.
  - Performs in-container apt/network prep, backports enablement, package installs, and service toggles.
- `SETUP` phase:
  - Host prep: apt sources/backports, install `lxc` and tooling, clone `autopkgtest`.
- `RUN` phase:
  - Fetches Debian packaging branch, overlays `debian/` directory.
  - Rewrites changelog for an upstream test build.
  - Drops Debian patches, truncates tests at `# NOUPSTREAM`, enables `--werror`, sets source format `1.0`.
  - Builds source package (`dpkg-buildpackage -S`), then runs `autopkgtest` with LXC backend and build/profile env overrides.
  - Accepts exit code `2` (skipped tests).

### Dependencies
- Host: `sudo`, `lxc`, `git`, `dpkg-dev`, `fakeroot`, `python3-debian`, `python3-jinja2`, Ubuntu apt/backports.
- Container: Debian apt repos + backports, `eatmydata`, build deps/tools (`debhelper`, `tree`, `libpwquality-dev`, `rpm`, `libcurl4-openssl-dev`, `libarchive-dev`), `dhclient`.
- External sources: Debian Salsa repos for `systemd` packaging and `autopkgtest`.

### Integration Role
Bridges Semaphore job steps and Debian CI workflow. It makes upstream `systemd` testable in a Debian-like packaging/testing pipeline without relying on Debian’s native build infra.

### Risks
- Heavy reliance on mutable external repos (`debian/master`, autopkgtest clone) can cause non-reproducible CI behavior.
- Privileged container config (`unconfined`) reduces isolation.
- Assumes host/container network and apt mirrors are stable.
- In-place edits (`debian/tests/control`, `debian/rules`, patch removal) may diverge from distro expectations and hide distro-specific regressions.
- `sed '/# NOUPSTREAM/ q'` truncation logic is marker-dependent; missing/changed marker could alter test coverage unexpectedly.

### Study Notes
- Key intent is “upstream validation under Debian packaging constraints,” not pure distro package QA.
- Unified cgroup and service setup are deliberate test-compatibility workarounds.
- Exit-code handling (`2` accepted) is important when interpreting CI pass/fail semantics.

---

## `sources/base-system/systemd/.semaphore/semaphore.yml`

### Purpose
Semaphore pipeline definition that runs a single job to execute the two-phase runner script (`SETUP`, then `RUN`) on Ubuntu 24.04 agents.

### Important Symbols / Configuration
- `version: v1.0`, pipeline `name: Debian autopkgtest (LXC)`.
- Agent: `e1-standard-2`, `os_image: ubuntu2404`.
- `auto_cancel.running.when: "true"`: cancel older in-flight/queued runs for same ref.
- `execution_time_limit.hours: 2`.
- One block/job with commands:
  - `checkout --use-cache`
  - `.semaphore/semaphore-runner.sh SETUP`
  - `.semaphore/semaphore-runner.sh RUN`

### Dependencies
- Depends on script logic in `.semaphore/semaphore-runner.sh`.
- Requires Semaphore environment with sudo-capable Ubuntu machine and apt access.

### Integration Role
Thin orchestration layer: delegates almost all operational logic to the shell runner, enforcing CI resource/time policy and run sequencing.

### Risks
- Single job means no phase-level parallelism or retry isolation.
- 2-hour timeout may be tight for apt upgrades + package build + autopkgtests under load.
- CI behavior stability is largely inherited from runner script and external package mirrors.

### Study Notes
- Pipeline is intentionally minimal; maintenance burden is concentrated in `semaphore-runner.sh`.
- Useful pattern: explicit phased invocation enables local reproduction (`SETUP`/`RUN` separately).

