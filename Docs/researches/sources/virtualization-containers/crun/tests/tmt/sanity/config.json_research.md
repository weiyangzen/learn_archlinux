# Research: sources/virtualization-containers/crun/tests/tmt/sanity/config.json

Source group: `group-029481-384e5ac4ef6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/crun/tests/tmt/sanity/config.json`

**Purpose**
Defines an OCI runtime bundle config used by the sanity test to start a minimal container with `crun`.

**Important symbols/configuration**
- `ociVersion: "1.0.0"`: targets OCI Runtime Spec v1.0.
- `process.args: ["sleep","10"]`: container main process sleeps briefly; enough for lifecycle operations.
- `process.user.uid/gid: 0`: runs as root in-container.
- Capability sets are narrowly scoped to `CAP_AUDIT_WRITE`, `CAP_KILL`, `CAP_NET_BIND_SERVICE`.
- `noNewPrivileges: true`: blocks privilege escalation.
- `root.path: "rootfs"`, `readonly: true`: immutable root filesystem from extracted BusyBox image.
- Mount layout includes `proc`, `sysfs`, `cgroup`, `dev*` tmpfs/devpts/mqueue with restrictive mount options.
- Linux namespaces: `pid`, `network`, `ipc`, `uts`, `cgroup`, `mount` (no user namespace configured).
- Device cgroup rule defaults to deny (`allow: false`, `access: "rwm"`).
- `maskedPaths` and `readonlyPaths` harden kernel/proc visibility.

**Dependencies**
- OCI-compliant runtime behavior in `crun`.
- A valid `rootfs` directory in bundle.

**Integration role**
Acts as the canonical runtime spec copied into temp bundle by `runtest.sh` before `crun create/run`.

**Risks**
- Root user + no user namespace means weaker host-user isolation assumptions.
- Read-only rootfs may hide issues that only appear with writable layers.
- Fixed capability set may not cover feature paths beyond basic sanity lifecycle.

**Study notes**
Good example of a “hardened minimal” OCI config used for smoke tests: limited caps, NNP enabled, masked/readonly proc/sys paths, explicit namespace set.

---

## `sources/virtualization-containers/crun/tests/tmt/sanity/main.fmf`

**Purpose**
Registers this scenario as a TMT test case.

**Important symbols/configuration**
- `summary`: human-readable test intent.
- `test: bash ./runtest.sh`: execution entrypoint.
- `duration: 10m`: expected upper bound for test runtime.
- `tag: [ sanity ]`: classification for filtering/selecting test suites.

**Dependencies**
- TMT/FM F metadata consumption in CI.
- `runtest.sh` present/executable in same directory.

**Integration role**
Binds shell-based sanity workflow into test orchestration (selection, scheduling, reporting).

**Risks**
- Minimal metadata (single tag, no environment constraints) may allow scheduling on hosts lacking required tools.

**Study notes**
This is thin orchestration metadata; all substantive logic lives in the shell script.

---

## `sources/virtualization-containers/crun/tests/tmt/sanity/runtest.sh`

**Purpose**
End-to-end sanity validation of core `crun` lifecycle and exec operations against a real rootfs.

**Important symbols/configuration**
- `set -exo pipefail`: strict failure behavior plus command tracing.
- `TEMPDIR=$(mktemp -d)`: ephemeral OCI bundle workspace.
- `TESTIMG="quay.io/libpod/busybox"`: source image for rootfs export.
- `CNAME="mycont-$RANDOM"`: randomized container name.
- Preflight checks:
  - host info (`/etc/redhat-release`, `uname -r`)
  - package presence (`rpm -q crun criu`)
  - runtime commands (`crun --version`, `crun features`, `crun list`)
- Rootfs prep: `podman create` + `podman export` piped to `tar` into `rootfs/`.
- Lifecycle exercised:
  - `create -> start -> state -> ps -> exec`
  - `pause -> state -> resume -> state -> exec`
  - `delete --force`
  - `run` (background) -> `exec` -> `kill`
- Functional assertions:
  - `crun exec ... pwd` must return `/`
  - `crun exec ... echo 'ok'` must return `ok`

**Dependencies**
- `bash`, `mktemp`, `podman`, `tar`, `rpm`.
- Installed `crun` and `criu`.
- Network/image pull access for `quay.io/libpod/busybox`.

**Integration role**
Primary behavioral smoke test for runtime CLI and container state transitions, used by TMT sanity lane.

**Risks**
- No cleanup trap for temp dir or orphaned container on abrupt failure.
- `crun run $CNAME &` check validates background launch command invocation, but not robust PID/job handling.
- Timing sensitivity (`sleep 2`) can cause flakes under slow environments.
- Assumes RPM-based host and Red Hat-style `/etc/redhat-release`.
- Depends on external registry availability unless image pre-cached.

**Study notes**
Script prioritizes broad runtime command coverage over deep assertions. It is a pragmatic smoke test for “can create/start/exec/pause/resume/kill/delete” on a realistic rootfs.

