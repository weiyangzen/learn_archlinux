# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gogo/proto/enum.go

Source group: `group-033668-0f680f486bdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/gogo/proto/enum.go`

**Purpose**
- Provides small compatibility helpers for enum JSON encoding/decoding in BuildKit’s vendored `gogo` transition package.
- Bridges behavior between older numeric enum JSON and newer symbolic-string enum JSON.

**Important symbols / behavior**
- `MarshalJSONEnum(m map[int32]string, value int32) ([]byte, error)`
  - Looks up enum numeric value in `m`.
  - Falls back to decimal string (`strconv.Itoa`) if unknown.
  - Always marshals as JSON string.
- `UnmarshalJSONEnum(m map[string]int32, data []byte, enumName string) (int32, error)`
  - If `data` starts with `"`: treats input as symbolic enum string, resolves via `m`.
  - Otherwise treats input as numeric enum and unmarshals into `int32`.
  - Error text includes `enumName` for diagnostics.

**Dependencies**
- Stdlib: `encoding/json`, `strconv`.
- External: `github.com/pkg/errors` for formatted error wrapping.

**Integration role**
- Used as a utility layer inside BuildKit’s protobuf-related compatibility code (`util/gogo/proto`).
- Helps keep JSON enum handling stable across mixed producers/consumers that may emit either string or numeric enum representations.

**Risks / edge cases**
- `data[0]` is accessed without length check; empty `data` would panic.
- Error return values are not fully consistent (`-1` in one path, `0` in others).
- Unknown enum in marshal is emitted as numeric string, which may hide mapping drift until decode/validation downstream.

**Study notes**
- This is intentionally narrow “shim” code, not a full enum framework.
- Key interoperability detail: decode path explicitly supports both legacy and modern JSON enum formats.

