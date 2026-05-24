# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/status/status.go

Source group: `group-029259-a9dc9e19161f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/status/status.go`

### Purpose
Public gRPC status/error facade used by callers to create, convert, and inspect RPC errors while delegating core representation to `google.golang.org/grpc/internal/status`.  
It enforces key invariants noted in comments: `OK` should map to `nil` error, and non-`nil` errors should not represent `OK`.

### Important symbols and behavior
- `type Status = status.Status`  
  Type alias to internal immutable status object (code, message, details).
- Constructors/helpers:
  - `New`, `Newf` -> build `*Status`
  - `Error`, `Errorf` -> build `error` (`OK` -> `nil`)
  - `ErrorProto`, `FromProto` -> bridge proto status (`spb.Status`)
- Conversion/introspection:
  - `FromError(err)` -> returns `(*Status, ok)` with nuanced handling:
    - `nil` error => `(nil, true)`
    - direct/ wrapped `GRPCStatus() *Status` => extracts status
    - if extracted `GRPCStatus()` is `nil`, coerces to `codes.Unknown` + `err.Error()`, `ok=false`
    - wrapped grpc status rewrites proto message to full `err.Error()` before returning
  - `Convert(err)` -> status-only convenience wrapper around `FromError`
  - `Code(err)` -> fast path for `nil` => `codes.OK`; else `Convert(err).Code()`
  - `FromContextError(err)` -> maps `context.DeadlineExceeded`/`context.Canceled` via `errors.Is`; otherwise `codes.Unknown`

### Dependencies
- Stdlib: `context`, `errors`, `fmt`
- gRPC/proto:
  - `google.golang.org/grpc/codes`
  - `google.golang.org/grpc/internal/status`
  - `google.golang.org/genproto/googleapis/rpc/status` (aliased `spb`)

### Integration role
This is the stable API surface many components call (servers returning errors, clients decoding errors), while actual status struct logic stays in internal package.  
In vendored `containerd`, it underpins consistent RPC error semantics across gRPC interactions and error wrapping layers.

### Risks / edge cases
- `FromError` returns `nil, true` for `err == nil`; callers must not dereference without nil-check.
- Non-gRPC or malformed `GRPCStatus()==nil` paths are downgraded to `codes.Unknown`, which may hide original intent.
- Wrapped status path mutates copied proto message (`p.Message = err.Error()`), intentionally broadening message text to full wrapped chain; can change what downstream logs/users see.
- `FromContextError` only special-cases canceled/deadline; all else become `Unknown`.

### Study notes
- Pay attention to distinction between `ok` from `FromError` and resulting `Status.Code()`: they convey different compatibility signals.
- This file is mostly policy glue; deeper serialization/details behavior lives in `grpc/internal/status`.

