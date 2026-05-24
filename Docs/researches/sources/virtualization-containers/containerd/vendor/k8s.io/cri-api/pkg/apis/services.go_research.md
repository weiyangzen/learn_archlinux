# Research: sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/services.go

Source group: `group-029388-71adf61c6e31`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/k8s.io/cri-api/pkg/apis/services.go`

- **Purpose**: Defines the core Go interfaces for Kubernetes CRI service contracts (runtime + image service) used by clients and runtime implementations. This is an API boundary file, not an implementation.
- **Important symbols**:
  - `RuntimeVersioner`: `Version(...)`.
  - `ContainerManager`: lifecycle (`Create/Start/Stop/Remove`), inspection (`List/Status`), execution/streaming (`ExecSync/Exec/Attach`), resource update, log reopen, checkpoint, event stream.
  - `PodSandboxManager`: sandbox lifecycle, status/list, `PortForward`, pod-level resource update.
  - `ContainerStatsManager`: container/pod stats and metrics descriptor/metric listing.
  - `RuntimeService`: composition interface embedding the above + `UpdateRuntimeConfig`, `Status`, `RuntimeConfig`, `Close`.
  - `ImageManagerService`: image lifecycle/status/fs info + `Close`.
- **Key API characteristics**:
  - Heavy use of `context.Context` for cancellation/deadlines.
  - Uses protobuf-generated CRI v1 types from `runtimeapi`.
  - Explicit thread-safety expectation in comments for all service methods.
  - Mixed unary and streaming-style patterns (e.g., `GetContainerEvents` with channel + callback client).
- **Dependencies**:
  - Standard library: `context`, `time`.
  - External: `k8s.io/cri-api/pkg/apis/runtime/v1` (`runtimeapi`).
- **Integration role**:
  - Acts as the typed contract between kubelet/containerd CRI client layers and runtime/image backends.
  - Because this path is vendored under containerd, local code should conform to these method signatures and semantics to remain CRI-compatible.
- **Risks / sharp edges**:
  - Comment-level guarantees (thread safety, best-effort semantics, log reopen behavior) are not compiler-enforced.
  - Semantics vary by method (`ExecSync` error behavior, pod resource update best-effort, force termination/removal requirements); implementers can drift.
  - Interface evolution risk: vendored CRI version mismatch can cause behavior/API skew with upstream kubelet expectations.
  - `GetContainerEvents` callback/channel contract can be misused (ordering, backpressure, lifecycle handling).
- **Study notes**:
  - Treat this file as the authoritative method contract map; pair each interface method with its `runtime/v1` proto message definitions to understand fields and expected status/error behavior.
  - Pay attention to methods with stronger behavioral wording in comments (`MUST NOT`, “synchronously”, “best effort”) since they encode compatibility-critical semantics.

