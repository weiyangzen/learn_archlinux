# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/pretty/pretty.go

Source group: `group-029232-e8f3ed5d5d01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/pretty/pretty.go`

**Purpose**
- Provides small internal helpers to render values as human-readable JSON for logging/debug output in gRPC internals.
- Handles both protobuf messages and generic Go values with graceful fallback behavior.

**Important symbols / configuration**
- `const jsonIndent = "  "`: standard 2-space indentation used across both helpers.
- `ToJSON(e any) string`:
  - Adapts legacy proto v1 messages (`protoadapt.MessageV1`) to v2 (`MessageV2Of`).
  - For protobuf v2 messages, uses `protojson.MarshalOptions{Indent: "  ", Multiline: true}`.
  - For non-proto values, uses `encoding/json.MarshalIndent`.
  - On marshal failure, falls back to `fmt.Sprintf("%+v", ...)`.
- `FormatJSON(b []byte) string`:
  - Runs `json.Indent` on raw JSON bytes.
  - Returns original bytes as string if indentation/parsing fails.

**Dependencies**
- Stdlib: `bytes`, `encoding/json`, `fmt`.
- Protobuf stack: `google.golang.org/protobuf/encoding/protojson`, `google.golang.org/protobuf/protoadapt`.

**Integration role**
- Shared utility likely used by internal logging paths where stable, readable serialization is preferred over strict failure handling.
- Vendor placement (`containerd/vendor/...`) means behavior is pinned to the vendored gRPC version, not upstream head.

**Risks / caveats**
- Fallback `"%+v"` can leak internal/sensitive fields into logs if callers pass sensitive structs/messages.
- `protojson` failure path is expected for unresolved `Any` types (notably noted for xDS v2); output quality degrades to Go struct formatting.
- Returns strings (not errors), so callers cannot distinguish “valid JSON output” vs “fallback representation” without extra checks.

**Study notes**
- This file optimizes for observability robustness: never fail hard on formatting.
- Proto adaptation (`MessageV1` -> `MessageV2`) is key compatibility glue for mixed protobuf APIs.
- Useful to inspect call sites to confirm whether outputs are consumed by humans only (safe) or by JSON parsers (unsafe due to fallback non-JSON strings).

