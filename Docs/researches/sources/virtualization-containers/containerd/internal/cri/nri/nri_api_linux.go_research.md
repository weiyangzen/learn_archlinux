# Research: sources/virtualization-containers/containerd/internal/cri/nri/nri_api_linux.go

Source group: `group-028463-b4833984b7dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/internal/cri/nri/nri_api.go`

- **Purpose**
  - Defines `CRIImplementation`, the minimal CRI-side contract that NRI integration depends on.
  - Decouples NRI bridge code from full CRI service implementation.

- **Important symbols / configuration**
  - `Config() *criconfig.Config`: exposes CRI runtime config (used later for behavior toggles like hugetlb handling).
  - Store accessors: `SandboxStore()`, `ContainerStore()`, `SandboxMetadataStore()`.
  - `ContainerMetadataExtensionKey()`: key to decode CRI metadata from container extensions.
  - Control actions delegated back to CRI: `UpdateContainerResources(...)`, `StopContainer(...)`.

- **Dependencies**
  - CRI config and stores (`internal/cri/config`, `store/container`, `store/sandbox`).
  - Kubernetes CRI runtime API types (`k8s.io/cri-api/...`).
  - containerd sandbox metadata store (`core/sandbox`).

- **Integration role**
  - Acts as the dependency injection boundary for `nri.API` wrapper implementation in platform-specific files.

- **Risks**
  - Interface evolution risk: adding/removing methods here cascades into all CRI implementations.
  - Tight coupling to store/status types can make refactors across CRI internals expensive.

- **Study notes**
  - This interface is the first place to inspect when tracing how NRI callbacks mutate CRI state.

---

### `sources/virtualization-containers/containerd/internal/cri/nri/nri_api_linux.go`

- **Purpose**
  - Linux implementation of CRI↔NRI bridge.
  - Wires NRI lifecycle hooks into pod/container lifecycle, exposes domain objects to NRI plugins, and applies NRI container spec adjustments.

- **Important symbols / configuration**
  - `type API struct { cri CRIImplementation; nri nri.API }`: central adapter.
  - Enable/disable gating: `IsDisabled()`, `IsEnabled()`, `Register()`.
  - Lifecycle hooks: `RunPodSandbox`, `CreateContainer`, `StartContainer`, `UpdateContainerResources`, `NotifyContainerExit`, `RemoveContainer`, etc.
  - Spec mutation path: `WithContainerAdjustment()` builds `nrigen.SpecGenerator` with:
    - `WithResourceChecker` (drops hugepage limits if `DisableHugetlbController`).
    - `WithRdtResolver`, `WithBlockIOResolver`, `WithCDIDeviceInjector`.
  - Domain interface for plugin sync/discovery: `GetName`, `ListPodSandboxes`, `ListContainers`, `GetPodSandbox`, `GetContainer`, `UpdateContainer`, `EvictContainer`.
  - Wrapper types implementing NRI-facing views:
    - `criPodSandbox` (labels/annotations/namespaces/resources/pid/IPs).
    - `criContainer` (status, resources, devices, seccomp, user, etc.).
  - Resource converters:
    - `fromCRILinuxResources(*cri.LinuxContainerResources) *api.LinuxResources`
    - `toCRIResources(*api.LinuxResources, oomScoreAdj int64) *cri.LinuxContainerResources`

- **Dependencies**
  - containerd client/core types, CRI stores/metadata, OCI runtime spec, runtime-tools generator.
  - NRI APIs (`internal/nri`, `github.com/containerd/nri/pkg/api`, runtime-tools adaptor).
  - Feature-specific helpers: CDI, block I/O class mapping, annotation constants, errdefs/logging/typeurl/protobuf.

- **Integration role**
  - Entry point for NRI plugin participation in CRI runtime behavior on Linux.
  - Converts between CRI/containerd internal models and NRI plugin model.
  - Applies plugin-driven adjustments before container creation and emits plugin notifications on state transitions.

- **Risks**
  - Silent/lenient error paths:
    - `UpdateContainer`/`EvictContainer` return `nil` when container lookup fails.
    - Some metadata/spec/task fetch failures are logged but processing continues with partial data.
  - `criContainer.GetPodSandboxID()`/`GetName()` assume `c.spec` and `c.spec.Annotations` are non-nil; correctness depends on construction path.
  - Exit/status timing races: status may be stale; code partially mitigates with task PID fallback and exit-event override.
  - Namespace filtering removes missing netns paths; good for teardown correctness but may hide underlying cleanup issues.
  - Uses `context.TODO()` in CDI injector and `context.Background()` in exit notifier wrapper, reducing caller context propagation.

- **Study notes**
  - Best tracing path: `WithContainerAdjustment()` → `CreateContainer()` → NRI `Adjust()` application.
  - For runtime update behavior, follow `UpdateContainer()` (domain callback) into `CRIImplementation.UpdateContainerResources`.
  - Wrapper methods (`Get*`) define exactly what plugins can observe; these are key for plugin behavior debugging.

---

### `sources/virtualization-containers/containerd/internal/cri/nri/nri_api_other.go`

- **Purpose**
  - Non-Linux (`//go:build !linux`) no-op implementation preserving API surface while disabling NRI behavior.

- **Important symbols / configuration**
  - `NewAPI(...) *API` returns `nil`.
  - `IsEnabled()` always `false`; lifecycle/domain methods return neutral no-op values.
  - `WithContainerAdjustment()` and `WithContainerExit()` return no-op option functions.
  - Defines no-op `PluginSyncBlock` with `Unblock()`.

- **Dependencies**
  - Imports match Linux-side signatures (containerd/CRI/NRI types) to keep compile-time compatibility across platforms.

- **Integration role**
  - Allows upper layers to call NRI hooks unconditionally without platform-specific branching.
  - Ensures builds on non-Linux compile and run with NRI effectively disabled.

- **Risks**
  - `NewAPI` returning `nil` means callers must tolerate nil receiver patterns; Linux code is written with `IsDisabled` checks, but external callers must remain careful.
  - Behavior divergence between Linux and non-Linux can hide integration bugs until Linux runtime testing.

- **Study notes**
  - This file is primarily about portability and interface stability, not runtime logic.

