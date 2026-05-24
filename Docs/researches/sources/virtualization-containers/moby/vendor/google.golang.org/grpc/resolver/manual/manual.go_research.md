# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/resolver/manual/manual.go

Source group: `group-034471-338b5d2052fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/resolver/manual/manual.go`

**Purpose**
- Implements a gRPC **manual resolver** used mainly for tests and controlled environments where caller code pushes resolved addresses/state directly into a `resolver.ClientConn`.
- Combines builder + resolver in one struct (`Resolver`), returning itself from `Build`.

**Important symbols / configuration**
- `NewBuilderWithScheme(scheme string) *Resolver`
  - Factory with no-op default callbacks and configurable resolver scheme.
  - Important warning in comment: one resolver instance must be bound to a single `grpc.ClientConn`.
- `type Resolver struct`
  - Callback hooks:
    - `BuildCallback`
    - `UpdateStateCallback`
    - `ResolveNowCallback`
    - `CloseCallback`
  - Runtime fields:
    - `scheme string`
    - `mu sync.Mutex` (guards shared state)
    - `cc resolver.ClientConn` (set on `Build`)
    - `lastSeenState *resolver.State` (persists latest state for restart/idleness recovery)
- `InitialState(s resolver.State)`
  - Seeds `lastSeenState` before dialing/build.
- `Build(...)`
  - Stores `cc`, runs `BuildCallback`, replays `lastSeenState` into `cc.UpdateState` if available, and asynchronously reports result via `UpdateStateCallback`.
- `UpdateState(s resolver.State)`
  - Always updates `lastSeenState`; if built, forwards to `cc.UpdateState` and reports error synchronously via callback.
- `CC() resolver.ClientConn`
  - Returns current `cc`, panics if `Build` not called.

**Dependencies**
- Standard library: `sync` (mutex for concurrency safety).
- gRPC package: `google.golang.org/grpc/resolver` (`Target`, `ClientConn`, `BuildOptions`, `State`, etc.).

**Integration role**
- Vendored utility in Moby’s dependency tree; likely used by gRPC-using tests or components that need deterministic name-resolution behavior.
- Supports channel restart/idleness by caching and replaying `lastSeenState`, reducing caller burden after reconnect/rebuild events.

**Risks / edge cases**
- **Single-ClientConn constraint**: reusing one `Resolver` across multiple channels can cause state corruption/races (“bad things will happen” per comment).
- `InitialState` is not mutex-protected; if called concurrently with `Build`/`UpdateState`, potential data race in strict concurrent usage patterns.
- `CC()` hard-panics if called before `Build`.
- Callback behavior differs:
  - `Build` path invokes `UpdateStateCallback` in a goroutine.
  - `UpdateState` path invokes it inline.
  - This can produce ordering/timing differences in consumers.
- Callback fields must not be nil and should not be mutated after build; API relies on caller discipline.

**Study notes**
- This file is a minimal adapter around `resolver.ClientConn.UpdateState`, designed for explicit control rather than dynamic DNS/service discovery.
- Key design choice: storing `lastSeenState` makes resolver resilient to channel lifecycle events.
- When reading related code, look for tests/components setting callbacks to assert resolution lifecycle events.

