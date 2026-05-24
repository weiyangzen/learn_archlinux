# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/gateway.go

Source group: `group-033587-95b0dd053df3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/gateway.go`

- **Purpose**
  - Implements BuildKit’s gateway frontend runtime: resolves the frontend image/source, starts the frontend process (`/run` or image entrypoint), exposes an in-memory gRPC bridge, and translates frontend RPCs into BuildKit solver/container/cache operations.

- **Important symbols and configuration**
  - `NewGatewayFrontend(workers, allowedRepositories)` and `checkSourceIsAllowed(source)`: normalize/trim repository names and enforce an optional allowlist.
  - `(*gatewayFrontend).Solve(...)`: main orchestration path.
  - Source resolution paths:
    - Preferred: `dockerui.NamedContext(...).Load(...)`.
    - Fallback: `sourceresolver.ImageMetaResolver.ResolveImageConfig(...)` + `llb.Image(...)`.
  - Frontend container env/config wiring:
    - `BUILDKIT_FRONTEND_OPT_*`, `BUILDKIT_SESSION_ID`, `BUILDKIT_WORKERS`, `BUILDKIT_EXPORTEDPRODUCT`.
    - Label-driven behavior: `moby.buildkit.frontend.network.none`, `moby.buildkit.frontend.caps`.
    - Requested caps from `opts["frontend.caps"]`; validation rejects unsupported caps (`codes.Unimplemented`).
  - `metadataMount(def)`: mounts serialized frontend definition at `/run/config/buildkit/metadata`.
  - `llbBridgeForwarder`: core gRPC server implementation for gateway RPC surface (solve, refs, fs reads, containers, process exec, warnings, return path).

- **Dependencies**
  - Heavy BuildKit internals: `frontend`, `solver`, `worker`, `cache`, `snapshot`, `executor`, `session`, `dockerui`, `sourceresolver`, `gwclient`, gateway `pb`.
  - Transport/runtime: `grpc`, `http2`, `errgroup`, `context`, `sync`, low-level `syscall/signal`.
  - OCI/image/reference types: Docker/OCI image specs, `distribution/reference`, `opencontainers/go-digest`.

- **Integration role**
  - This file is the adapter between frontend containers and the daemon core.
  - It owns ref ID registration/cloning, compatibility behavior for old/new gateway result formats, and conversion between protobuf requests and BuildKit-native types.
  - It also owns lifecycle cleanup (`Discard`) for refs, mounts, worker refs, and ephemeral containers.

- **Risks / sharp edges**
  - `readonly` rootfs is still `false` by default in gateway frontend execution (`TODO`), increasing mutation surface.
  - Allowlist matching is exact on normalized tagless repo name; no pattern support.
  - `ExecProcess` is concurrency-heavy; correctness depends on lock discipline and ordering (`startedSent` gate prevents exit-before-start race).
  - Resource leaks are possible if abnormal paths bypass cleanup, though `Discard`, deferred releases, and context cancellation mitigate most.
  - Capability handling includes digest-based legacy exceptions (`addCapsForKnownFrontends`), which is brittle to image drift.

- **Study notes**
  - Read alongside gateway protobuf definitions (`frontend/gateway/pb`) to map RPC contracts to implementations.
  - Follow call chain into `container.NewContainer`, `gwclient.Process`, and `solver.SplitResultProxy` for lifecycle semantics.
  - For compatibility behavior, focus on `Solve`, `Return`, `cloneRef`, and `wrapSolveError` to understand ref ownership and error subject propagation.

