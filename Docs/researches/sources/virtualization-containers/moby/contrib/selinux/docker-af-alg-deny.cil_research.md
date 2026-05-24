# Research: sources/virtualization-containers/moby/contrib/selinux/docker-af-alg-deny.cil

Source group: `group-032381-bd9ac8b3c661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/contrib/selinux/docker-af-alg-deny.cil`

**Purpose**
- Hardens container confinement by denying creation of `AF_ALG` sockets for all types in `container_domain`.
- Explicitly targets container workloads (for example `container_t`, `spc_t`) and leaves runtime/host domains unaffected.

**Important symbols / configuration**
- `container_domain`: attribute grouping confined container process types.
- `deny ... (alg_socket (create))`: CIL deny rule that blocks socket creation even if another allow exists.
- `self`: applies to the process’s own domain/type.

**Dependencies**
- SELinux userspace with CIL `deny` support (comment notes `>= 3.6`).
- `container-selinux` policy providing the `container_domain` attribute.
- Effective only when this module is installed and loaded into active SELinux policy.

**Integration role**
- Security mitigation module for container hosts, intended as a focused defense-in-depth rule.
- Fits as an additive policy overlay in Moby/container SELinux deployments.

**Risks / caveats**
- Could break container workloads that legitimately rely on kernel crypto API via `AF_ALG` (rare, but possible).
- If hosts use older SELinux userspace/policy tooling, module load may fail or behavior may differ.
- Rule scope depends on correct domain labeling; mislabeled workloads may bypass or be over-restricted.

**Study notes**
- Good example of using `deny` to centrally override broad allows.
- Review alongside container domain attribute definitions to verify exact affected types.


## FILE: `sources/virtualization-containers/moby/contrib/selinux/docker_client.cil`

**Purpose**
- Defines a custom container domain (`docker_client.process`) for containers that must talk to Docker daemon over `/var/run/docker.sock`.
- Provides minimal SELinux permissions needed for socket path access and daemon `connectto`.

**Important symbols / configuration**
- `block docker_client` with `(blockinherit container)`: inherits UDICA/container base behavior (MCS handling, container attributes).
- Path access rules:
  - `allow process container_var_run_t (sock_file (read write open getattr))`
  - `allow process var_run_t (dir (search getattr read open))`
- Daemon connection rules:
  - Required: `allow docker_client.process container_runtime_t (unix_stream_socket (connectto))`
  - Optional compatibility blocks for `docker_t` and `container_engine_t`.

**Dependencies**
- UDICA/base container template (`container` block from `base_container.cil`) must be loaded first.
- Host labeling assumptions:
  - Docker socket labeled `container_var_run_t` (or adjusted if different).
  - `dockerd` domain `container_runtime_t` (or optional alt domains present).
- SELinux module tooling (`semodule`) for install/load.

**Integration role**
- Enables least-privilege “Docker client container” pattern in Moby/SELinux setups.
- Bridges confined container processes to host Docker API without granting full unconfined policy.

**Risks / caveats**
- Access to `docker.sock` is effectively host-level control; SELinux confinement does not remove Docker API privilege impact.
- Label/domain mismatches across distros may cause silent failure to connect until rules are adapted.
- Optional blocks can broaden compatibility but also broaden trust surface if unused domains are permitted.

**Study notes**
- Treat this as a narrowly scoped policy profile, not a general container baseline.
- Verify real host labels/domains (`ls -Z`, `ps -eZ`) before deployment.
- Compare with rootless/containerd environments where socket path/type/domain differ.

