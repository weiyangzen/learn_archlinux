# Research: sources/virtualization-containers/containerd/core/streaming/proxy/streaming.go

Source group: `group-028419-834ec500778f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/streaming/proxy/streaming.go`

### Purpose
Implements a transport-agnostic `streaming.StreamCreator` proxy for containerd’s streaming API, so callers can create bidirectional streams over either gRPC or TTRPC using one interface.

### Important symbols / configuration
- `NewStreamCreator(client any) streaming.StreamCreator`
  - Type-switch adapter/factory.
  - Accepts multiple client forms:
    - `streamingapi.StreamingClient`
    - `grpc.ClientConnInterface`
    - `streamingapi.TTRPCStreamingClient`
    - `*ttrpc.Client`
    - existing `streaming.StreamCreator`
  - Unsupported type causes `panic(...ErrNotImplemented)`.
- `convertClient`
  - Wraps `streamingapi.StreamingClient` and exposes `Stream(ctx)` matching TTRPC client method shape, bridging gRPC client to expected interface.
- `streamCreator.Create(ctx, id)`
  - Opens stream via `client.Stream(ctx)`.
  - Sends `StreamInit{ID:id}` as `typeurl.Any` protobuf payload.
  - Waits for one recv as init ACK before returning usable stream.
- `clientStream`
  - Adapts raw API stream to `streaming.Stream`.
  - `Send`/`Recv` convert gRPC-style errors to native (`errgrpc.ToNative`), except `io.EOF`.
  - `Close` uses `CloseSend()`.

### Dependencies
- Containerd APIs/interfaces:
  - `github.com/containerd/containerd/api/services/streaming/v1`
  - `github.com/containerd/containerd/v2/core/streaming`
- Error model:
  - `github.com/containerd/errdefs`
  - `github.com/containerd/errdefs/pkg/errgrpc`
- Transport stacks:
  - `google.golang.org/grpc`
  - `github.com/containerd/ttrpc`
- Message envelope:
  - `github.com/containerd/typeurl/v2`
- Standard libs: `context`, `errors`, `fmt`, `io`.

### Integration role
This file is the client-side compatibility layer between higher-level streaming consumers and concrete RPC transport implementations. It normalizes:
- client construction across gRPC/TTRPC variants,
- stream init handshake (`StreamInit` + ACK),
- error translation to containerd-native error semantics.

### Risks / edge cases
- `panic` on unsupported client types can crash process if caller input is unchecked.
- Handshake is strict: missing/failed ACK makes `Create` fail even if stream opened.
- `io.EOF` is intentionally preserved; other transport errors are converted, which can hide raw RPC details (good for uniformity, but less raw diagnostics).
- `Close()` only closes send direction (`CloseSend`), so full stream lifecycle behavior depends on server/transport semantics.

### Study notes
- Verify server-side counterpart for `StreamInit`/ACK contract to understand full protocol expectations.
- Track where `NewStreamCreator` is called to assess whether panic path is realistically reachable.
- Compare `streaming.Stream` interface expectations with `clientStream` behavior (especially close/half-close semantics).

