# Research: sources/virtualization-containers/containerd/internal/cri/annotations/annotations.go

Source group: `group-028456-83c5fbf5e0fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/cri/annotations/annotations.go`

### Purpose
Defines CRI-related OCI annotation keys/values and provides `DefaultCRIAnnotations(...)` to build the baseline annotation set for sandbox vs regular containers.

### Important Symbols / Configuration
- Container type constants:
  - `ContainerTypeSandbox = "sandbox"`
  - `ContainerTypeContainer = "container"`
  - Key: `ContainerType = "io.kubernetes.cri.container-type"`
- Identity/linkage keys:
  - `SandboxID`, `SandboxNamespace`, `SandboxUID`, `SandboxName`
- Workload/resource metadata keys:
  - CPU: `SandboxCPUPeriod`, `SandboxCPUQuota`, `SandboxCPUShares`
  - Memory: `SandboxMem`
  - Logging: `SandboxLogDir`
  - Other: `UntrustedWorkload`, `PodAnnotations`, `WindowsHostProcess`
- Image/container naming keys:
  - `ContainerName`, `ImageName`, `SandboxImageName`
- Compatibility key:
  - `RuntimeHandler` marked deprecated (fallback for older CRI clients; comment says removal target is containerd 2.5).

### Core Function Behavior
- `DefaultCRIAnnotations(sandboxID, containerName, imageName, config, sandbox) []oci.SpecOpts`
  - Always adds: sandbox id + pod metadata (`namespace`, `uid`, `name`).
  - If `sandbox == true`:
    - sets type to sandbox
    - adds `SandboxLogDir` and `SandboxImageName`
  - Else (regular container):
    - sets type to container
    - adds `ContainerName` and `ImageName`
  - Always appends final `ContainerType` annotation.

### Dependencies
- `customopts.WithAnnotation` from `internal/cri/opts`: wraps annotation insertion as OCI spec options.
- `oci.SpecOpts` from containerd OCI package: integration format for spec mutation.
- CRI API type `runtime.PodSandboxConfig` (`k8s.io/cri-api/.../v1`): metadata and log directory source.

### Integration Role
Acts as a central mapping layer between CRI pod/container context and OCI annotations consumed downstream by runtimes, shims, logging workflows, and policy/runtime selection paths.

### Risks / Edge Cases
- `config.GetMetadata()` is assumed present; if absent, getters may yield empty strings, silently producing incomplete annotations.
- `RuntimeHandler` deprecation creates forward-compatibility cleanup pressure for callers still relying on annotation fallback.
- Annotation key stability is critical: changes can break external runtime/shim behavior.
- Some declared constants (e.g., CPU/memory keys) are not applied by `DefaultCRIAnnotations`; usage likely occurs elsewhere and should be traced.

### Study Notes
- Track all call sites of `DefaultCRIAnnotations` to see when sandbox vs container path is selected.
- Verify where CPU/memory/untrusted/pod-annotation keys are actually populated.
- Audit downstream consumers (runtime handlers, kata/hcsshim paths) for hard dependency on these exact keys and deprecated `RuntimeHandler`.

