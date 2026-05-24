# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/forwarder/frontend.go

Source group: `group-033590-6316e22f936a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/forwarder/forward.go`

**Purpose**
- Implements the gateway-side adapter (`BridgeClient`) that exposes BuildKit frontend bridge capabilities through `frontend/gateway/client` interfaces.
- Translates solve requests/results between gateway client types and solver/frontend internals.
- Manages lifecycle of solver refs, worker refs, mounted snapshots, and transient containers used by gateway frontends.

**Important Symbols / Configuration**
- `LLBBridgeToGatewayClient(...)`: constructor wiring bridge, executor, session manager, workers, inputs, options.
- `BridgeClient` fields:
  - `FrontendLLBBridge`: embedded backend bridge.
  - `opts`, `inputs`, `sid`, `sm`, `workers`: runtime build context.
  - `workerRefByID`: cache of `resultID -> *worker.WorkerRef` for later mount/container use.
  - `mounts`: memoized `resultProxy.ID() -> snapshot.Mounter`.
- `Solve(...)`: delegates to bridge solve, rejects attestations with `ContentFunc`, converts results into gateway `client.Reference` (`ref`).
- `wrapSolveError(...)`: enriches errors with solve subject/input/mount IDs using BuildKit errdefs.
- `NewContainer(...)`: materializes container mounts from either `Ref` or `ResultID`, then creates runtime container via `container.NewContainer`.
- `ref` type:
  - Wraps `solver.ResultProxy` and session group.
  - Provides `ToState`, `Evaluate`, `ReadFile`, `ReadDir`, `StatFile`.
  - Lazily mounts immutable refs (`getMounter`/`getMount`) and reuses mounters until `discard`.

**Dependencies**
- Core BuildKit packages: `frontend`, `gateway/client`, `solver`, `worker`, `snapshot`, `session`, `executor`.
- File operations via `cache/util`.
- Error plumbing via `solver/errdefs` and `llbsolver/errdefs`.
- Concurrency via `sync` and `errgroup`.
- Attestation/capability metadata via gateway and LLB protobuf caps.

**Integration Role**
- This is the key bridge layer enabling gateway frontend build functions to:
  - trigger solves,
  - inspect outputs as files/directories,
  - start execution containers with mounted solve results,
  - return results back into frontend solver format.
- Works with `frontend.go`’s `GatewayForwarder.Solve`, which creates/discards this client per solve invocation.

**Risks / Edge Cases**
- Concurrency safety appears uneven:
  - `c.ctrs` append in `NewContainer` is not mutex-protected.
  - `workerRefByID` reads in `NewContainer` and writes in `registerResultIDs` are not consistently synchronized.
- `getMounter` holds `mountsMu` while potentially expensive `Result()`/`Mount()` calls run; this can serialize and stall concurrent reads.
- Goroutine loop capture in `NewContainer` (`for i, m := range req.Mounts { eg.Go(func()...) }`) depends on Go version semantics; on older toolchains this can misbind `i/m`.
- Attestation callbacks (`ContentFunc`) are explicitly blocked across this forwarding boundary.

**Study Notes**
- Follow resource teardown path: `GatewayForwarder.Solve` defer -> `BridgeClient.discard` -> container release, mount unmount, worker/result proxy release.
- Error-context enrichment (`wrapSolveError`) is important for UX/debuggability when gateway operations fail.
- `ref.acquireResultProxy()` split/clone behavior is central to safe result forwarding when results are consumed multiple times.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/frontend/gateway/forwarder/frontend.go`

**Purpose**
- Defines `GatewayForwarder`, a `frontend.Frontend` implementation that runs a gateway `client.BuildFunc` atop BuildKit’s `FrontendLLBBridge`.

**Important Symbols / Configuration**
- `NewGatewayForwarder(w, f)`: injects worker info and frontend build callback.
- `GatewayForwarder.Solve(...)`:
  - builds `BridgeClient` via `LLBBridgeToGatewayClient`,
  - defers `c.discard(retErr)` for cleanup on both success/failure,
  - executes the provided build function,
  - converts gateway result back to `*frontend.Result` with `c.toFrontendResult`.

**Dependencies**
- Uses BuildKit frontend abstraction (`frontend.Frontend`), executor/session plumbing, and worker/pb definitions.
- Delegates almost all heavy logic to `forward.go` (`BridgeClient`).

**Integration Role**
- Thin orchestration entrypoint connecting BuildKit solver’s frontend invocation to gateway-style build logic.
- Enforces per-solve lifecycle boundaries and deterministic cleanup.

**Risks / Edge Cases**
- Correctness depends heavily on `BridgeClient.discard`; any missed release in `forward.go` can leak mounts/refs across solves.
- No additional policy checks here; all validation/error decoration delegated to lower layer.

**Study Notes**
- Treat this file as lifecycle shell; detailed behavior is in `forward.go`.
- The `defer` with named return values (`retErr`) is the key pattern ensuring cleanup sees final solve error state.

