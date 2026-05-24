# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/status/status.go

Source group: `group-029242-965036b0ee9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/status/status.go`

### Purpose
Implements gRPC internal status/error model around `google.rpc.Status` (`spb.Status`), enforcing core invariants:
- non-`nil` error must not have `codes.OK`
- `codes.OK` must map to `nil` error

It provides construction, conversion, serialization-safe cloning, detail attachment/extraction, equality, and control-plane code restriction checks.

### Important symbols / behavior
- `type Status struct { s *spb.Status }`: immutable wrapper over protobuf status.
- Constructors:
  - `New`, `Newf`, `FromProto`
  - `NewWithProto(code, message, statusProto []string)`: internal path parsing `grpc-status-details-bin`; validates code consistency with `grpc-status`.
- Error helpers:
  - `Err`, `Errorf` create Go `error` from status.
  - `(*Status).Err()` returns `nil` if code is `OK`, otherwise `*Error`.
- Accessors:
  - `Code()`, `Message()`, `Proto()` (clone), `String()`.
- Details APIs:
  - `WithDetails(...protoadapt.MessageV1)` appends protobuf `Any` details; rejects `OK`.
  - `Details() []any` decodes `Any`; returns decode errors inline; uses `protoadapt.MessageV1Of` to preserve caller-visible message type compatibility.
- `type Error` implements:
  - `error`
  - `GRPCStatus() *Status` (grpc status extraction contract)
  - `Is(target error)` via `proto.Equal` on underlying status proto.
- Policy/utilities:
  - `IsRestrictedControlPlaneCode(*Status)` checks A54-restricted codes.
  - `RawStatusProto(*Status)` exposes internal proto without cloning (for gRPC internals).

### Dependencies
- Protobuf/gRPC core:
  - `google.golang.org/genproto/googleapis/rpc/status`
  - `google.golang.org/grpc/codes`
  - `google.golang.org/protobuf/proto`
  - `google.golang.org/protobuf/types/known/anypb`
  - `google.golang.org/protobuf/protoadapt`
- Standard: `errors`, `fmt`

### Integration role in containerd vendored tree
This is vendored gRPC internals used by components relying on gRPC transport/status semantics. It is the canonical boundary between wire-level status headers/protos and Go `error` handling, including rich detail payloads.

### Risks / edge cases
- `NewWithProto` silently drops details if header missing/malformed/multiple entries; mismatch between headers is converted to `codes.Internal`.
- `Details()` returns mixed slice (`proto message` or `error`), so callers must type-check robustly.
- `RawStatusProto` bypasses immutability expectations if mutated by consumers.
- Equality (`Error.Is`) is strict proto equality (code/message/details), not code-only.

### Study notes
- `Proto()` and `FromProto()` use cloning to preserve immutability contract.
- `protoadapt` bridging is key for V1/V2 protobuf API compatibility across older/newer generated types.
- `IsRestrictedControlPlaneCode` encodes gRFC A54 constraints in one place; useful for control-plane validation logic.

