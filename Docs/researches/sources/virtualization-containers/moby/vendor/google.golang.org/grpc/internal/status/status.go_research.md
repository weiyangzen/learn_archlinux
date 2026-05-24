# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/status/status.go

Source group: `group-034459-63d27856b06c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/status/status.go`

### Purpose
Implements gRPC internal status/error handling around `google.rpc.Status` with strict invariants:
- non-`nil` error must not carry `codes.OK`
- `codes.OK` must map to `nil` error

It provides creation, conversion, wire-detail parsing, detail attachment/extraction, and error interoperability.

### Important Symbols / Behavior
- `type Status { s *spb.Status }`: immutable wrapper (by convention; cloning used on exposure).
- `New`, `Newf`, `Err`, `Errorf`: constructors/helpers.
- `FromProto`, `Proto`: clone protobuf in/out to avoid aliasing.
- `NewWithProto(code, message, statusProto []string)`: internal wire-path constructor using `grpc-status-details-bin`; if header mismatch with `grpc-status`, returns `codes.Internal` with diagnostic message.
- `WithDetails(details ...protoadapt.MessageV1)`: appends `Any` details; rejects `OK` status.
- `Details() []any`: decodes `Any`; returns decode errors inline in result slice.
- `type Error`: concrete `error` carrying `*Status`, with `GRPCStatus()` for extraction.
- `(*Error).Is(target error)`: equality via `proto.Equal`.
- `IsRestrictedControlPlaneCode`: checks A54-restricted codes.
- `RawStatusProto`: returns internal pointer (explicitly for gRPC internals).

### Dependencies
- `google.golang.org/genproto/googleapis/rpc/status` (`spb.Status`)
- `google.golang.org/grpc/codes`
- `google.golang.org/protobuf/proto`
- `google.golang.org/protobuf/protoadapt`
- `google.golang.org/protobuf/types/known/anypb`
- stdlib: `errors`, `fmt`

### Integration Role
This is core glue between:
- user-facing gRPC errors and status codes
- wire headers (`grpc-status`, `grpc-message`, `grpc-status-details-bin`)
- protobuf detail payloads (`Any`) and Go error semantics (`error`, `errors.Is`)

In vendored Moby context, it underpins RPC error fidelity for components using this gRPC stack.

### Risks / Edge Cases
- `RawStatusProto` breaks immutability if caller mutates returned proto.
- `Details()` returns heterogeneous `[]any` containing either decoded messages or `error`; callers must type-check carefully.
- `NewWithProto` mismatch path embeds full parsed status in message; may expose extra diagnostic content.
- `(*Error).Is` comment says “code and message,” but implementation compares full proto (includes details), which may surprise callers.
- V1/V2 protobuf adapter behavior is subtle; wrong message API expectations can cause type surprises.

### Study Notes
- Read this together with public `grpc/status` package to understand internal vs exported API boundaries.
- Focus on proto v1/v2 bridging (`protoadapt.MessageV1Of` / `MessageV2Of`) since this file intentionally preserves legacy type behavior.
- A54-restricted control-plane codes are enforced by helper only; enforcement depends on callers using it.

