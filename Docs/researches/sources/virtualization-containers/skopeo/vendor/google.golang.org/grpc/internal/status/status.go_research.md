# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/status/status.go

Source group: `group-037730-e7db2221ac93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/status/status.go`

### Purpose
Implements gRPC internal status/error handling around `google.rpc.Status` for code/message/details, with strict invariant behavior:
- non-`nil` error must not represent `codes.OK`
- `codes.OK` must map to `nil` error

It provides constructors, conversion to/from protobuf, detail attachment/extraction, and `error` interoperability.

### Important symbols / behavior
- `type Status struct { s *spb.Status }`
  - Immutable wrapper around protobuf status.
- `New`, `Newf`, `Err`, `Errorf`
  - Core constructors for status and error.
- `FromProto`, `Proto`, `RawStatusProto`
  - Safe clone-based conversion (`FromProto`/`Proto`) vs raw internal pointer exposure (`RawStatusProto`, for gRPC internals).
- `NewWithProto(code, message, statusProto []string)`
  - Parses `grpc-status-details-bin` header payload; only trusts it when decoded and code matches `grpc-status`.
  - On mismatch, synthesizes `codes.Internal` with diagnostic message.
- `WithDetails(details ...protoadapt.MessageV1)`
  - Appends `Any`-encoded detail messages; rejects `codes.OK`.
- `Details() []any`
  - Decodes detail `Any` messages; preserves/normalizes V1/V2 proto compatibility via `protoadapt`.
  - Returns decode errors inline in the slice for per-detail failure handling.
- `type Error struct { s *Status }`
  - Implements `error`, `GRPCStatus()`, and `Is(target error)` (semantic equality via full proto equality).
- `IsRestrictedControlPlaneCode`
  - gRFC A54 helper for disallowed control-plane codes.
  
### Dependencies
- `google.golang.org/genproto/googleapis/rpc/status` (`spb.Status`)
- `google.golang.org/grpc/codes`
- `google.golang.org/protobuf/proto`
- `google.golang.org/protobuf/protoadapt`
- `google.golang.org/protobuf/types/known/anypb`
- stdlib: `errors`, `fmt`

### Integration role
This is a foundational vendored internal gRPC module used by RPC client/server paths to:
- materialize transport status into typed Go errors
- propagate structured error details across wire boundaries
- enforce consistency between transport headers and protobuf detail payloads

In Skopeo’s vendored tree, it underpins gRPC-dependent components’ error semantics without app-level reimplementation.

### Risks / edge cases
- `NewWithProto` silently drops details when header count != 1 or unmarshal fails (intentional fallback, but detail loss possible).
- Header/code mismatch escalates to `codes.Internal`, potentially masking original remote code.
- `RawStatusProto` breaks immutability if misused (internal-only escape hatch).
- `Details()` returns mixed `[]any` (messages + `error` values), requiring careful type handling by callers.
- `WithDetails` is V1-API typed; compatibility logic is subtle and easy to misuse in custom proto plumbing.

### Study notes
- Track clone vs raw-pointer APIs (`Proto` vs `RawStatusProto`) to understand mutation safety boundaries.
- The V1/V2 bridging comments in `Details()` are key to backward compatibility behavior.
- `Error.Is` uses full proto equality (`proto.Equal`), so equivalence is stricter than code-only matching.


