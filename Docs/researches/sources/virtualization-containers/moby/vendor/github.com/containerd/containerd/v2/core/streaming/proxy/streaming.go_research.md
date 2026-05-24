# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/streaming/proxy/streaming.go

Source group: `group-033164-a2424d4dfb07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/streaming/proxy/streaming.go`

**Purpose**
- Implements a client-side adapter/proxy for containerd streaming that normalizes multiple client transport types (gRPC, TTRPC, or already-abstracted creator) into a `streaming.StreamCreator`.
- Performs stream initialization handshake (`StreamInit{ID}` + ack receive) before exposing a usable `streaming.Stream`.

**Important symbols / behavior**
- `NewStreamCreator(client any) streaming.StreamCreator`:
  - Type-switch adapter entrypoint.
  - Accepts:
    - `streamingapi.StreamingClient` (gRPC typed client)
    - `grpc.ClientConnInterface` (raw gRPC conn, wrapped via generated client)
    - `streamingapi.TTRPCStreamingClient`
    - `*ttrpc.Client` (wrapped via generated TTRPC client)
    - `streaming.StreamCreator` (pass-through)
  - `default` branch panics with `ErrNotImplemented`-wrapped error for unsupported types.
- `convertClient`:
  - Wraps `streamingapi.StreamingClient` to satisfy `TTRPCStreamingClient`-style `Stream(ctx)` signature, unifying downstream logic.
- `streamCreator.Create(ctx, id)`:
  - Opens stream via `client.Stream(ctx)`.
  - Marshals `streamingapi.StreamInit{ID:id}` using `typeurl.MarshalAny`.
  - Sends init message and waits for one `Recv()` ack before returning stream.
  - Converts non-EOF gRPC-style errors using `errgrpc.ToNative`.
- `clientStream`:
  - Implements `streaming.Stream` over `TTRPCStreaming_StreamClient`.
  - `Send`/`Recv` marshal and normalize errors (non-EOF to native).
  - `Close` delegates to `CloseSend()`.

**Dependencies**
- Containerd APIs:
  - `api/services/streaming/v1` for generated clients and `StreamInit`.
  - `core/streaming` interface types.
- Transport/runtime:
  - `google.golang.org/grpc`
  - `github.com/containerd/ttrpc`
- Error/type utilities:
  - `errdefs`, `errgrpc`, `typeurl/v2`
- Standard library: `context`, `errors`, `fmt`, `io`.

**Integration role**
- Sits at boundary between higher-level streaming consumers and transport-specific generated clients.
- Enables callers to pass heterogeneous client handles while keeping one `streaming.StreamCreator` workflow.
- Ensures initialization protocol is consistently executed regardless of underlying transport.

**Risks / edge cases**
- Unsupported client types trigger **panic** (not returned error), so caller-side type hygiene is required.
- Handshake strictly expects server ack after init; server/protocol mismatch fails early in `Create`.
- EOF is intentionally preserved; other transport errors are remapped, which may hide original gRPC wrappers but improves uniform error handling.

**Study notes**
- This file is primarily an adapter + handshake gate, not stream business logic.
- Key mental model: “normalize client type -> open stream -> init+ack -> expose thin send/recv wrapper with native errors.”

