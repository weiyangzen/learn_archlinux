# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/errgrpc/grpc.go

Source group: `group-033214-e5534fbd29ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/errdefs/pkg/errgrpc/grpc.go`

**Purpose**
- Implements bidirectional translation between containerd `errdefs`-style errors and gRPC errors.
- Preserves as much error structure as possible across RPC boundaries, including wrapped/joined/custom error types via gRPC status details.

**Important symbols / behavior**
- `ToGRPC(err error) error`
  - No-op for `nil` or already-gRPC errors.
  - Uses `statusFromError` to map known classes to `codes.Code`.
  - Attaches serialized detail chain from `errorDetails(...)`.
- `statusFromError(err error) *status.Status`
  - Core class map: `errdefs.Resolve(err)` and context errors (`context.Canceled`, `context.DeadlineExceeded`) to gRPC codes.
- `errorDetails(err, firstIncluded)`
  - Recursively walks `Unwrap() error` and `Unwrap() []error`.
  - Preserves structure through optional interfaces:
    - `WrapError(error) error`
    - `JoinErrors(...error) error`
    - `CollapseError()`
  - Encodes eligible errors as protobuf/detail payloads.
- `toProtoMessage(err error)`
  - Encodes native proto errors directly; otherwise uses `typeurl.MarshalAny` for pointer error types.
- `ToNative(err error) error`
  - Decodes gRPC status back to `errdefs` class + message.
  - Rehydrates details, including nested `*spb.Status`, concrete `error`, and `typeurl.Any`.
  - Rebuilds composition with `WrapError`/`JoinErrors`/`CollapseError` semantics; falls back to `errors.Join`.
- `rebaseMessage(cls, desc string) string`
  - Removes duplicated class suffix (`": <class>"`) after round-trips.
- `ToGRPCf(...)`
  - Convenience wrapper for formatting + wrapping before `ToGRPC`.

**Dependencies**
- gRPC/protobuf stack: `google.golang.org/grpc/{codes,status}`, `genproto/googleapis/rpc/status`, `proto`, `protoadapt`, `anypb`.
- containerd internals:
  - `github.com/containerd/errdefs`
  - `pkg/internal/cause` (unexpected HTTP status parsing)
  - `pkg/internal/types` (`CollapsedError`)
- `github.com/containerd/typeurl/v2` for dynamic Any marshaling/unmarshaling.

**Integration role**
- Sits on the RPC boundary for containerd-style components vendored in Moby.
- Ensures semantic error class continuity between server and client while retaining rich error topology, not just flat code/message.

**Risks / edge cases**
- `FailedPrecondition` disambiguation (`Conflict` vs `NotModified`) relies on message suffix matching; noted in-code as insufficient.
- Detail decoding may produce synthetic errors (`non-error detail`, unmarshal failures), potentially noisy and semantically weaker.
- Custom detail preservation depends on pointer receiver + marshalability (`typeurl.MarshalAny` path).
- Unknown/non-mapped errors collapse to `codes.Unknown` / `errdefs.ErrUnknown`, reducing specificity.
- Ordering-sensitive reconstruction (`WrapError`, `JoinErrors`) could diverge if producers emit unexpected detail ordering.

**Study notes**
- This file defines a contract-by-convention through interfaces (`WrapError`, `JoinErrors`, `CollapseError`) rather than strict types.
- Error round-trip fidelity is a major design goal: comments explicitly target parity for `Error()`, `errors.Is/As`, and formatting.
- Good candidate to cross-read with:
  - `errdefs.Resolve` implementation
  - internal `cause` and `types.CollapsedError`
  - call sites adding/consuming gRPC details to validate ordering assumptions.

