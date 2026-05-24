# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go

Source group: `group-027990-35137a45429f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/strslice/README.md`
- **Purpose:** Documents provenance: this package is copied from Docker `v17.04.0-ce` (`api/types/strslice`).
- **Important symbols/configuration:** None; metadata-only.
- **Dependencies:** External lineage to Docker’s historical implementation.
- **Integration role:** Signals this vendored code is compatibility-oriented and likely kept close to upstream semantics.
- **Risks:** Drift risk if local behavior diverges from upstream expectations while README still implies parity.
- **Study notes:** When auditing behavior differences, compare against the referenced Docker tag first.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go`
- **Purpose:** Defines `StrSlice` with permissive JSON decoding for fields that may be either a single string or an array of strings.
- **Important symbols/configuration:**
  - `type StrSlice []string`
  - `func (e *StrSlice) UnmarshalJSON(b []byte) error`
  - Special case: `len(b) == 0` returns `nil` without mutating `*e` (preserves pre-set defaults).
- **Dependencies:** Standard library `encoding/json` only.
- **Integration role:** Backward/format-compat layer for heterogeneous JSON producers; normalizes decoded value into `[]string`.
- **Risks:**
  - Accepting two JSON shapes can hide producer inconsistencies.
  - Subtle state semantics: empty input preserves prior value; `null`/`[]`/`""` produce different slice outcomes.
  - Error propagation only when value is neither `[]string` nor `string`.
- **Study notes:**
  - Expected decode paths: array-first, then scalar fallback.
  - Good test matrix: `[]`, `["a"]`, `"a"`, `""`, `null`, invalid types (`1`, `{}`), and zero-length byte input.


