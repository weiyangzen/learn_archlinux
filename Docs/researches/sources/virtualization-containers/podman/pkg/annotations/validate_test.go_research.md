# Research: sources/virtualization-containers/podman/pkg/annotations/validate_test.go

Source group: `group-034660-3fa68c3941c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/annotations/annotations.go`
- **Purpose**: Centralizes well-known annotation keys/values used by Podman/CRI-style container metadata.
- **Important symbols/config**
  - `SandboxID = "io.kubernetes.cri-o.SandboxID"`: identifies pod sandbox linkage.
  - `ContainerManager = "io.container.manager"` and `ContainerManagerLibpod = "libpod"`: marks creator/manager.
  - `ContainerTypeSandbox = "sandbox"` and `ContainerTypeContainer = "container"`: container role labels.
- **Dependencies**: None (pure constants).
- **Integration role**: Shared canonical constants to avoid key/value drift across callers.
- **Risks**: String constants are de facto API; changing any value can break interoperability with components expecting these exact annotation names.
- **Study notes**: This file defines vocabulary; enforcement/format rules are in `validate.go`.

### `sources/virtualization-containers/podman/pkg/annotations/validate.go`
- **Purpose**: Validates annotation key format (Kubernetes-style qualified name) and total annotation payload size.
- **Important symbols/config**
  - DNS/K8s format regex constants: `dns1123LabelFmt`, `dns1123SubdomainFmt`, `qualifiedNameFmt`.
  - Limits: `DNS1123SubdomainMaxLength = 253`, `qualifiedNameMaxLength = 63`.
  - Size gate: `validateAnnotationsSize` compares total key+value bytes vs `define.TotalAnnotationSizeLimitB`.
  - Entry point: `ValidateAnnotations(map[string]string)`.
- **Dependencies**
  - Stdlib: `errors`, `fmt`, `regexp`, `strings`.
  - Podman internal: `go.podman.io/podman/v6/libpod/define` for `TotalAnnotationSizeLimitB`.
- **Integration role**
  - Provides preflight checks before annotations are accepted/stored/passed to runtimes.
  - Reuses Kubernetes-compatible naming semantics (including optional `prefix/name` form).
- **Risks**
  - Keys are validated after `strings.ToLower(k)`: uppercase keys pass validation even if raw key contains uppercase; this is intentional per comment but may surprise strict-lowercase consumers.
  - Size uses `len` (bytes), not rune count; multi-byte UTF-8 values consume budget faster.
  - Returns on first error only; callers don’t get aggregate validation diagnostics.
- **Study notes**
  - `regexErrorMsg` includes regex and examples, useful for user-facing error clarity.
  - Prefix and name constraints are split cleanly: DNS1123 for prefix, qualified-name regex + length for name.

### `sources/virtualization-containers/podman/pkg/annotations/validate_test.go`
- **Purpose**: Table-driven coverage for successful and failing validation paths.
- **Important symbols/config**
  - `TestValidateAnnotations` with three case groups:
    - `successCases`: valid keys, including uppercase key and near-limit size.
    - `nameErrorCases`: invalid syntax/structure/length.
    - `totalSizeErrorCases`: over-limit aggregate size.
  - Uses `define.TotalAnnotationSizeLimitB` to assert boundary behavior.
- **Dependencies**
  - Stdlib: `testing`, `strings`.
  - Podman internal: `go.podman.io/podman/v6/libpod/define`.
- **Integration role**: Locks expected compatibility/constraints so future regex or limit changes are caught.
- **Risks**
  - Focuses on `ValidateAnnotations`; helper-level behavior (`isDNS1123Subdomain`, detailed error text) is indirectly tested, not exhaustively.
  - Boundary tests are good for totals, but mixed invalid-key + oversize precedence behavior is not explicitly asserted.
- **Study notes**
  - Copyright header indicates Kubernetes-origin test style/logic lineage.
  - Good quick reference for what Podman currently treats as acceptable annotation keys.

