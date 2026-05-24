# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/pretty/pretty.go

Source group: `group-037720-924f3543df32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/pretty/pretty.go`

### Purpose
Utility helpers for log-friendly JSON rendering inside gRPC internals. It aims to produce readable output for both protobuf messages and regular Go values, with safe fallbacks when marshaling fails.

### Important symbols / configuration
- `const jsonIndent = "  "`: global indentation style (2 spaces) used across functions.
- `func ToJSON(e any) string`:
  - Detects legacy protobuf (`protoadapt.MessageV1`) and upgrades to V2 via `protoadapt.MessageV2Of`.
  - For protobuf V2 (`protoadapt.MessageV2`), uses `protojson.MarshalOptions{Indent: "  ", Multiline: true}`.
  - For non-protobuf types, uses `encoding/json.MarshalIndent`.
  - On any marshal failure, falls back to `fmt.Sprintf("%+v", ...)`.
- `func FormatJSON(b []byte) string`:
  - Re-indents raw JSON bytes using `json.Indent`.
  - Returns original bytes as string if input is not valid JSON.

### Dependencies
- Standard library: `bytes`, `encoding/json`, `fmt`.
- Protobuf stack:
  - `google.golang.org/protobuf/encoding/protojson`
  - `google.golang.org/protobuf/protoadapt`

### Integration role
- Located under vendored gRPC `internal/pretty`, so likely used by internal logging/debug paths where structured payload visibility matters.
- Handles mixed data models (proto v1/v2 and plain structs) to keep callers simple: they can pass “anything” and get a printable representation.

### Risks / edge cases
- Protobuf `Any` resolution can fail when message types are not linked/imported (called out in code comment), causing fallback to `%+v` instead of JSON.
- Fallback `%+v` is readable but not machine-parseable JSON; log consumers expecting JSON may break.
- `FormatJSON` silently returns unformatted input on invalid JSON, which avoids crashes but may hide malformed payload issues.
- No explicit redaction/sanitization; sensitive fields could be logged as-is.

### Study notes
- This file is intentionally defensive: it prioritizes “always return something printable” over strict serialization guarantees.
- Good example of protobuf v1→v2 compatibility handling via `protoadapt`.
- For downstream analysis, inspect callers of `pretty.ToJSON` to understand whether outputs are only human-facing logs or also parsed by tooling.

