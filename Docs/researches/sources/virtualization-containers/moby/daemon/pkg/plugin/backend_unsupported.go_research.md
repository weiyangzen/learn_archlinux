# Research: sources/virtualization-containers/moby/daemon/pkg/plugin/backend_unsupported.go

Source group: `group-032632-ec646ecf64c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/backend_linux.go`
- **Purpose**: Linux implementation of high-level plugin lifecycle API (`Pull`, `Upgrade`, `Push`, `Enable`, `Disable`, `Remove`, `CreateFromContext`, `List`, `Inspect`, `Set`, `Privileges`).
- **Important symbols/config**:
  - `MediaTypePluginConfig` and `acceptedPluginFilterTags`.
  - `computePrivileges()` derives required grants from `plugin.Config`.
  - `splitConfigRootFSFromTar()` extracts `config.json` and re-streams only `rootfs/*`.
  - `atomicRemoveAll()` rename-then-delete removal strategy with `-removing` suffix.
- **Dependencies**:
  - containerd content/remotes/images APIs for fetch/push.
  - Docker reference parsing, registry auth, Moby progress/event infrastructure.
  - mount/chrootarchive/containerfs for filesystem and layer application.
- **Integration role**:
  - Orchestrates `Manager` store state, blob store content, event publication, and authz middleware hooks.
  - Bridges registry artifacts (manifest/config/layers) into local plugin objects.
- **Risks**:
  - `Privileges()` returns `plugin.Privileges{}, nil` when `pm.fetch()` fails (likely error-swallowing bug).
  - `buildManifest()` hardcodes layer media type as gzip (`TODO` notes possible mismatch).
  - `validateConfig()` is stubbed (`TODO`), so creation-time config validation is effectively absent.
  - `Pull` has `TODO` noting `tmpRootFSDir` may be empty unexpectedly.
- **Study notes**:
  - Read with `fetch_linux.go` and `manager_linux.go`; this file is mostly orchestration over helpers.
  - Event emissions (`EventCreate/Enable/Disable/Remove`) are centralized here.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/backend_linux_test.go`
- **Purpose**: Unit tests for `atomicRemoveAll()`.
- **Important symbols/config**:
  - `TestAtomicRemoveAllNormal`, `...AlreadyExists`, `...NotExist`.
- **Dependencies**:
  - stdlib `os`, `filepath`, `testing`.
- **Integration role**:
  - Validates remove-path cleanup behavior used by plugin `Remove()`.
- **Risks**:
  - Coverage focused on path existence/collision; does not simulate concurrent calls or rename failures.
- **Study notes**:
  - Confirms expected invariant: both original dir and `-removing` dir must be absent after success.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/backend_unsupported.go`
- **Purpose**: Non-Linux stubs for plugin backend operations.
- **Important symbols/config**:
  - `errNotSupported` returned by all methods.
- **Dependencies**:
  - Same public types as Linux path to satisfy build/interface consistency.
- **Integration role**:
  - Compile-time platform gating via `//go:build !linux`.
- **Risks**:
  - None functionally; explicit unsupported behavior.
- **Study notes**:
  - Ensures API presence on unsupported platforms without partial behavior.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/defs.go`
- **Purpose**: Core store/options definitions and option constructors.
- **Important symbols/config**:
  - `Store` fields: `plugins`, `specOpts`, legacy `handlers`.
  - `SpecOpt`, `CreateOpt`, `WithSwarmService`, `WithEnv`, `WithSpecMounts`.
- **Dependencies**:
  - `v2.Plugin`, OCI runtime spec, legacy `plugins.Client`.
- **Integration role**:
  - Shared utility layer used by manager/store creation and plugin customization.
- **Risks**:
  - `WithEnv` map iteration makes output env order nondeterministic.
- **Study notes**:
  - Legacy callback path is still retained for v1 transition compatibility.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/errors.go`
- **Purpose**: Typed plugin errors with classification marker methods.
- **Important symbols/config**:
  - `errNotFound`, `errAmbiguous`, `errDisabled`, `inUseError`, `enabledError`, `alreadyExistsError`.
  - Marker methods: `NotFound()`, `InvalidParameter()`, `Conflict()`.
- **Dependencies**:
  - stdlib `fmt`.
- **Integration role**:
  - Enables higher layers to map errors into API semantics.
- **Risks**:
  - String-form errors depend on consistent wrapping/unwrapping behavior upstream.
- **Study notes**:
  - Marker-interface style aligns with Moby `errdefs` patterns.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/events.go`
- **Purpose**: Structured plugin event model and subscription filtering.
- **Important symbols/config**:
  - `Event` interface with `matches(Event)`.
  - Event types: `EventCreate`, `EventRemove`, `EventDisable`, `EventEnable`.
  - `SubscribeEvents(buffer, watchEvents...)`.
- **Dependencies**:
  - `pubsub` publisher in manager, plugin API types.
- **Integration role**:
  - Internal event bus for reacting to plugin lifecycle changes.
- **Risks**:
  - `SubscribeEvents` panics on unexpected published type.
  - `watchEvents == nil` semantics are subtle (`nil` means match all; empty non-nil slice means match none).
- **Study notes**:
  - `EventCreate` matching supports interface-capability filters (OR semantics).

## `sources/virtualization-containers/moby/daemon/pkg/plugin/fetch_linux.go`
- **Purpose**: Registry fetch pipeline, progress reporting, layer application, and metadata extraction.
- **Important symbols/config**:
  - `mediaTypePluginConfig`, `setupProgressOutput()`, `fetch()`.
  - Handlers: `applyLayer`, `childrenHandler`, `storeFetchMetadata`, `withFetchProgress`.
  - `validateFetchedMetadata()` enforces config+manifest presence.
- **Dependencies**:
  - containerd remotes/content/images, chrootarchive, registry auth headers, Moby progress utils.
- **Integration role**:
  - Core retrieval path used by `Privileges`, `Pull`, `Upgrade`.
- **Risks**:
  - `applyLayer` TODO notes potential layer-order issues across multi-layer pulls.
  - Multiple goroutines for progress updates depend on context/closure timing correctness.
  - Resolver fallback logic intentionally tolerates older registries; may mask underlying registry misconfig.
- **Study notes**:
  - Important compatibility behavior: explicit Accept-header fallback for old registries.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/manager.go`
- **Purpose**: Main plugin manager construction, reload/restore flow, persistence, blob GC, and privilege normalization/validation.
- **Important symbols/config**:
  - `ManagerConfig`, `Manager`, `controller`, `NewManager()`, `reload()`, `HandleExitEvent()`, `GC()`.
  - `validatePrivileges()` + `normalizePrivileges()` (order-insensitive comparison).
- **Dependencies**:
  - containerd local content store, plugin store, pubsub, authorization middleware.
- **Integration role**:
  - Central state owner coordinating runtime executor, store, and blob lifecycle.
- **Risks**:
  - `Store.GetAll()` exposes internal map directly (shared mutable map risk).
  - Reload path has migration/cleanup branches with best-effort logging rather than hard failure.
- **Study notes**:
  - Reload handles stale `*-removing` dirs and propagated-mount migration.
  - Privilege matching intentionally ignores ordering of privilege entries and values.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/manager_linux.go`
- **Purpose**: Linux runtime control path for plugin start/restore/stop/create/upgrade.
- **Important symbols/config**:
  - `enable()`, `pluginPostStart()`, `restore()`, `disable()`, `Shutdown()`.
  - `shutdownPlugin()` SIGTERM then SIGKILL with `shutdownTimeout`.
  - `upgradePlugin()`, `setupNewPlugin()`, `createPlugin()`.
- **Dependencies**:
  - runtime executor, mount/initlayer, OCI content reader, plugin client wiring.
- **Integration role**:
  - Converts stored plugin metadata into running plugin processes and persisted state transitions.
- **Risks**:
  - Startup readiness uses fixed sleeps/retries (timing-sensitive under load/slow hosts).
  - Deprecated plugin client APIs are still used (`nolint` comments indicate future churn).
  - Upgrade rollback relies on filesystem rename/remove sequences; partial failures logged but can leave drift.
- **Study notes**:
  - Privilege verification happens in `setupNewPlugin()` before create/upgrade finalize.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/manager_linux_test.go`
- **Purpose**: Integration-leaning tests around Linux manager behavior.
- **Important symbols/config**:
  - Root-required mount test: `TestManagerWithPluginMounts`.
  - Failure path: `TestCreateFailed`.
  - Startup restore behavior: `TestPluginAlreadyRunningOnStartup` (live-restore on/off).
  - Test executor implementations: `simpleExecutor`, `executorWithRunning`.
- **Dependencies**:
  - real mounts/sockets, test helpers, backend config types.
- **Integration role**:
  - Validates interactions across store/manager/executor and mount cleanup behavior.
- **Risks**:
  - Root and filesystem-dependent tests can be flaky or skipped in constrained CI.
- **Study notes**:
  - Verifies removing one plugin does not disrupt mounts created under another plugin.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/manager_test.go`
- **Purpose**: Unit tests for `validatePrivileges()` normalization semantics.
- **Important symbols/config**:
  - Table-driven cases for length mismatch, value mismatch, order-insensitive equality, empty set.
- **Dependencies**:
  - plugin API types.
- **Integration role**:
  - Protects security gate that confirms user-approved privileges match required privileges.
- **Risks**:
  - Does not test duplicate privilege names with divergent values explicitly.
- **Study notes**:
  - Confirms the intended behavior after normalization sort logic.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/manager_windows.go`
- **Purpose**: Windows placeholders for manager runtime controls.
- **Important symbols/config**:
  - `enable/disable/restore/initSpec` return `"Not implemented"`.
  - `Shutdown()` no-op, `recursiveUnmount()` no-op.
- **Dependencies**:
  - minimal (`fmt`, plugin/spec types).
- **Integration role**:
  - Build-target completeness pending Windows plugin implementation.
- **Risks**:
  - Any accidental invocation yields runtime errors; behavior intentionally incomplete.
- **Study notes**:
  - Distinct from `backend_unsupported.go`; manager API exists but not functional.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/progress.go`
- **Purpose**: Push-progress job tracking abstraction.
- **Important symbols/config**:
  - `pushJobs` with `add()` and `status()`.
  - `contentStatus` struct for progress reporting.
- **Dependencies**:
  - containerd docker `StatusTracker`, mutex for concurrency.
- **Integration role**:
  - Used by `Push()` to map remote status keys to user-visible layer IDs.
- **Risks**:
  - `status()` reports `"Waiting"` on tracker errors, which may hide persistent failures.
- **Study notes**:
  - De-duplicates jobs by reference key and tracks human-readable names separately.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/registry.go`
- **Purpose**: Registry resolver/host setup for plugin pull/push auth and transport.
- **Important symbols/config**:
  - `scope(ref, push)` produces plugin-specific repository scope.
  - `newResolver()`, `registryHTTPClient()`, `registryHostsFn()`.
- **Dependencies**:
  - containerd docker resolver, daemon registry endpoint service, TLS/net/http.
- **Integration role**:
  - Auth and endpoint plumbing used by both fetch and push paths.
- **Risks**:
  - Push retries with HTTP fallback only when caller explicitly re-invokes with `httpFallback=true`.
  - Credentials callback prioritizes identity token over username/password.
- **Study notes**:
  - Capability flags include `Push` only for non-mirror endpoints.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/store.go`
- **Purpose**: In-memory plugin inventory, lookup, capability filtering, and legacy-v1 fallback interop.
- **Important symbols/config**:
  - `allowV1PluginsFallback = true`.
  - `GetV2Plugin`, `Get`, `GetAllByCap`, `Add/Remove`, `SetAll`, `resolvePluginID`.
  - Callback/runtime extension: `Handle`, `RegisterRuntimeOpt`, `CallHandler`.
- **Dependencies**:
  - v2 plugin type, legacy `pkg/plugins`, `plugingetter`, Docker reference parsing.
- **Integration role**:
  - Core lookup layer used by manager/backend and subsystems needing plugin capabilities.
- **Risks**:
  - `GetAll()` returns internal map directly (external mutation/concurrency hazard).
  - Name/partial-ID resolution can be ambiguous and errors by design.
  - Legacy fallback broadens behavior surface and complexity.
- **Study notes**:
  - Disabled v2 plugin blocks fallback to legacy plugin with same name intentionally.

## `sources/virtualization-containers/moby/daemon/pkg/plugin/store_test.go`
- **Purpose**: Tests capability filtering and store `Get()` refcount behavior.
- **Important symbols/config**:
  - `TestFilterByCapNeg/Pos`, `TestStoreGetPluginNotMatchCapRefs`.
- **Dependencies**:
  - v2 plugin object, `plugingetter` acquire mode.
- **Integration role**:
  - Guards that failed capability matches do not increment refcount.
- **Risks**:
  - Narrow coverage; no tests here for ID/name resolution ambiguity paths.
- **Study notes**:
  - Reinforces that enablement state and capability both gate successful `Get()`.

