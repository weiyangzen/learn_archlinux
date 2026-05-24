# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/wasm-disabled.go

Source group: `group-033224-18d4f916ffd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/adaptation.go`
- **Purpose:** Core NRI runtime adapter object (`Adaptation`) that owns plugin lifecycle, plugin discovery, socket listener for external plugins, CRI event fan-out, and synchronization with container runtime state.
- **Important symbols/config:**
  - Defaults: `DefaultPluginPath`, `DefaultSocketPath`, `DefaultPluginConfigPath`.
  - Runtime callbacks: `SyncFn`, `SyncCB`, `UpdateFn`.
  - Options pattern (`WithPluginPath`, `WithBuiltinPlugins`, `WithMetrics`, `WithDefaultValidator`, etc.).
  - Concurrency controls: global `Mutex` for request handling, `syncLock` (`RWMutex`) for plugin sync blocking (`BlockPluginSync`).
- **Dependencies:** internal `plugin` wrapper, `builtin` plugins, API alias types, ttrpc opts, validator builtin, protobuf clone for validation flow.
- **Integration role:** Entry point used by runtime integration layer; bridges CRI lifecycle calls to ordered plugin chain, merges/validates create/update adjustments, and tracks active plugin count via metrics.
- **Risks/edge cases:**
  - Uses a coarse adapter lock around most request fan-out, reducing concurrency under high event volume.
  - External plugin connect path does async accept/sync; failure handling is mostly log-and-close, so plugin churn can be noisy.
  - Plugin synchronization success depends on runtime `syncFn`; comments acknowledge partial error propagation ambiguity.
- **Study notes:** Read with `plugin.go` and `result.go` together; this file is orchestration, while merge/conflict semantics live elsewhere.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/api.go`
- **Purpose:** Re-export/alias layer so adaptation consumers use `adaptation.*` names while underlying definitions live in `api`.
- **Important symbols/config:** Large alias blocks for request/response/event/resource types, constants (`Event_*`, `ValidEvents`), optional wrappers, and conversion helpers.
- **Dependencies:** `github.com/containerd/nri/pkg/api` only.
- **Integration role:** Compatibility facade; reduces import sprawl and hides direct dependency shape from upper runtime code.
- **Risks/edge cases:** Drift risk if upstream API adds fields/types and this alias list isn’t kept in sync.
- **Study notes:** No runtime logic; purely type surface mapping.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/deprecations.go`
- **Purpose:** Defines deprecation reporting contract and enum for adaptation/plugin compatibility warnings.
- **Important symbols/config:** `DeprecationRecorder`, `Deprecation` type, `DeprecatedStateChange`.
- **Dependencies:** `context`, `fmt`.
- **Integration role:** Used by plugin request path to emit warnings when older plugins rely on deprecated `StateChange` fallback.
- **Risks/edge cases:** Only one deprecation code currently; expansion requires coordinated handling in warning sites.
- **Study notes:** Connects directly to `plugin.warnDeprecatedEvent`.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/metrics.go`
- **Purpose:** Metrics hook interface for plugin invocation/latency/adjustments and current plugin count.
- **Important symbols/config:** `Metrics` interface; default `noopMetrics`.
- **Dependencies:** `time`.
- **Integration role:** Allows runtime embedding code to plug observability without coupling adaptation to a metrics backend.
- **Risks/edge cases:** Interface must be thread-safe; adaptation calls happen across goroutines.
- **Study notes:** Instrumentation points are in `plugin.recordInvocation`, `plugin.recordAdjustments`, and plugin-count updates in adapter lifecycle.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/plugin.go`
- **Purpose:** Concrete plugin connection/execution layer for launched binaries, external ttrpc clients, builtin plugins, and wasm plugins.
- **Important symbols/config:**
  - Timeouts: `SetPluginRegistrationTimeout`, `SetPluginRequestTimeout` (global mutable state with lock).
  - Plugin constructors: `newLaunchedPlugin`, `newBuiltinPlugin`, `newExternalPlugin`.
  - Transport setup: socketpair + multiplex + ttrpc client/server; runtime service registration for callbacks.
  - Event-gated request relay methods (`runPodSandbox`, `createContainer`, etc.) with fatal-error close logic.
  - Sync chunk backoff: `recalcObjsPerSyncMsg` on oversized messages.
- **Dependencies:** `api`, multiplex/socket helpers, `ttrpc`, gRPC status codes, OS process APIs.
- **Integration role:** Main protocol engine between runtime and plugin implementations; enforces timeouts, reports metrics, handles deprecated RPC fallback warnings.
- **Risks/edge cases:**
  - `stop()` does hard kill only (`SIGKILL` path), with TODO for graceful shutdown.
  - Fatal request errors silently convert to plugin close and nil reply in several paths; can mask plugin-specific failures at higher layer.
  - WASM detection is magic-byte based; non-readable file returns non-wasm path with logged error.
- **Study notes:** Key file for operational behavior; pair with `plugin_type.go` for fallback semantics and with `adaptation.go` for lifecycle/order.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/plugin_linux.go`
- **Purpose:** Linux-specific peer PID extraction from Unix socket credentials.
- **Important symbols/config:** `getPeerPid` via `SO_PEERCRED`/`unix.GetsockoptUcred`.
- **Dependencies:** `golang.org/x/sys/unix`, UnixConn raw syscall control.
- **Integration role:** Adds process identity to plugin `qualifiedName()` logging/debugging.
- **Risks/edge cases:** Only works for Unix domain sockets and Linux builds.
- **Study notes:** Diagnostics helper; not critical for functional request flow.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/plugin_other.go`
- **Purpose:** Non-Linux stub for `getPeerPid`.
- **Important symbols/config:** Always returns unimplemented error with `runtime.GOOS`.
- **Dependencies:** `fmt`, `net`, `runtime`.
- **Integration role:** Build portability fallback.
- **Risks/edge cases:** PID not available on non-Linux; logs may show less identity detail.
- **Study notes:** Expected by build tags; behavior is explicit.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/plugin_type.go`
- **Purpose:** Abstraction over plugin implementation backends (ttrpc external, builtin in-process, wasm) plus compatibility wrapper for deprecated `StateChange`-based plugins.
- **Important symbols/config:**
  - `pluginType` with `wasmImpl`/`ttrpcImpl`/`builtinImpl`.
  - Method dispatch for all RPCs.
  - `wrapOrigImpl` + `origImplWrapper`: on `Unimplemented`, reroutes selected RPCs to `StateChange` and records deprecation flags.
- **Dependencies:** `api`, gRPC status/codes.
- **Integration role:** Keeps call sites backend-agnostic and preserves backward compatibility with old plugins.
- **Risks/edge cases:**
  - Fallback exists only for selected events; unsupported old behaviors outside these mappings still fail.
  - Deprecation tracking maps are lazily initialized when fallback first activates.
- **Study notes:** Critical to understand why some plugins still work despite missing dedicated RPC methods.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/result.go`
- **Purpose:** Merge engine for multi-plugin responses (container adjustments and update requests), with ownership conflict tracking.
- **Important symbols/config:**
  - `result` structure with request/reply state, update map, and `api.OwningPlugins`.
  - Initializers: `collectCreateContainerResult`, `collectUpdateContainerResult`, `collectStopContainerResult`.
  - Core apply path: `apply`, `adjust*`, `update*`, conflict claims via ownership API.
  - Removal-marker semantics (`MarkForRemoval`, `IsMarkedForRemoval`) across annotations, mounts, env, sysctl, net devices, etc.
- **Dependencies:** `api` ownership helpers, Go `maps`/`slices`, string helpers.
- **Integration role:** Ensures deterministic combined plugin outcome and guards against conflicting claims on same resource keys.
- **Risks/edge cases:**
  - Complex mutable merge logic across many fields is error-prone.
  - Suspicious line: in `adjustSysctl`, final deletion loop writes to `r.reply.adjust.Annotations[...]` instead of Linux sysctl map; likely a bug or at least surprising behavior.
  - `updateResources` PID handling appears to derive from `resources.GetPids()` rather than update payload field, which may miss intended changes.
- **Study notes:** This is the highest-complexity correctness surface; ownership claim/clear semantics drive conflict behavior.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/wasm-disabled.go`
- **Purpose:** Build-tagged stub disabling wasm plugin runtime.
- **Important symbols/config:** `//go:build nri_no_wasm`, `getWasmService` returns `ErrWasmDisabled`.
- **Dependencies:** `api` type reference.
- **Integration role:** Allows builds without wasm support while keeping adapter initialization path consistent.
- **Risks/edge cases:** WASM plugins cannot load; adapter logs initialization failure but continues for explicit disabled case.
- **Study notes:** Behavior is intentionally non-fatal for disabled-by-build mode.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/nri/pkg/adaptation/wasm-enabled.go`
- **Purpose:** Initializes wasm plugin host service using wazero + WASI.
- **Important symbols/config:** `getWasmService`, runtime config `WithCloseOnContextDone(true)`, `wasi_snapshot_preview1.Instantiate`.
- **Dependencies:** `github.com/tetratelabs/wazero`, `api.NewPluginPlugin`.
- **Integration role:** Enables `.wasm` NRI plugins to run through same adaptation pipeline as native/builtin plugins.
- **Risks/edge cases:** Initialization failure is fatal in `New()` unless explicitly the disabled-build error.
- **Study notes:** Works with `plugin.go` `isWasm` path and host log function bridge.

