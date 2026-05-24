# Research: sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/scanner.go

Source group: `group-028863-afc77da81ce2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/LICENSE`
- **Purpose:** BSD-3-Clause style license for this vendored JSON fork.
- **Important symbols/configuration:** Redistribution allowed in source/binary with notice retention, disclaimer, and non-endorsement clause.
- **Dependencies:** None (legal text only).
- **Integration role:** Governs reuse of the fork inside `go-jose` vendored in `containerd`.
- **Risks:** Compliance risk if notices/disclaimer are removed from redistributed artifacts.
- **Study notes:** Treat as third-party license boundary for this subtree.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/README.md`
- **Purpose:** Documents security/interop deltas from upstream `encoding/json` (Go 1.6 fork).
- **Important symbols/configuration:** Case-sensitive object key matching; duplicate-key rejection on decode.
- **Dependencies:** Conceptual link to JOSE parsing behavior across languages.
- **Integration role:** Explains why this package exists instead of stdlib JSON in `go-jose`.
- **Risks:** Behavior differs from default Go JSON expectations; callers may break if they rely on case-insensitive matching or “last key wins”.
- **Study notes:** This README is the contract to verify against implementation (`decode.go`).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/decode.go`
- **Purpose:** Core JSON unmarshal implementation (reflection-based + interface fast paths).
- **Important symbols/configuration:** `Unmarshal`, `decodeState`, `Number`, `NumberUnmarshalType` (`UnmarshalFloat`, `UnmarshalJSONNumber`, `UnmarshalIntOrFloat`), `Unmarshaler`, `UnmarshalTypeError`.
- **Dependencies:** `scanner`/`checkValid`/`nextValue` from `scanner.go`; struct-field cache from `encode.go` (`cachedTypeFields`); `encoding.TextUnmarshaler`; base64 decode for `[]byte`.
- **Integration role:** Enforces fork-specific strictness: duplicate keys rejected in both typed object decode and `objectInterface`; struct key match is exact byte match (`bytes.Equal`) enabling case-sensitive behavior.
- **Risks:** Panic/recover control flow is complex; stale doc comments still describe case-insensitive struct matching (implementation differs); numeric coercion in `UnmarshalIntOrFloat` can still surprise with scientific notation and float-to-int conversion edge cases.
- **Study notes:** Key paths: `object()`, `literalStore()`, `convertNumber()`, `indirect()`. Validate all assumptions here when debugging JOSE parse mismatches.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/encode.go`
- **Purpose:** Core JSON marshal implementation with reflection, field discovery, and escaping.
- **Important symbols/configuration:** `Marshal`, `MarshalIndent`, `HTMLEscape`, `Marshaler`, `UnsupportedTypeError`, `UnsupportedValueError`, `encodeState`, `encoderCache`, `field`/`typeFields`/`cachedTypeFields`.
- **Dependencies:** `tags.go` (`parseTag`, `tagOptions.Contains`); `indent.go` (`compact` used to validate custom `MarshalJSON` output); reflection and sync caches.
- **Integration role:** Provides deterministic JSON object encoding (sorted map keys), struct-tag semantics, and HTML-safe string escaping used by higher-level JOSE serialization.
- **Risks:** No cycle detection (can recurse forever); unsupported kinds (chan/func/complex) fail; pointer-vs-value marshaler method-set behavior can be subtle; fork age (Go 1.6 lineage) may diverge from modern stdlib behavior.
- **Study notes:** Field resolution logic (`typeFields`, `dominantField`) is critical for embedded structs and tag conflict handling.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/indent.go`
- **Purpose:** Output formatting helpers (`Compact`, `Indent`) and internal `compact`.
- **Important symbols/configuration:** `Compact(dst, src)`, `Indent(dst, src, prefix, indent)`, `compact(..., escape bool)`.
- **Dependencies:** `scanner` state machine for syntax validation while transforming bytes.
- **Integration role:** Used for pretty-printing and for validating/normalizing custom marshaler output (`compact(..., true)` from encoder path).
- **Risks:** Invalid JSON truncates destination back to original length; escaping mode changes output bytes (`<`, `>`, `&`, U+2028/U+2029).
- **Study notes:** Good place to inspect if output formatting or HTML-escape behavior looks unexpected.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/scanner.go`
- **Purpose:** Hand-written finite-state JSON tokenizer/validator shared across decode/stream/formatting paths.
- **Important symbols/configuration:** `scanner`, opcode constants (`scanBeginObject`, `scanEnd`, `scanError`, etc.), parse states (`parseObjectKey`, `parseArrayValue`), `checkValid`, `nextValue`, `SyntaxError`, `undo`.
- **Dependencies:** Used pervasively by `decode.go`, `stream.go`, and `indent.go`.
- **Integration role:** Single source of JSON syntax truth for this fork, including token boundaries and error offsets.
- **Risks:** State-machine complexity is high; subtle regressions likely if modified without broad tests; `undo` misuse panics.
- **Study notes:** Understand `stateEndValue` + delayed `scanEnd` behavior first; many higher-level behaviors depend on that contract.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/stream.go`
- **Purpose:** Streaming decoder/encoder and token API (`Decoder`, `Encoder`, `Token`, `Delim`, `RawMessage`).
- **Important symbols/configuration:** `Decoder.Decode`, `Decoder.Token`, `Decoder.More`, `UseNumber` (deprecated), `SetNumberType`, `Encoder.Encode`, token-state constants.
- **Dependencies:** `decodeState` from `decode.go`; scanner-driven `readValue` buffering; encode path from `encode.go`.
- **Integration role:** Enables incremental JSON IO for callers that cannot load full payloads, while still using strict fork decode semantics.
- **Risks:** Decoder keeps sticky `dec.err` on stream errors; internal buffering may read past requested value; token-state machine misuse returns syntax errors that can be non-obvious.
- **Study notes:** `readValue()` + `tokenPrepareForDecode()` are the two key control points for stream parsing behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/go-jose/go-jose/v4/json/tags.go`
- **Purpose:** Utility parsing for struct `json` tags.
- **Important symbols/configuration:** `parseTag(tag)`, `tagOptions.Contains(optionName)`.
- **Dependencies:** Consumed by field discovery in `encode.go` (and indirectly decode struct mapping via shared cached fields).
- **Integration role:** Controls behavior for names/options like `omitempty` and `string`.
- **Risks:** Minimal; incorrect assumptions about option parsing could propagate to marshal/unmarshal field behavior.
- **Study notes:** Simple helper, but central to understanding tag-driven behavior across both encode and decode paths.

