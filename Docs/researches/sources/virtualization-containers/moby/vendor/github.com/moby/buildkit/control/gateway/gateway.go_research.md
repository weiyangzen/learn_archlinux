# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/control/gateway/gateway.go

Source group: `group-033556-7adfac5d6aa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/control/gateway/gateway.go`

**Purpose**
- Implements a gRPC-facing forwarding layer (`GatewayForwarder`) for BuildKit gateway (`LLBBridge`) calls.
- Routes each incoming RPC to the correct per-build backend (`gateway.LLBBridgeForwarder`) using build ID from request context.

**Important symbols / configuration**
- `type GatewayForwarder`: holds `registrar *registrar.Registrar[string, gateway.LLBBridgeForwarder]`.
- `NewGatewayForwarder()`: initializes generic registrar keyed by build ID (`string`).
- `Register(server *grpc.Server)`: binds this struct as `gwapi.LLBBridgeServer`.
- `RegisterBuild(ctx, id, bridge)` / `UnregisterBuild(ctx, id)`: lifecycle hooks to add/remove per-build forwarders.
- `lookupForwarder(ctx)`: central dispatch logic:
  - extracts build ID via `buildid.FromIncomingContext(ctx)`;
  - errors if missing build ID;
  - resolves forwarder from registrar;
  - maps `context.Canceled` to `errdefs.NewUnknownJobError(bid)`.

**Dependencies**
- BuildKit internals:  
  - `client/buildid` (context metadata extraction)  
  - `frontend/gateway` and `frontend/gateway/pb` (forwarder interface + protobuf service)  
  - `solver/errdefs` (typed job error)
  - `util/registrar` (thread-safe registration/lookup primitive)
- External:
  - `google.golang.org/grpc`
  - `github.com/pkg/errors` (wrapping/stack behavior)

**Integration role**
- Acts as a multiplexer between one shared gRPC service endpoint and many build-scoped bridge implementations.
- Every RPC method (`Solve`, `ReadFile`, `ExecProcess`, container/file ops, etc.) follows the same pattern: resolve forwarder, wrap lookup error with method context, delegate unchanged request/stream.

**Risks / edge cases**
- Strong dependency on build ID propagation in incoming context; missing metadata fails all RPCs.
- Forwarder lookup can fail during build teardown races (`UnregisterBuild` vs in-flight RPCs).
- Only `context.Canceled` is translated to `UnknownJobError`; other registrar failures pass through directly (may expose less normalized error surface).
- Large amount of repetitive wrappers: easy to drift if protobuf service adds new methods and this forwarder is not updated.

**Study notes**
- This file is mostly transport/routing glue, not business logic.
- The key behavior to understand is in `lookupForwarder` and registrar semantics; method bodies are intentionally thin pass-throughs.
- For debugging request misrouting, inspect build ID metadata injection and registrar registration lifecycle first.

