# Research: sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/cri-in-userns/etc_containerd_config.toml

Source group: `group-028350-b66120560bc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/cri-in-userns/docker-entrypoint.sh`

- **Purpose**
  - Bootstraps a CRI-in-user-namespace test container: validates runtime prerequisites, enables cgroup v2 nesting, launches `containerd`, waits for readiness, then runs tests or delegated command.
- **Important symbols / configuration**
  - `set -eu -o pipefail`: strict shell error behavior.
  - UserNS gate: rejects host-like UID mapping (`0 0 4294967295` in `/proc/self/uid_map`), requiring rootless/userns execution.
  - cgroup v2 gate: requires `/sys/fs/cgroup/cgroup.controllers` and delegated controllers `cpu`, `memory`, `pids`.
  - cgroup nesting setup:
    - creates `/sys/fs/cgroup/init`
    - moves processes from root cgroup into `init` cgroup
    - writes all available controllers into `cgroup.subtree_control` with `+` prefix.
  - `IS_SYSTEMD_CGROUP=true` branch appends:
    - `[plugins."io.containerd.grpc.v1.cri".containerd.runtimes.runc.options]`
    - `SystemdCgroup = true`
  - Starts `containerd` in background; readiness probe is `until ctr plugins list`.
  - In systemd branch, runs `critest` with a skip regex for known/unsupported cases, then `/critest.sh exit`; otherwise `exec "$@"`.
- **Dependencies**
  - Runtime/filesystem: `/proc/self/uid_map`, cgroup v2 filesystem (`/sys/fs/cgroup/*`), writable cgroup controls.
  - Binaries: `containerd`, `ctr`, `critest`, `bash`, `grep`, `xargs`, `sed`.
  - External config target: `/etc/containerd/config.toml`.
- **Integration role**
  - Acts as entrypoint for `contrib/Dockerfile.test.d/cri-in-userns` test image, aligning host/container capabilities before CRI validation.
- **Risks**
  - `IS_SYSTEMD_CGROUP` checks use `[ ! -z "$IS_SYSTEMD_CGROUP" ]` under `set -u`; if unset, expansion can fail.
  - Appending to `config.toml` is non-idempotent if entrypoint reruns.
  - Readiness check only verifies plugin listing, not full CRI behavioral readiness.
  - cgroup controller delegation assumptions may fail on restricted hosts/runners.
- **Study notes**
  - The script closely follows Docker-in-Docker style cgroup v2 nesting patterns and adapts them for rootless CRI test execution.
  - Skip list in `critest` documents known gaps for this mode and is a useful map of expected test limitations.

## `sources/virtualization-containers/containerd/contrib/Dockerfile.test.d/cri-in-userns/etc_containerd_config.toml`

- **Purpose**
  - Provides a minimal containerd v2 config tuned for rootless CRI test runs in user namespaces.
- **Important symbols / configuration**
  - `version = 2`: containerd config schema version.
  - `[plugins."io.containerd.grpc.v1.cri"]`:
    - `disable_apparmor = true`
    - `restrict_oom_score_adj = true`
    - `disable_hugetlb_controller = true`
  - Snapshotter config:
    - `[...cri".containerd]`
    - `snapshotter = "overlayfs"` with note: rootless overlayfs requires kernel `>= 5.11` and non-SELinux environment.
- **Dependencies**
  - containerd CRI plugin (`io.containerd.grpc.v1.cri`).
  - Kernel/filesystem support for rootless `overlayfs`.
  - Host security context constraints (AppArmor/SELinux implications reflected by flags/comment).
- **Integration role**
  - Base config consumed by the entrypoint and optionally extended at runtime (`SystemdCgroup = true` append path).
  - Encodes compatibility defaults for CI-style userns CRI testing.
- **Risks**
  - `overlayfs` assumption may break on older kernels or SELinux-enabled hosts.
  - Disabling AppArmor/hugctl narrows feature/security coverage vs production-like setups.
- **Study notes**
  - File intentionally optimizes for testability in rootless CI contexts, not broad production parity.
  - The entrypoint’s conditional runtime patching complements this static baseline.

