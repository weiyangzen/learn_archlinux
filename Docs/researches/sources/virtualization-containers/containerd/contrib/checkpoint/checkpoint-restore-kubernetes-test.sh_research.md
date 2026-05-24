# Research: sources/virtualization-containers/containerd/contrib/checkpoint/checkpoint-restore-kubernetes-test.sh

Source group: `group-028357-8794eb2543f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/contrib/checkpoint/checkcriu.go`

**Purpose**
- Minimal preflight binary that verifies CRIU is installed and new enough for pod-aware checkpoint/restore.
- Enforces `PodCriuVersion` requirement before running heavier tests.

**Important symbols / configuration**
- `criu.CheckForCriu(criu.PodCriuVersion)`: single gate; fails if CRIU missing/incompatible.
- `criu.PodCriuVersion`: required minimum version from `go-criu` utils (comment says 3.16+ behavior target).
- `panic(err)`: hard-fail behavior intended for CI/script consumption.

**Dependencies**
- Go module: `github.com/checkpoint-restore/go-criu/v7/utils`.
- Runtime dependency: CRIU binary/capabilities on host.

**Integration role**
- Built and executed at start of both shell test pipelines as an environment guard.
- Prevents false-negative test failures when host lacks CRIU support.

**Risks**
- Panic gives coarse failure UX (stack trace vs structured message).
- Version policy delegated upstream; local comments can drift from actual `PodCriuVersion`.
- Only checks availability/version, not full kernel feature compatibility.

**Study notes**
- Treat this as a “fail-fast probe,” not business logic.
- If extending, consider explicit stderr messaging and exit codes instead of panic for clearer CI diagnostics.

---

### `sources/virtualization-containers/containerd/contrib/checkpoint/checkpoint-restore-cri-test.sh`

**Purpose**
- End-to-end CRI-level validation of containerd checkpoint/restore in two flows:
  1. Restore directly from exported checkpoint archive.
  2. Restore via checkpoint converted into OCI image and re-imported.

**Important symbols / configuration**
- `set -eu -o pipefail`: strict failure behavior.
- `CONTAINERD_ADDRESS`, `CONTAINER_RUNTIME_ENDPOINT`: test-local runtime socket wiring.
- Dynamic `config.toml`:
  - CRI runtime plugin enabled with `default_runtime_name = "test-runtime"`.
  - `runtime_type = "${TEST_RUNTIME:-io.containerd.runc.v2}"` for runtime override.
- `TEST_IMAGE=ghcr.io/containerd/alpine`.
- `SUCCESS` + `trap cleanup EXIT`: centralized teardown and pass/fail reporting.
- `test_from_archive()`:
  - Checks log-line growth pre/post restore.
  - Verifies filesystem mutation persistence (`/root/testfile` exists, `/etc/motd` removed).
- `test_from_oci()`:
  - Changes restored pod cgroup parent to test restore into different sandbox constraints.
  - Uses `buildah`+`podman` to package checkpoint tar as OCI image with annotation `org.criu.checkpoint.container.name=test`.
  - Uses `../../bin/ctr -n k8s.io images import/rm` for containerd image lifecycle.

**Dependencies**
- Binaries: `go`, `crictl`, `jq`, `pkill`, `buildah`, `podman`, containerd artifacts at `../../bin/containerd` and `../../bin/ctr`.
- Test fixtures: `testdata/sandbox_config.json`, `testdata/container_sleep.json`.
- Host features: CRIU support, mount/umount permissions, process control.

**Integration role**
- CI/contrib validation harness for containerd CRI checkpoint/restore behavior.
- Exercises lifecycle across image deletion/re-pull and checkpoint-as-image workflows.
- Validates runtime-level state continuity and rootfs delta capture.

**Risks**
- Environment fragility: hardcoded relative paths (`../../bin/...`), toolchain assumptions.
- Cleanup heuristic unmounts first matching `shm/rootfs`; could miss/overmatch in unusual layouts.
- Readiness loop (`crictl info`) may still race under slow startup despite retries.
- Log-line-count assertions are weak signal for full state correctness.
- Kills all `containerd` via `pkill containerd`, potentially disruptive on shared hosts.

**Study notes**
- This script is both functional test and environment orchestration; failures can be infra-related.
- Investigate `testdata` JSON to understand exact pod/container spec expectations.
- OCI conversion path demonstrates required annotation contract for restored checkpoint images.

---

### `sources/virtualization-containers/containerd/contrib/checkpoint/checkpoint-restore-kubernetes-test.sh`

**Purpose**
- Kubernetes-level checkpoint/restore scenario validating restored workload continuity and restart behavior under kubelet/containerd.

**Important symbols / configuration**
- Requires: `crictl`, `kubectl`, `ctr`, plus `buildah`/`podman` later.
- Environment:
  - `CONTAINER_RUNTIME_ENDPOINT=unix:///run/containerd/containerd.sock`
  - `KUBECONFIG=/var/run/kubernetes/admin.kubeconfig`
- Test manifests: `testdata/sleep.yaml` (baseline) and `testdata/sleep-restore.yaml` (restore image path usage expected).
- Checkpoint creation via kubelet API:
  - `POST https://localhost:10250/checkpoint/default/sleeper/sleep`
  - Auth: `/var/run/kubernetes/client-admin.crt` + `.key`.
- Verification signals:
  - HTTP counter from pod (`curl <podIP>:8088`) increases after restore.
  - Container logs line count increases.
- Post-restore resilience test:
  - Derives container PID via `crictl inspect`.
  - `kill -9` container process twice; waits for restartCount `1` then `2`.
  - Re-validates counter/log progression.
- Ends by checkpointing restored container again.

**Dependencies**
- Kubernetes node/control-plane access with kubelet checkpoint endpoint enabled.
- Cert/key files in `/var/run/kubernetes/`.
- OCI tooling (`buildah`, `podman`) + containerd CLI (`ctr`) namespace `k8s.io`.
- `jq`, `curl`, and shell utilities.

**Integration role**
- Higher-level integration test bridging kubelet checkpoint API, image conversion/import, and pod recreation from checkpoint image.
- Validates restored container can continue normal operation and survive subsequent crash/restart cycles.

**Risks**
- Strongly environment-coupled: assumes local kubelet API accessibility and specific file paths/privileges.
- Uses `--insecure` curl to kubelet; acceptable for test, not production pattern.
- Busy-wait readiness loops can hang if pod never starts for unrelated scheduling/image reasons.
- Counter/log monotonic checks may pass even if deeper app state is partially incorrect.
- Cleanup is minimal (pod delete only); imported images/artifacts may accumulate across failed runs.

**Study notes**
- This script is effectively a conformance-style scenario for kubelet checkpoint plumbing plus containerd restore semantics.
- To debug failures, inspect kubelet logs, containerd logs, and `kubectl describe pod sleeper` around restore/restart transitions.
- Compare with CRI-only script to separate Kubernetes orchestration issues from runtime checkpoint core behavior.

