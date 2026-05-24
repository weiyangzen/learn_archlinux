# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/capabilities/capabilities.go

Source group: `group-027909-dbf617af973c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/common/pkg/capabilities/capabilities.go`

### Purpose
Utility layer for capability-set handling in container runtimes:
- Discovers kernel-supported Linux capabilities.
- Normalizes/validates user-supplied cap names (`CAP_*`, `ALL`).
- Merges base/add/drop capability lists with conflict checks.
- Exposes current process bounding-set capabilities for `--cap-add=ALL` behavior.

### Important symbols and configuration
- `ErrUnknownCapability`: canonical validation error for unsupported caps.
- `ContainerImageLabels = []string{"io.containers.capabilities"}`: image label key(s) indicating required capabilities.
- `const All = "ALL"`: special token for bulk add/drop semantics.
- `capStrList` (`sync.OnceValues`): cached sorted list of kernel-supported capability strings.
- `boundingSet` (`sync.OnceValues`): cached sorted list of capabilities present in current process bounding set.
- `NormalizeCapabilities(caps)`: uppercases, ensures `CAP_` prefix, allows `ALL`, validates against kernel support.
- `ValidateCapabilities(caps)`: checks names are valid as-is (no prefix normalization step).
- `MergeCapabilities(base, adds, drops)`:
  - Normalizes all inputs.
  - Rejects contradictory add/drop for same cap.
  - `drop=ALL` returns only `capAdd` (unless both add/drop contain `ALL`, which errors).
  - `add=ALL` replaces base with runtime `BoundingSet()` before applying specific drops/adds.

### Dependencies
- Stdlib: `errors`, `fmt`, `slices`, `strings`, `sync`.
- External: `github.com/moby/sys/capability` for supported-cap enumeration and process capability queries.

### Integration role
Likely sits between CLI/image metadata parsing and OCI/container-spec generation:
- Converts user/image capability declarations into canonical runtime-ready sets.
- Enforces host-kernel capability compatibility early.
- Implements deterministic ordering (sorted output), helping reproducibility/comparison.

### Risks / edge cases
- Host-dependent behavior: supported/bounding capabilities vary by kernel/runtime context.
- Cached values (`OnceValues`) are process-lifetime snapshots; later runtime changes won’t be reflected.
- `AllCapabilities()` ignores discovery error (`list, _ := capStrList()`), potentially returning `nil` silently.
- Repeated `slices.Contains` in loops is O(n²); acceptable for small capability sets but non-optimal.
- Semantics are subtle: `add=ALL` means bounding set, not absolute kernel support list.

### Study notes
- Compare `BoundingSet()` vs `AllCapabilities()` semantics when auditing least-privilege behavior.
- Confirm call sites pass normalized vs raw caps appropriately (`ValidateCapabilities` expects already-canonical names).
- Track how `ContainerImageLabels` is consumed to understand image-declared capability policy enforcement.

