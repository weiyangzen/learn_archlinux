# Research: sources/virtualization-containers/moby/vendor/github.com/secure-systems-lab/go-securesystemslib/cjson/canonicaljson.go

Source group: `group-033916-a017e9470f7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/secure-systems-lab/go-securesystemslib/cjson/canonicaljson.go`

**Purpose**
- Implements OLPC Canonical JSON encoding for deterministic byte output.
- Converts arbitrary Go input to JSON, then re-encodes with stable key ordering and constrained value formatting (used for reproducible hashing/signing flows).

**Important Symbols / Behavior**
- `encodeCanonicalString(s string)`: escapes `\` and `"` only, wraps in quotes.
- `encodeCanonical(obj, *strings.Builder)`: recursive canonical encoder for:
  - `string`, `bool`, `nil`
  - `json.Number` (must pass `Int64()` check; floats are rejected via panic)
  - `[]interface{}` (preserves order)
  - `map[string]interface{}` (sorts keys lexicographically before encoding)
- `EncodeCanonical(obj interface{}) ([]byte, error)`:
  - Marshals input to JSON (`json.Marshal`) then decodes with `dec.UseNumber()`.
  - Uses panic/recover to translate internal panics into returned `error`.
  - Pre-grows `strings.Builder` to input JSON size.

**Dependencies**
- Standard library only: `bytes`, `encoding/json`, `errors`, `fmt`, `reflect`, `sort`, `strings`.

**Integration Role**
- Sits as a deterministic serialization utility in `go-securesystemslib/cjson`.
- Vendor location under Moby suggests it supports security metadata/signature workflows that require canonical JSON bytes.

**Risks / Edge Cases**
- Integer validation via `json.Number.Int64()` rejects:
  - floating-point numbers (intended),
  - and also integers outside int64 range (may be stricter than some canonical JSON expectations).
- Panic-driven control flow (`panic` + `recover`) can obscure error provenance and stack context.
- The “marshal then unmarshal” struct-to-map hack (`FIXME`) may alter representation semantics (e.g., custom marshaling effects, type coercions) before canonicalization.
- String escaping is minimal (only `\` and `"`), so behavior relies on OLPC rules rather than broader JSON escaping expectations some systems assume.

**Study Notes**
- Compare this OLPC-style canonicalization with RFC 8785 (JCS): number handling and string normalization rules differ.
- If interoperability issues appear, inspect number range expectations and string escaping assumptions first.

