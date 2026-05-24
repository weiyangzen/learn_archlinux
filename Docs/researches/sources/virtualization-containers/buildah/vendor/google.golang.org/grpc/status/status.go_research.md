# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/status/status.go

Source group: `group-028213-4ca9f164d924`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/status/status.go`

**Purpose**
- Public gRPC status/error facade for Go code, wrapping `google.golang.org/grpc/internal/status`.
- Enforces core invariant: `codes.OK` maps to `nil` error; non-`nil` error should not carry `OK`.
- Normalizes conversion between Go `error`, gRPC `Status`, and protobuf `google.rpc.Status`.

**Important symbols / behavior**
- `type Status = status.Status`: exported alias to internal status type (not a new type).
- Constructors:
  - `New`, `Newf` -> `*Status`
  - `Error`, `Errorf`, `ErrorProto` -> `error` (returns `nil` for `OK`)
  - `FromProto` -> wraps protobuf status.
- Conversion APIs:
  - `FromError(err) (*Status, ok bool)`:
    - `nil` err => `(nil, true)` (note: comment says OK status; implementation returns `nil` pointer as OK representation).
    - Direct or wrapped `GRPCStatus() *Status` supported.
    - If `GRPCStatus()` is `nil`, coerces to `codes.Unknown` with `err.Error()`.
    - Wrapped status path rewrites proto message to full outer `err.Error()`.
  - `Convert(err)` ignores `ok`.
  - `Code(err)` fast-paths `nil` => `codes.OK`, else `Convert(err).Code()`.
  - `FromContextError(err)` maps deadline/cancel via `errors.Is`, else `Unknown`.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`.
- gRPC/proto:
  - `google.golang.org/grpc/codes`
  - `google.golang.org/grpc/internal/status`
  - `google.golang.org/genproto/googleapis/rpc/status` (`spb.Status`).

**Integration role**
- Central compatibility layer for RPC error handling across client/server code.
- Lets application and transport layers exchange canonical gRPC codes/messages/details while still using idiomatic Go `error`.
- Handles wrapped errors (`errors.As`/`errors.Is`) to preserve behavior in modern Go error chains.

**Risks / edge cases**
- `GRPCStatus() == nil` is treated as malformed and downgraded to `Unknown`; custom error types implementing `GRPCStatus` must avoid returning `nil`.
- Wrapped status conversion mutates message to outer `err.Error()`, which can leak extra context or alter expected wire-visible message text.
- `Convert` discards `ok`, so callers may miss whether an error was truly gRPC-native vs synthesized `Unknown`.

**Study notes**
- Focus on `FromError` decision tree; it defines most semantic guarantees.
- Compare comment vs implementation for `nil` handling (`nil` pointer representing OK) to avoid misunderstanding in downstream usage.
- Understand why `Code(err)` avoids `FromError` allocation on `nil` hot path.

