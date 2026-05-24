# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/wasm-disabled.go

Source group: `group-028776-3744b192190f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/adaptation.go`
- **Purpose:** Core NRI runtime adapter: discovers/starts/stops plugins, relays CRI lifecycle events, runs sync/update callbacks, and manages plugin registration order.
- **Important symbols/configuration:** `Adaptation` struct; `Option` pattern (`WithPluginPath`, `WithSocketPath`, `WithBuiltinPlugins`, `WithDefaultValidator`, `WithMetrics`, `WithDeprecationRecorder`); defaults (`/opt/nri/plugins`, `/etc/nri/conf.d`, NRI socket path); `New`, `Start`, `Stop`; `BlockPluginSync`.
- **Dependencies:** NRI `api`, builtin plugin loader, default validator plugin, `ttrpc`, protobuf clone, unix socket/listener and filesystem APIs.
- **Integration role:** Primary bridge between container runtime and NRI plugin ecosystem; runtime injects `SyncFn` and `UpdateFn`; adapter calls plugin RPCs for pod/container operations and merges responses.
- **Risks:** Coarse `Adaptation` mutex serializes most request handling; listener removes/recreates socket path (operational sensitivity); plugin sync failure handling is subtle (explicit guard around `syncFn` behavior); asynchronous closed-plugin cleanup can hide timing issues.
- **Study notes:** Read together with `plugin.go` (transport/lifecycle) and `result.go` (multi-plugin merge/ownership semantics).

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/api.go`
- **Purpose:** Re-export/alias layer so adaptation users can use NRI API types/constants/functions via this package.
- **Important symbols/configuration:** Type aliases for all request/response/resource structs; event/state constants; optional wrapper helpers (`String`, `Int64`, etc.); OCI conversion helpers.
- **Dependencies:** `github.com/containerd/nri/pkg/api` only.
- **Integration role:** Reduces direct dependency surface on `api` package and keeps adaptation-facing type names stable.
- **Risks:** Alias layer can mask upstream semantic quirks; notable mapping `ContainerState_CONTAINER_EXITED = ..._STOPPED` reflects compatibility behavior.
- **Study notes:** Pure façade, no runtime logic.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/deprecations.go`
- **Purpose:** Defines deprecation reporting contract for plugin compatibility warnings.
- **Important symbols/configuration:** `DeprecationRecorder` interface; `Deprecation` enum with `DeprecatedStateChange`; `String()` formatter.
- **Dependencies:** `context`, `fmt`.
- **Integration role:** Hook point used by plugin invocation path to report legacy behavior to runtime telemetry/logging.
- **Risks:** Only one deprecation category is modeled here, so future cases require extension.
- **Study notes:** If recorder not provided, fallback warning path is in `plugin.go`.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/metrics.go`
- **Purpose:** Metrics abstraction for plugin activity/latency/adjustments/count.
- **Important symbols/configuration:** `Metrics` interface; thread-safety expectation; `noopMetrics` default implementation.
- **Dependencies:** `time`.
- **Integration role:** Called from plugin request wrappers and adapter plugin-count updates; enables external observability injection.
- **Risks:** Implementers must be concurrency-safe or adapter can race under parallel plugin work.
- **Study notes:** Wire-in via `WithMetrics`; default is safe no-op.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/plugin.go`
- **Purpose:** Per-plugin transport/process lifecycle and request relay logic across ttrpc, builtin, and WASM-backed plugins.
- **Important symbols/configuration:** `plugin` struct; global timeout setters/getters (`SetPluginRegistrationTimeout`, `SetPluginRequestTimeout`); launch paths (`newLaunchedPlugin`, `newExternalPlugin`, `newBuiltinPlugin`); `connect`, `start`, `configure`, `synchronize`; per-event relay methods; fatal-error policy.
- **Dependencies:** socketpair + multiplex transport, `ttrpc`, NRI API/logging, `os/exec`, gRPC status codes for compatibility handling.
- **Integration role:** Concrete execution unit managed by `Adaptation`: handles registration handshake, event subscriptions, request timeouts, metrics, and runtime callback `UpdateContainers`.
- **Risks:** Launched plugin shutdown is hard-kill only (`TODO` notes missing graceful path); timeout/fatal classification can aggressively close plugins; synchronization chunking depends on `ResourceExhausted` semantics; runtime/plugin compatibility fallback complexity (deprecated StateChange).
- **Study notes:** `warnDeprecatedEvent` + `plugin_type.go` wrapper are key for old-plugin support; WASM detection uses magic header bytes.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/plugin_linux.go`
- **Purpose:** Linux-specific peer PID extraction for unix socket connections.
- **Important symbols/configuration:** `getPeerPid` via `SO_PEERCRED` (`unix.GetsockoptUcred`).
- **Dependencies:** `golang.org/x/sys/unix`, `net.UnixConn` raw syscall control path.
- **Integration role:** Enriches plugin identity/logging (`qualifiedName` includes PID for non-WASM external/launched plugins).
- **Risks:** Only works for unix-domain sockets and Linux; errors degrade to warnings upstream.
- **Study notes:** Cross-platform fallback is intentionally non-functional (`plugin_other.go`).

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/plugin_other.go`
- **Purpose:** Non-Linux stub for peer PID lookup.
- **Important symbols/configuration:** `getPeerPid` returns explicit unimplemented error with `runtime.GOOS`.
- **Dependencies:** `net`, `runtime`, `fmt`.
- **Integration role:** Keeps build portability while acknowledging missing credential feature.
- **Risks:** PID-based diagnostics unavailable on non-Linux.
- **Study notes:** Expected behavior is warning-level degradation, not hard failure.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/plugin_type.go`
- **Purpose:** Dispatch layer that normalizes calls across plugin backends (ttrpc, builtin, WASM) and legacy compatibility shims.
- **Important symbols/configuration:** `pluginType`; backend predicates (`isWasm/isTtrpc/isBuiltin`); per-RPC dispatch methods; `wrapOrigImpl` + `origImplWrapper` to translate unimplemented dedicated RPCs into old `StateChange`.
- **Dependencies:** NRI API, gRPC status/codes.
- **Integration role:** Used by `plugin.go` so upper layers can call one interface regardless of plugin implementation type/version.
- **Risks:** Deprecated-event tracking maps are mutable shared state; compatibility fallback only covers specific RPCs; unknown backend returns `errUnknownImpl`.
- **Study notes:** This file is the backward-compatibility pivot for older NRI plugins.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/result.go`
- **Purpose:** Merges/validates multi-plugin container adjustments and update requests with ownership conflict checks.
- **Important symbols/configuration:** `result` accumulator; `collectCreateContainerResult`/`collectUpdateContainerResult`; `apply`; large `adjust*` family; `updateResources`; `owners` via `api.OwningPlugins`.
- **Dependencies:** NRI API helpers (`MarkForRemoval`, ownership claims), Go `maps`/`slices`, string handling.
- **Integration role:** Called by adapter request handlers to produce final CRI-facing responses while preserving plugin order and ownership semantics.
- **Risks:** Mutates request objects in place (ordering-sensitive side effects); ownership conflicts become hard errors; subtle correctness hotspots in removal-marker handling and resource merge logic.
- **Study notes:** Pay extra attention to per-field claim/clear calls; `IgnoreFailure` behavior is merged across plugins; this is the highest-complexity correctness surface in the package.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/wasm-disabled.go`
- **Purpose:** Build-tagged stub when WASM support is compiled out.
- **Important symbols/configuration:** `//go:build nri_no_wasm`; `getWasmService` returns `ErrWasmDisabled`.
- **Dependencies:** NRI API type for return signature.
- **Integration role:** Allows adapter initialization to continue with non-WASM plugins while signaling disabled capability.
- **Risks:** WASM plugins cannot load; behavior relies on callers correctly treating `ErrWasmDisabled` as non-fatal.
- **Study notes:** `New` in `adaptation.go` explicitly special-cases this error.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/nri/pkg/adaptation/wasm-enabled.go`
- **Purpose:** Build-tagged WASM runtime initialization for plugin loading/execution.
- **Important symbols/configuration:** `//go:build !nri_no_wasm`; `getWasmService`; wazero runtime config with `WithCloseOnContextDone(true)`; WASI preview1 instantiation; `api.NewPluginPlugin`.
- **Dependencies:** `github.com/tetratelabs/wazero`, WASI imports, NRI API plugin host APIs.
- **Integration role:** Enables `plugin.go` to load `.wasm` plugins and route host logging through `wasmHostFunctions`.
- **Risks:** Initialization failure is fatal (except compile-time-disabled path); WASI/runtime dependency compatibility impacts startup.
- **Study notes:** Runtime-scoped context lifecycle behavior (`CloseOnContextDone`) is intentional for cleanup semantics.

