# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go

Source group: `group-037524-7abe36a1809e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/strslice/README.md`

### Purpose
Documents provenance: this package is copied from Docker `v17.04.0-ce` (`api/types/strslice`), signaling compatibility and historical behavior inheritance.

### Important symbols/configuration
No code symbols; key metadata is the upstream source/version link.

### Dependencies
None in-file. Indirectly implies dependency on Docker’s historical API semantics.

### Integration role
Acts as maintainership context for vendored code in `go.podman.io/image/v5`: helps reviewers understand why behavior matches legacy Docker JSON handling rather than a newly designed local type.

### Risks
- Upstream divergence risk: vendored copy may drift from modern Docker/Podman expectations.
- Limited documentation risk: only provenance is stated; no behavior contract beyond source code.

### Study notes
- Treat this package as compatibility-focused.
- When changing behavior, compare against the referenced Docker version to avoid subtle regressions.

---

## FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/strslice/strslice.go`

### Purpose
Defines `StrSlice`, a JSON-unmarshalable string slice that accepts either:
1. JSON string array (`["a","b"]`), or  
2. single JSON string (`"a"`, normalized to `[]string{"a"}`).

Also preserves existing value when input bytes are empty.

### Important symbols/configuration
- `type StrSlice []string`
- `func (e *StrSlice) UnmarshalJSON(b []byte) error`
  - `len(b) == 0` => returns `nil` without modifying target (`default-preserving` behavior).
  - First tries `json.Unmarshal` into `[]string`.
  - Fallback tries into `string`, then wraps into one-element slice.
  - Assigns parsed result to `*e`.

### Dependencies
- Standard library `encoding/json` only.
- No internal package coupling shown in this file.

### Integration role
Provides tolerant config/API decoding for container-image tooling where historical schemas may emit either scalar or list forms (common in Docker-compatible JSON fields). Reduces caller-side branching and keeps wire-format compatibility centralized.

### Risks
- Ambiguity acceptance: permissive decoding can mask producer-side schema inconsistency.
- No special handling for `null`: behavior depends on `encoding/json` defaults (array decode path may succeed/fail based on type compatibility); callers should verify desired `null` semantics.
- Empty-byte preservation is intentional but can surprise if callers expect explicit reset on empty input.

### Study notes
- Useful pattern for backward-compatible JSON schema evolution.
- If adding `MarshalJSON`, ensure round-trip semantics are explicit (always array vs preserve scalar form).
- Before refactors, test cases should cover: empty input, scalar string, string array, invalid JSON, and `null`.

