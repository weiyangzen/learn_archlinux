# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/pretty/pretty.go

Source group: `group-034449-b7162ba3f993`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/pretty/pretty.go`

### Purpose
Utility helpers for log-friendly JSON rendering inside gRPC internals. It normalizes pretty-print behavior and provides safe fallbacks when serialization fails.

### Important symbols / configuration
- `const jsonIndent = "  "`: global two-space indentation policy.
- `func ToJSON(e any) string`:
  - Converts protobuf v1 messages to v2 via `protoadapt.MessageV2Of`.
  - For protobuf messages (`protoadapt.MessageV2`), uses `protojson.MarshalOptions{Indent: "  ", Multiline: true}`.
  - For non-protobuf values, uses `json.MarshalIndent`.
  - On any marshal error, falls back to `fmt.Sprintf("%+v", ...)`.
- `func FormatJSON(b []byte) string`:
  - Re-indents raw JSON bytes via `json.Indent`.
  - Returns original bytes as string if input is not valid JSON.

### Dependencies
- Stdlib: `bytes`, `encoding/json`, `fmt`.
- Protobuf ecosystem:
  - `google.golang.org/protobuf/encoding/protojson`
  - `google.golang.org/protobuf/protoadapt`

### Integration role
Located under vendored gRPC `internal/pretty`, so it is a shared internal formatting primitive for diagnostic/log paths in gRPC-related code. It is intentionally resilient: logging still emits something readable even when schema/type resolution is incomplete.

### Risks / caveats
- Fallback `%+v` output is not structured JSON; downstream JSON log consumers may break if they assume JSON always.
- `protojson` can fail for unresolved embedded types (comment mentions `Any` + xDS v2 cases), leading to degraded observability format.
- Pretty formatting (`Indent`, multiline) increases payload size and CPU cost vs compact JSON.

### Study notes
- Key design choice is “never fail logging”: every path returns a string.
- This file also bridges protobuf v1/v2 compatibility, which is relevant when auditing mixed-version protobuf usage in vendored stacks.

