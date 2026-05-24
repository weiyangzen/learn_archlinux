# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/status/status.go

Source group: `group-028196-c08281afb43c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/status/status.go`

**Purpose**
- Implements gRPC internal status/error model around `google.rpc.Status` (`spb.Status`), including creation, cloning, serialization boundary behavior, detail attachment/extraction, and `error` interoperability.
- Enforces core invariant: `codes.OK` maps to `nil` error; non-`OK` maps to non-`nil` error.

**Important symbols / configuration points**
- `type Status struct { s *spb.Status }`: immutable wrapper over protobuf status.
- `New`, `Newf`, `FromProto`, `Err`, `Errorf`: constructors/helpers.
- `NewWithProto(code, message, statusProto []string)`: gRPC-internal path to reconcile grpc headers with `grpc-status-details-bin`.
  - Uses details proto only if exactly one bin header and decoded status code matches header code.
  - On mismatch, emits `codes.Internal` with diagnostic message.
- `WithDetails(details ...protoadapt.MessageV1)`: appends protobuf Any details; rejects `codes.OK`.
- `Details() []any`: decodes Any payloads; preserves V1 type shape via `protoadapt.MessageV1Of`; decode failures are returned inline as `error` elements.
- `type Error struct { s *Status }`: concrete error carrying status; supports:
  - `Error()`, `GRPCStatus()`
  - `Is(target error)` via `proto.Equal` (code/message/details equality, not pointer identity).
- `IsRestrictedControlPlaneCode`: gRFC A54 policy helper.
- `RawStatusProto`: returns internal underlying proto pointer (no clone), for gRPC internals.

**Dependencies**
- Standard: `errors`, `fmt`.
- Protobuf/gRPC:
  - `google.golang.org/genproto/googleapis/rpc/status`
  - `google.golang.org/grpc/codes`
  - `google.golang.org/protobuf/proto`
  - `google.golang.org/protobuf/protoadapt`
  - `google.golang.org/protobuf/types/known/anypb`

**Integration role**
- Core bridge between RPC transport metadata (`grpc-status`, `grpc-message`, `grpc-status-details-bin`) and Go `error` semantics.
- Provides stable API for server handlers/client call paths to propagate machine-readable status details while preserving backward compatibility across protobuf V1/V2 message APIs.
- Used internally by gRPC stack and vendored here for container/virtualization tree dependency closure.

**Risks / edge cases**
- `NewWithProto` silently drops details for malformed/multiple status-detail headers; behavior is intentionally defensive.
- Header/detail code mismatch escalates to `codes.Internal`, which can hide original application code in failure diagnostics.
- `RawStatusProto` exposes mutable internal pointer; misuse can violate immutability expectations.
- `Details()` returns mixed `[]any` with possible `error` entries; callers must type-check each element.
- Equality via `proto.Equal` is strict over full proto content; semantically “same code/message” but different detail ordering/content won’t match.

**Study notes**
- Immutability is implemented by cloning at boundaries (`FromProto`, `Proto`) except `RawStatusProto`.
- The V1/V2 adaptation commentary in `Details()` is key to understanding why API accepts V1 yet remains compatible with modern protobuf runtime behavior.
- `IsRestrictedControlPlaneCode` encodes policy, not transport mechanics; useful for control-plane validation layers.

