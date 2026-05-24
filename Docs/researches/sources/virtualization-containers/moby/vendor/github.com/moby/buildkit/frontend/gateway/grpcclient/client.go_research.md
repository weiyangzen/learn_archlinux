# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/grpcclient/client.go

Source group: `group-033591-42943abeb121`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/grpcclient/client.go`

### Purpose
Implements BuildKit frontend gateway client transport over gRPC (carried on stdio), exposing `client.Client` + `Run` semantics to frontend code. It is the core adapter between frontend build logic and buildkitd RPCs: solve, refs/filesystem access, source metadata resolution, container exec, and result return.

### Important symbols and configuration
- `GrpcClient`, `grpcClient`: main client API and implementation.
- `New`, `current`, `RunFromEnvironment`: construct client from env and ping capabilities.
- `Run`: executes frontend `BuildFunc`, converts `client.Result` into `pb.ReturnRequest`, handles old/new wire formats and error marshaling.
- `Solve`: sends `pb.SolveRequest`, enforces LLB caps, decodes result refs/attestations, supports evaluate fallback.
- Source resolution:
  - `ResolveSourceMetadata`
  - `ResolveImageConfig`
  - `resolveImageConfigViaSourceMetadata`
  - `toPBHTTPChecksumAlgo`, `imgResponseFromPB`
- Container exec path:
  - `NewContainer`, `container.Start`, `containerProcess`
  - `messageForwarder` / `procMessageForwarder` (single shared ExecProcess stream + per-process pub/sub)
- Reference API:
  - `reference` (`ToState`, `Evaluate`, `ReadFile`, `ReadDir`, `StatFile`)
- Transport bootstrapping:
  - `grpcClientConn`, `stdioConn`, custom `net.Conn` wrapper.
- Env/config inputs:
  - `BUILDKIT_FRONTEND_OPT_*` via `opts()`
  - `BUILDKIT_SESSION_ID`
  - `BUILDKIT_WORKERS` (JSON)
  - `BUILDKIT_EXPORTEDPRODUCT`

### Dependencies
- BuildKit internal APIs: gateway `pb`, solver `opspb`, `client`, `llb`, `sourceresolver`, `apicaps`.
- gRPC stack with interceptors: `grpc`, `codes`, `status`, custom `grpcerrors`.
- OCI/distribution types: `ocispecs`, `go-digest`, `distribution/reference`.
- Concurrency/streaming helpers: `errgroup`, `sync`, `io`.

### Integration role
- Sits at frontend/runtime boundary: frontend calls this client; it speaks protobuf RPCs to LLB bridge.
- Performs capability negotiation/fallback (`defaultCaps`, `defaultLLBCaps`, `Supports(...)` guards) for backward compatibility with older daemons.
- Multiplexes interactive container process I/O/signals/resize events over one gRPC stream.
- Preserves request-to-ref linkage (`requests` map) so legacy inline-return export can finalize from a returned reference.

### Risks and edge cases
- Heavy compatibility branching around caps and deprecated ref formats increases regression risk.
- `messageForwarder` lifecycle is subtle: stream startup, pid registration, and deregistration ordering matter; mistakes can drop messages.
- `container.Start` has intentionally detached stdin-copy goroutine; misuse of long-lived stdin can leave background copy until close.
- `grpcClientConn` uses insecure creds (acceptable for stdio pipe model, not network transport).
- `startErr`/startup state handling in `messageForwarder.Start` is concurrency-sensitive and should be treated carefully in future edits.

### Study notes
- Read in this order for comprehension: `Run` -> `Solve` -> `reference` methods -> `NewContainer/Start` -> `messageForwarder`.
- Capability checks are the key invariant; every new feature path should be gated consistently.
- For debugging exec behavior, `debugMessage` log strings map directly to stream event types and are the quickest trace anchor.

