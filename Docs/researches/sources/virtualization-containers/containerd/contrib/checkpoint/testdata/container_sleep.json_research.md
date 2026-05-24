# Research: sources/virtualization-containers/containerd/contrib/checkpoint/testdata/container_sleep.json

Source group: `group-028358-5634757071b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/contrib/checkpoint/testdata/container_sleep.json`

- **Purpose**: CRI-style container config fixture for a long-running “sleep/counter” container used in checkpoint/restore tests.
- **Important symbols/config**:
  - `metadata.name: podsandbox-sleep`
  - `image.image: ghcr.io/containerd/alpine`
  - `command/args`: infinite loop printing timestamp every 0.5s
  - `envs`: explicit `PATH`; `GLIBC_TUNABLES=glibc.pthread.rseq=0`
  - `linux.security_context.namespace_options.pid: 1`
  - Resource limits (`cpu_period`, `cpu_quota`, `cpu_shares`, `memory_limit_in_bytes`, `oom_score_adj`)
- **Dependencies**: Depends on CRI-compatible consumer expecting this JSON schema and availability of `ghcr.io/containerd/alpine`.
- **Integration role**: Paired with sandbox config to create a reproducible container process whose state/output can be checkpointed and later restored.
- **Risks**:
  - External image registry dependency can cause non-hermetic tests.
  - `GLIBC_TUNABLES` behavior is libc/runtime-sensitive.
  - Tight loop with frequent output may create timing/log-noise variance.
- **Study notes**: Good fixture to inspect how checkpoint tests encode runtime/resource/security knobs at container level.

---

### `sources/virtualization-containers/containerd/contrib/checkpoint/testdata/sandbox_config.json`

- **Purpose**: CRI PodSandbox config fixture describing pod-level metadata, networking/DNS, labels/annotations, and Linux security context.
- **Important symbols/config**:
  - Identity: `metadata.name/uid/namespace/attempt`
  - `dns_config.servers: ["8.8.8.8"]`
  - Pod resource requests/limits under `resources.cpu` and `resources.memory`
  - Annotations include seccomp key: `security.alpha.kubernetes.io/seccomp/pod: unconfined`
  - Linux context: `cgroup_parent`, namespace options (`network`, `pid`, `ipc`), SELinux labels
- **Dependencies**: Requires CRI parser for `PodSandboxConfig`-like fields; SELinux fields are meaningful only where SELinux is relevant.
- **Integration role**: Provides the pod/sandbox half of checkpoint test setup, complementing `container_sleep.json` container config.
- **Risks**:
  - Security-related annotations/options may be ignored or interpreted differently across runtimes.
  - Hardcoded DNS and cgroup parent can be environment-specific.
- **Study notes**: Useful for mapping pod-level isolation/security settings to restore compatibility constraints.

---

### `sources/virtualization-containers/containerd/contrib/checkpoint/testdata/sleep-restore.yaml`

- **Purpose**: Kubernetes Pod manifest for running a restored/checkpoint-derived image.
- **Important symbols/config**:
  - `metadata.name: sleeper`
  - Container image: `localhost/checkpoint-image:latest`
  - `imagePullPolicy: IfNotPresent`
  - `restartPolicy: Always`
- **Dependencies**: Assumes a locally available image tag `localhost/checkpoint-image:latest` produced by restore/checkpoint workflow.
- **Integration role**: Post-restore deployment artifact to validate restored image boots as a normal pod.
- **Risks**:
  - Fails if local image is missing or tag differs.
  - `Always` restart can hide crash-loop root causes unless logs/events are checked.
- **Study notes**: Indicates intended handoff from checkpoint tooling into standard Kubernetes deployment path.

---

### `sources/virtualization-containers/containerd/contrib/checkpoint/testdata/sleep.yaml`

- **Purpose**: Baseline Kubernetes Pod manifest for the pre-checkpoint workload.
- **Important symbols/config**:
  - `metadata.name: sleeper`
  - Container image: `quay.io/adrianreber/counter:latest`
- **Dependencies**: Pull access to `quay.io/adrianreber/counter:latest`; Kubernetes API `v1` Pod schema.
- **Integration role**: Source workload likely checkpointed first; contrasts with `sleep-restore.yaml` which runs restored/local image.
- **Risks**:
  - `:latest` tag is mutable, reducing reproducibility.
  - Registry/network availability affects test stability.
- **Study notes**: Together with `sleep-restore.yaml`, this forms a before/after pair for checkpoint lifecycle validation.

