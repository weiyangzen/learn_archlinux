# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/status/status.go

Source group: `group-037742-cbd58a5da6c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/status/status.go`

**Purpose**
- Public gRPC status helper layer for creating, converting, and inspecting RPC errors.
- Enforces gRPC error invariants: `OK` should map to `nil` error; non-`nil` error should not represent `OK`.
- Wraps `google.golang.org/grpc/internal/status` with a stable external API.

**Important symbols / behavior**
- `type Status = status.Status`: alias to internal immutable status type.
- Constructors:
  - `New`, `Newf` create `*Status`.
  - `Error`, `Errorf`, `ErrorProto` create `error` (return `nil` when code is `OK`).
  - `FromProto` converts protobuf `google.rpc.Status` to `*Status`.
- Conversion/introspection:
  - `FromError(err) (*Status, ok bool)`:
    - Handles direct `GRPCStatus() *Status` and wrapped errors (`errors.As`).
    - If wrapped, preserves original status code/details but rewrites message to full outer `err.Error()`.
    - Returns `Unknown` + message for non-gRPC-compatible errors.
    - Treats `GRPCStatus()==nil` as invalid/ambiguous and coerces to `Unknown`.
  - `Convert(err)` ignores `ok` and returns status-like result.
  - `Code(err)` fast-paths `nil -> codes.OK`, else uses `Convert(err).Code()`.
  - `FromContextError(err)` maps context cancellations/timeouts to `Canceled` / `DeadlineExceeded`, else `Unknown`.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`.
- Proto: `google.golang.org/genproto/googleapis/rpc/status` (`spb.Status`).
- gRPC: `google.golang.org/grpc/codes`, `google.golang.org/grpc/internal/status`.

**Integration role**
- Core adapter used by server/client codepaths to normalize errors into transport-safe gRPC status form.
- Ensures interoperability between plain Go errors, wrapped errors, context errors, and protobuf status payloads.

**Risks / edge cases**
- `FromError(nil)` returns `nil, true` (not an allocated `OK` status); callers must handle nil `*Status`.
- Wrapping behavior changes visible message (`p.Message = err.Error()`), which can leak outer-layer context text.
- Any custom error implementing `GRPCStatus()` but returning `nil` is downgraded to `Unknown`, potentially surprising library authors.

**Study notes**
- Pay attention to `errors.As` path: it is key for Go 1.13+ wrapped error compatibility.
- Distinguish `Code(err)` (cheap code extraction) vs `FromError` (full status conversion semantics).
- This file is API glue; actual status representation/serialization logic lives in vendored `grpc/internal/status`.

