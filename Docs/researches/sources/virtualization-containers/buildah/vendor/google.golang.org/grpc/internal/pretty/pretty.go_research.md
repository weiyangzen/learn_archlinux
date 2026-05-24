# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/pretty/pretty.go

Source group: `group-028186-7a645aaf44ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/pretty/pretty.go`

**Purpose**
- Provides small logging-oriented helpers to convert values into readable JSON strings.
- Handles protobuf messages specially so gRPC internal structs/events are printed in a structured, multiline way.

**Important symbols / configuration**
- `const jsonIndent = "  "`: global formatting choice (2-space indent) used by both helpers.
- `ToJSON(e any) string`:
  - Adapts protobuf v1 messages (`protoadapt.MessageV1`) to v2 via `protoadapt.MessageV2Of`.
  - For protobuf v2 messages, uses `protojson.MarshalOptions{Indent: "  ", Multiline: true}`.
  - Fallback on marshal failure: `fmt.Sprintf("%+v", ...)`.
  - For non-protobuf values, uses `json.MarshalIndent`; same fallback on error.
- `FormatJSON(b []byte) string`:
  - Pretty-prints raw JSON bytes via `json.Indent`.
  - Returns original input string unchanged if indentation fails.

**Dependencies**
- Stdlib: `bytes`, `encoding/json`, `fmt`.
- Protobuf stack: `google.golang.org/protobuf/encoding/protojson`, `google.golang.org/protobuf/protoadapt`.

**Integration role**
- Internal utility in vendored gRPC code (`internal/pretty`), likely consumed by diagnostics/logging paths where readability matters more than strict serialization guarantees.
- Bridges mixed protobuf API generations (v1/v2) to keep logging behavior consistent across message types.

**Risks / edge cases**
- Fallback to `%+v` may expose verbose/internal fields and can be less stable/readable than JSON.
- `protojson` failure path explicitly mentions unresolved `Any` type cases (e.g., missing imported message types), so output quality may degrade in those scenarios.
- Silent fallback behavior hides marshal errors; useful for resilience, but can obscure data-quality/debugging issues.
- Pretty formatting allocates and may be expensive in high-volume hot logging paths.

**Study notes**
- This file prioritizes “never fail logging output” over strict correctness signaling.
- Key design pattern: type-switch-like handling with protobuf-first path, generic JSON second, string fallback last.
- If auditing logging consistency, compare callers that use `ToJSON` vs raw `%v` formatting to identify output mismatch sources.

