# Research: sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/strslice/strslice.go

Source group: `group-035442-93c1056c7a7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/openshift/imagebuilder/strslice/strslice.go`

**Purpose**
- Defines `StrSlice`, a `[]string` wrapper with custom JSON decoding to accept either a single JSON string or a JSON array of strings.

**Important symbols / behavior**
- `type StrSlice []string`
- `func (e *StrSlice) UnmarshalJSON(b []byte) error`
- `len(b) == 0` returns `nil` without modifying `*e`, explicitly preserving pre-set/default values.
- Decode strategy:
1. Try `json.Unmarshal(b, &p)` where `p` is `[]string`.
2. If that fails, try `json.Unmarshal(b, &s)` where `s` is `string`, then wrap as one-element slice.
3. Assign decoded result to `*e`.

**Dependencies**
- Standard library only: `encoding/json`.
- Relies on `json.Unmarshaler` interface contract for integration with Go JSON decode paths.

**Integration role**
- Normalizes two JSON input forms into one internal representation (`[]string`), reducing caller-side branching and making downstream handling consistent.

**Risks / edge cases**
- `null` will decode through the slice path and set the value to `nil` (different from “preserve existing” behavior used only for `len(b)==0`).
- Only supports `string` or `[]string`; mixed-type arrays or other JSON types return an error.
- `len(b)==0` preservation behavior depends on callers passing empty bytes (not typical in standard JSON document decoding).

**Study notes**
- Array-first decode is intentional: native array input is preserved directly.
- Single-string fallback ensures legacy/compact config compatibility without changing consumer code.


