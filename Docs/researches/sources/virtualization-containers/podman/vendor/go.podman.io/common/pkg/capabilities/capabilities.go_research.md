# Research: sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/capabilities/capabilities.go

Source group: `group-035615-d5828a86e5ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/common/pkg/capabilities/capabilities.go`

### Purpose
Provides Podman’s capability normalization/validation/merge logic on top of kernel-supported Linux capabilities, including CLI-style semantics like `--cap-add=ALL` / `--cap-drop=ALL`.

### Important symbols and configuration
- `ErrUnknownCapability`: canonical error for invalid capability names.
- `ContainerImageLabels = []string{"io.containers.capabilities"}`: recognized image label key for capability requirements.
- `All = "ALL"`: sentinel token for add/drop-all behavior.
- `capStrList` (`sync.OnceValues`): cached sorted `CAP_*` list from `capability.ListSupported()`.
- `boundingSet` (`sync.OnceValues`): cached current process bounding-set capabilities.
- `NormalizeCapabilities([]string)`: uppercases, adds `CAP_` prefix, allows `ALL`, validates against kernel-supported list.
- `ValidateCapabilities([]string)`: strict validation (expects already normalized names).
- `MergeCapabilities(base, adds, drops)`: core resolution algorithm for final capability set.

### Dependencies
- External: `github.com/moby/sys/capability` for kernel capability discovery and current process capability set.
- Stdlib: `errors`, `fmt`, `strings`, `slices`, `sync`.

### Integration role
Acts as the shared capability policy utility for higher-level Podman/container config code:
- Converts user/image-specified capability strings into canonical `CAP_*` names.
- Enforces valid names against the running kernel.
- Resolves base + add/drop into a final capability set used to construct container runtime spec fields.

### Risks / edge cases
- `AllCapabilities()` ignores `capStrList` error and may return `nil` silently.
- Duplicate inputs are not deduplicated; `MergeCapabilities` checks membership against `base` (not evolving output), so duplicate entries in `adds` can leak into result.
- `boundingSet` and `capStrList` are cached once per process; if environment/process capability state changes later, results may be stale.
- Multiple `slices.Contains` checks create O(n²)-style loops, though practical cap counts are small.

### Study notes
- `ALL` handling is asymmetric by design:
  - `capDrop` contains `ALL` => result is exactly `capAdd` (unless both sides have `ALL`, which errors).
  - `capAdd` contains `ALL` => base replaced by current bounding set, then explicit drops applied.
- Validation is kernel-relative (`ListSupported()`), not a fixed static table, so behavior can vary across hosts/kernel versions.

