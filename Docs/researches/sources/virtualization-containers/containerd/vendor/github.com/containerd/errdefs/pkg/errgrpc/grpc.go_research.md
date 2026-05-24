# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/errdefs/pkg/errgrpc/grpc.go

Source group: `group-028760-0f75e6be3cc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/containerd/errdefs/pkg/errgrpc/grpc.go`

### Purpose
Bridges containerd-native error classes (`errdefs`) and gRPC status errors in both directions:
- `ToGRPC`: convert local errors into `google.golang.org/grpc/status` with canonical `codes.Code`, preserving extra structure via gRPC details.
- `ToNative`: reconstruct native/classified errors from gRPC errors, including wrapped/joined/detail-attached sub-errors when possible.

### Important symbols and behavior
- `ToGRPC(err error) error`
  - No-op for `nil` and already-gRPC errors.
  - Uses `statusFromError` for class-to-code mapping.
  - Adds serialized error structure via `errorDetails`.
- `statusFromError(err error) *status.Status`
  - Central mapping from `errdefs.Resolve(err)` (plus `context.Canceled`/`DeadlineExceeded`) to gRPC codes.
- `errorDetails(err, firstIncluded)`
  - Recursively walks `Unwrap() error` and `Unwrap() []error`.
  - Preserves composition semantics using optional interfaces:
    - `WrapError(error) error`
    - `JoinErrors(...error) error`
    - `CollapseError()`
  - Encodes detail objects when protobuf/typeurl compatible.
- `toProtoMessage(err error)`
  - Encodes as:
    1. existing proto v1 message,
    2. proto v2 adapted to v1,
    3. pointer errors marshaled into `Any` via `typeurl`.
- `ToNative(err error) error`
  - Parses gRPC code/message to choose base class (`cls`), then rebases message (`rebaseMessage`) to avoid duplicated suffixes.
  - Replays gRPC detail entries (including nested `spb.Status`) to rebuild wrapped/joined/collapsed structures.
- `rebaseMessage(cls, desc string) string`
  - Removes trailing `": <class message>"` duplication after round-trip conversions.

### Dependencies
- gRPC/protobuf stack: `status`, `codes`, `spb.Status`, `anypb`, `proto`, `protoadapt`.
- containerd error ecosystem: `errdefs`, internal `cause` and `types` packages.
- `github.com/containerd/typeurl/v2` for generic Any-like marshaling/unmarshaling of custom error pointer types.

### Integration role
This file is the translation boundary between:
- containerd-internal error contracts (`errdefs`, rich wrapper/join semantics),
- wire-level gRPC error transport (status code + details).
It enables consistent `errors.Is`-style classification across process/network boundaries and attempts to preserve error topology, not only message text.

### Risks / limitations
- `codes.FailedPrecondition` disambiguation into `ErrConflict` / `ErrNotModified` relies on string suffix checks; fragile and noted by TODO.
- Detail decoding can produce synthetic errors like “non-error detail” or unmarshal failures, which may leak transport/serialization noise into final joined error.
- Only pointer error values are typeurl-marshaled in `toProtoMessage`; value-type errors may lose structure.
- Reconstruction fidelity depends on custom interfaces being implemented on error types; otherwise it degrades to join/append behavior.
- `errors.Join` ordering/semantics can affect caller expectations for formatting and matching in edge cases.

### Study notes
- Treat this as a bidirectional codec with partial-loss behavior: class mapping is strong, structure preservation is best-effort.
- For debugging cross-service failures, inspect gRPC details first; many reconstruction outcomes are driven by detail payload type and order.
- If extending error types in this codebase, implementing `WrapError`/`JoinErrors`/`CollapseError` and protobuf/typeurl compatibility materially improves round-trip fidelity.

