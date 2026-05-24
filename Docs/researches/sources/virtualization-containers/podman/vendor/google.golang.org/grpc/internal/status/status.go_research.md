# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/status/status.go

Source group: `group-035974-69ff64f96acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/status/status.go`

**Purpose**
- Implements gRPC internal status/error model around `google.rpc.Status` (`spb.Status`), including creation, serialization-safe cloning, detail attachment/extraction, and `error` integration.
- Enforces core invariant documented in package comment: `OK` status maps to `nil` error; non-`nil` error must not carry `OK`.

**Important symbols / behavior**
- `type Status struct { s *spb.Status }`: immutable wrapper (immutability maintained by cloning in key paths).
- Constructors:
  - `New`, `Newf`, `FromProto` (clone proto), `Err`, `Errorf`.
  - `NewWithProto(code, message, statusProto []string)`: gRPC-internal path to reconcile transport headers and optional `grpc-status-details-bin`.
- Accessors:
  - `Code()`, `Message()`, `Proto()` (clone), `String()`.
- Error conversion:
  - `(*Status).Err()` returns `nil` on `codes.OK`, else `*Error`.
  - `type Error` implements `error`, `GRPCStatus()`, and `Is(target error)` via `proto.Equal`.
- Details handling:
  - `WithDetails(details ...protoadapt.MessageV1)` appends `Any`-encoded details; rejects `OK` code.
  - `Details() []any` decodes each `Any`; decode failures are inserted as `error` values in-place.
  - Uses `protoadapt.MessageV2Of`/`MessageV1Of` to preserve caller-visible message type compatibility across protobuf V1/V2 APIs.
- Control-plane policy helper:
  - `IsRestrictedControlPlaneCode(*Status)` checks gRFC A54-restricted codes.
- Internal escape hatch:
  - `RawStatusProto(*Status)` returns underlying mutable proto pointer (intended for gRPC internals).

**Dependencies**
- Protobuf/gRPC core:
  - `google.golang.org/genproto/googleapis/rpc/status` (`spb.Status`)
  - `google.golang.org/grpc/codes`
  - `google.golang.org/protobuf/proto`, `protoadapt`, `types/known/anypb`
- Stdlib: `errors`, `fmt`.

**Integration role**
- Central bridge between wire-level gRPC status metadata and Go `error` semantics.
- Used by server/client internals to construct canonical RPC failures, preserve structured detail payloads, and compare status errors deterministically.
- `NewWithProto` specifically integrates transport headers (`grpc-status`, `grpc-message`, `grpc-status-details-bin`) and guards mismatch by converting to `Internal`.

**Risks / edge cases**
- `RawStatusProto` exposes internal mutable pointer; external mutation can violate immutability assumptions.
- `Details()` returns `[]any` mixing decoded protos and `error` objects; callers must type-check each entry.
- Header mismatch in `NewWithProto` intentionally overwrites status with `Internal`, which can mask original code but protects consistency.
- `WithDetails` only accepts `MessageV1`; interoperability relies on `protoadapt` wrappers and global type registry behavior in `Any` decoding.

**Study notes**
- Pay attention to clone-vs-raw access patterns (`Proto()` vs `RawStatusProto()`), as this governs mutation safety.
- The long `Details()` comment is key for protobuf API compatibility reasoning; it explains why V1/V2 adaptation is explicit.
- `Error.Is` compares full proto equality (code/message/details), not just code.

