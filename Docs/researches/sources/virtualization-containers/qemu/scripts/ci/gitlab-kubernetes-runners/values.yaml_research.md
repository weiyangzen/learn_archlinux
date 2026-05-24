# Research: sources/virtualization-containers/qemu/scripts/ci/gitlab-kubernetes-runners/values.yaml

Source group: `group-036620-9ad13cdef4a7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/scripts/ci/gitlab-kubernetes-runners/values.yaml`

**Purpose**
- Helm values for deploying GitLab Runner on Kubernetes for QEMU CI workloads.
- Tunes runner behavior for high parallelism and Docker-in-Docker style job execution.

**Important symbols / configuration**
- `gitlabUrl: "https://gitlab.com/"`: Targets GitLab SaaS.
- `runnerRegistrationToken: ""`: Placeholder; must be injected securely at deploy time.
- `rbac.create: true`: Instructs chart to create required Kubernetes RBAC resources.
- `concurrent: 200`: Global max concurrent jobs across this runner deployment.
- `runners.privileged: true`: Enables privileged containers (required for many Docker-in-Docker flows).
- `runners.config` (TOML block):
  - `[[runners]] limit = 100`: Per-runner job cap (below global `concurrent`).
  - Docker TLS env vars (`DOCKER_HOST`, `DOCKER_TLS_*`, `DOCKER_CERT_PATH`) point jobs to a TLS-enabled Docker daemon.
  - `[runners.kubernetes]`:
    - `poll_timeout = 1200`: Long wait for pod scheduling/startup.
    - `image = "ubuntu:20.04"`: Default build image.
    - CPU requests for job/service/helper pods (`0.5`, `0.5`, `0.25`).
    - Overwrite ceilings: `cpu_request_overwrite_max_allowed = "7"`, `memory_request_overwrite_max_allowed = "30Gi"`.
  - `[[runners.kubernetes.volumes.empty_dir]]` mounts in-memory certs at `/certs/client`.
  - `node_selector.agentpool = "jobs"` pins jobs to nodes labeled for CI work.

**Dependencies**
- GitLab Runner Helm chart semantics (`values.yaml` + embedded runner TOML).
- Kubernetes cluster with:
  - node label `agentpool=jobs`,
  - RBAC API enabled/accessible,
  - capacity for high concurrency,
  - Docker service endpoint reachable as `docker:2376` with matching cert provisioning.

**Integration role**
- Acts as CI infrastructure configuration under QEMU’s `scripts/ci` tree.
- Bridges GitLab pipeline jobs to Kubernetes executors with resource governance and node placement constraints.

**Risks / operational concerns**
- Empty `runnerRegistrationToken` will break registration if not provided by secret/CI injection.
- `privileged: true` is a significant security exposure if namespace/policies are weak.
- `concurrent: 200` plus `limit=100` can overcommit cluster resources if autoscaling/capacity is insufficient.
- Static default image (`ubuntu:20.04`) may age and introduce package/CVE drift.
- Dependence on `agentpool=jobs` label can cause scheduling failures if labels change.
- Large overwrite maxima (`7 CPU`, `30Gi`) may allow runaway pod requests by pipelines.

**Study notes**
- Validate whether `concurrent` vs per-runner `limit` are intentionally split for multiple runner replicas.
- Check how `runnerRegistrationToken` is sourced (likely Helm secret/CI variable path).
- Confirm Docker daemon sidecar/service definition exists elsewhere (this file only sets client env + cert mount).
- Review cluster policy alignment: PodSecurity, NetworkPolicy, and quota limits for privileged CI workloads.

