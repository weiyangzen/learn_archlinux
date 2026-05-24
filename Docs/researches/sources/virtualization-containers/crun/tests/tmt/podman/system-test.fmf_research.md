# Research: sources/virtualization-containers/crun/tests/tmt/podman/system-test.fmf

Source group: `group-029480-aecdde402a76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Research Notes: `group-029480-aecdde402a76`

### FILE: `sources/virtualization-containers/crun/tests/tmt/podman/system-test.fmf`

**Purpose**
- Defines a TMT/FM F test entry to run crun-specific Podman system tests via `system-test.sh`.

**Important symbols / configuration**
- `adjust`:
  - `duration: 10m`
  - `when: arch == aarch64`
  - Implies architecture-conditional runtime tuning for aarch64.
- `summary: Run crun specific Podman tests`
- `test: bash ./system-test.sh`
- `tag: [ podman ]`

**Dependencies**
- Depends on TMT/FM F metadata interpretation.
- Delegates actual test logic to sibling script `system-test.sh`.

**Integration role**
- Acts as the orchestration/metadata layer for CI or test scheduling systems using TMT.
- Provides discoverability (`summary`, `tag`) and execution entrypoint.

**Risks**
- Duration adjustment is only explicit for `aarch64`; other arches may have mismatched timeout expectations.
- Minimal metadata here means pass/fail behavior is entirely in shell script; limited declarative safeguards.

**Study notes**
- Confirm how `adjust.when` is evaluated in the project’s TMT version.
- Check if additional metadata (environment, requires, framework) is defined elsewhere or intentionally omitted.

---

### FILE: `sources/virtualization-containers/crun/tests/tmt/podman/system-test.sh`

**Purpose**
- Executes a focused subset of Podman BATS system tests relevant to crun.

**Important symbols / configuration**
- `set -exo pipefail`:
  - `-e`: exit on command failure
  - `-x`: command tracing
  - `-o pipefail`: propagate pipeline failures
- Root guard:
  - `id -u` must be `0`, otherwise exits with message.
- Environment/package checks:
  - `cat /etc/redhat-release`
  - `rpm -q conmon containers-common crun podman podman-tests`
- Test selection (hardcoded):
  - `030-run.bats`
  - `075-exec.bats`
  - `280-update.bats`
  - `520-checkpoint.bats`

**Dependencies**
- Runtime: `bash`, `id`, `cat`, `rpm`, `bats`.
- OS/package assumptions: RPM-based, Red Hat-style `/etc/redhat-release`.
- Test assets: `/usr/share/podman/test/system/*.bats`.
- Required packages: `conmon`, `containers-common`, `crun`, `podman`, `podman-tests`.

**Integration role**
- Implements the concrete test execution invoked by the `.fmf` definition.
- Serves as validation glue between installed Podman/crun stack and upstream Podman system tests.

**Risks**
- Not portable outside RPM/Red Hat-family systems.
- Requires superuser; unsuitable for unprivileged CI workers without elevation.
- Hardcoded test paths can break with podman-tests layout/version changes.
- `-x` may produce noisy logs; potential exposure of environment details in shared CI logs.

**Study notes**
- Map why these four BATS files were chosen (coverage intent for crun behavior).
- Verify compatibility between installed `podman-tests` version and expected file paths.
- Consider whether preflight checks should validate `bats` binary presence explicitly.

