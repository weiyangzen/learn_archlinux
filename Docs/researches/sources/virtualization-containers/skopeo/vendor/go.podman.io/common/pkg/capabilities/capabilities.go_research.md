# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/capabilities/capabilities.go

Source group: `group-037462-e429e7434c1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/common/pkg/capabilities/capabilities.go`

### Purpose
Provides capability name normalization, validation, and merge logic for container runtime flows (cap add/drop), based on kernel-supported capabilities and the current process bounding set.

### Important symbols / configuration
- `ErrUnknownCapability`: sentinel error for invalid capability names.
- `ContainerImageLabels = []string{"io.containers.capabilities"}`: recognized image label key for required caps metadata.
- `All = "ALL"`: special token for bulk add/drop behavior.
- `capStrList` (`sync.OnceValues`): lazily computes and caches sorted kernel-supported capability names as `CAP_*`.
- `BoundingSet()` / `boundingSet` (`sync.OnceValues`): lazily computes and caches current process bounding set (`capability.BOUNDING`).
- `NormalizeCapabilities([]string)`: uppercases, enforces `CAP_` prefix, accepts `ALL`, validates against supported list, returns sorted result.
- `ValidateCapabilities([]string)`: checks supplied names are supported (expects already normalized names).
- `MergeCapabilities(base, adds, drops)`: core resolver:
  - normalizes inputs,
  - handles `ALL` semantics,
  - rejects add+drop conflicts,
  - returns sorted merged set.

### Dependencies
- Standard: `errors`, `fmt`, `strings`, `sync`, `slices` (Go 1.21+ helper APIs).
- External: `github.com/moby/sys/capability` for kernel capability enumeration and current process cap state.

### Integration role
Acts as a shared policy/util layer for Podman/libpod-related code paths that interpret CLI flags or image metadata into an effective container capability set, constrained by what the host kernel supports and (for `ALL` add) the current bounding set.

### Risks / edge cases
- `AllCapabilities()` discards `capStrList` errors and may return `nil` silently on failure.
- `capStrList` and `boundingSet` are cached once per process; capability environment changes later (e.g., namespace/context changes) are not re-read.
- `MergeCapabilities` comment says `"All"` in one line but logic is strictly `ALL` (after normalization this still works, but comment casing is inconsistent).
- Uses repeated `slices.Contains` checks (linear scans), acceptable for small cap sets but not optimal asymptotically.

### Study notes
- `NormalizeCapabilities` must run before merge/validation-sensitive logic to avoid prefix/case mismatches.
- `ALL` semantics are asymmetric by design:
  - `drop=ALL` => result is only explicitly added caps.
  - `add=ALL` => base replaced by current bounding set, then drops applied.
- Conflict detection is explicit and duplicated in two loops for defensive clarity.

