# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go

Source group: `group-035716-c70122c6446e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/strslice/README.md`

### Purpose
Documents provenance: this package is vendored/replicated from Docker `v17.04.0-ce` (`api/types/strslice`).

### Important symbols/configuration
No code symbols; key metadata is the upstream source/version reference.

### Dependencies
None directly; acts as human-facing lineage documentation.

### Integration role
Signals compatibility intent with Docker-era JSON behavior for string-or-list fields. Useful when auditing behavior differences or planning upstream syncs.

### Risks
- Upstream drift risk: vendored copy may diverge from current Docker/container ecosystem behavior.
- Minimal README context means maintainers must inspect code/history elsewhere for rationale beyond provenance.

### Study notes
- Treat this as a compatibility shim with historical semantics, not an actively evolving local abstraction.
- If behavior bugs appear, compare against both the referenced Docker tag and current Podman/Image usage before changing.

---

## `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go`

### Purpose
Implements `StrSlice`, a `[]string` wrapper with custom JSON unmarshalling that accepts either:
- JSON array of strings (`["a","b"]`)
- JSON single string (`"a"`, normalized to `[]string{"a"}`)

### Important symbols/configuration
- `type StrSlice []string`
- `func (e *StrSlice) UnmarshalJSON(b []byte) error`
  - `len(b) == 0` returns `nil` without mutation (preserves existing/default value).
  - First attempts `json.Unmarshal` into `[]string`.
  - Fallback attempts unmarshal into `string`, then appends to slice.

### Dependencies
- Standard library: `encoding/json`.
- No external imports.

### Integration role
Compatibility layer for config/schema fields that are historically polymorphic (string-or-list). Reduces caller complexity by normalizing input shape early in decoding.

### Risks
- Type strictness: non-string scalars/objects fail, which is good for correctness but may surprise loose inputs.
- Empty-input semantics are special (`len(b)==0` preserves prior value), which can affect defaulting behavior in pipelines that may pass empty byte slices.
- As a vendored compatibility type, changing behavior can break backward compatibility across config parsing paths.

### Study notes
- This type only customizes unmarshal; marshal behavior remains default slice JSON (`[]`/array).
- Key behavior to test in callers: `""`, `[]`, `["x"]`, `"x"`, invalid JSON, and zero-length byte input preservation semantics.

