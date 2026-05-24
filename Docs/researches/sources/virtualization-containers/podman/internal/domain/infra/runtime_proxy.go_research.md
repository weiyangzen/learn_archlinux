# Research: sources/virtualization-containers/podman/internal/domain/infra/runtime_proxy.go

Source group: `group-034635-21801888a180`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/internal/domain/infra/runtime_abi.go`

**Purpose**
- Factory for `internal` testing engine creation, selecting backend by `PodmanConfig.EngineMode`.
- Supports local ABI runtime and tunnel/remote runtime paths behind one constructor: `NewTestingEngine`.

**Important Symbols / Configuration**
- `NewTestingEngine(facts *entities.PodmanConfig) (ientities.TestingEngine, error)`.
- Switch on `facts.EngineMode`:
  - `entities.ABIMode` -> `NewLibpodTestingRuntime(facts.FlagSet, facts)`.
  - `entities.TunnelMode` -> creates client context via `bindings.NewConnectionWithOptions(...)`.
- Tunnel connection options sourced from config fields:
  - `URI`, `Identity`, `TLSCertFile`, `TLSKeyFile`, `TLSCAFile`, `MachineMode`.
- Unsupported mode returns formatted error: `"runtime mode '%v' is not supported"`.

**Dependencies**
- Internal interface: `internal/domain/entities.TestingEngine`.
- ABI path hook: local function `NewLibpodTestingRuntime`.
- Tunnel path: `internal/domain/infra/tunnel.TestingEngine`.
- Remote connection setup: `pkg/bindings`.

**Integration Role**
- Central mode-dispatch point for test-specific engine instantiation in non-remote Linux/FreeBSD builds.
- Bridges top-level Podman config into either local libpod runtime or remote API client context.

**Risks / Edge Cases**
- No nil guard for `facts`; caller must provide valid config pointer.
- Tunnel path returns engine even if `err != nil` (engine has `ClientCtx` potentially nil/invalid); callers must check error.
- Mode extensibility requires updating this switch; unknown modes hard-fail.

**Study Notes**
- Build tag `!remote && (linux || freebsd)` means this path is excluded from remote-only builds and other OSes.
- This file defines policy (mode routing), not backend construction internals.

---

## `sources/virtualization-containers/podman/internal/domain/infra/runtime_proxy.go`

**Purpose**
- Implements ABI-side construction helper used by `NewTestingEngine`: `NewLibpodTestingRuntime`.

**Important Symbols / Configuration**
- `NewLibpodTestingRuntime(flags *pflag.FlagSet, opts *entities.PodmanConfig)`.
- Runtime creation: `infra.GetRuntime(context.Background(), flags, opts)`.
- Storage initialization: `storage.GetStore(r.StorageConfig())`.
- Returns `&abi.TestingEngine{Libpod: r, Store: store}`.

**Dependencies**
- `pkg/domain/infra.GetRuntime` for libpod runtime acquisition.
- `go.podman.io/storage` for storage store object from runtime storage config.
- ABI testing engine implementation: `internal/domain/infra/abi.TestingEngine`.

**Integration Role**
- Adapts generic runtime+storage objects into the internal `TestingEngine` interface implementation for ABI mode.
- Serves as the concrete constructor behind the ABIMode branch in `runtime_abi.go`.

**Risks / Edge Cases**
- Uses `context.Background()` directly; no caller-controlled cancellation/deadline.
- Relies on runtime’s `StorageConfig()` being valid for `storage.GetStore`.
- Error propagation is clean and immediate (returns nil engine on failures).

**Study Notes**
- Despite filename `runtime_proxy.go`, this is more a composition/adapter factory than a proxy.
- Clear separation: routing logic lives in `runtime_abi.go`; concrete ABI wiring lives here.

