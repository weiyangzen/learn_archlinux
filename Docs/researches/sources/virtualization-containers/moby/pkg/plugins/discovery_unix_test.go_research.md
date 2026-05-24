# Research: sources/virtualization-containers/moby/pkg/plugins/discovery_unix_test.go

Source group: `group-032796-7ae57af0d97c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/pkg/plugins/client.go`
- **Purpose:** HTTP client layer for v1 plugins: request construction, retry/backoff, timeout handling, JSON request/response handling, and streaming/file passthrough.
- **Important symbols/config:** `defaultTimeOut` (30s retry budget), `dummyHost` for unix/npipe host header, `VersionMimetype`, `NewClient`, `NewClientWithTimeout`, `Call`/`CallWithOptions`, `Stream`, `SendFile`, `callWithRetry`, `backoff`, `abort`, `httpScheme`.
- **Dependencies:** `go-connections/sockets` (dialing unix/npipe/tcp), `tlsconfig` (client TLS), internal `transport.HTTPTransport` (request factory), `ioutils.NewReadCloserWrapper` (close hook with cancel).
- **Integration role:** Used by `Plugin.activateWithLock()` (`plugins.go`) to call `Plugin.Activate` and by runtime plugin RPC calls.
- **Risks:** Retry assumes request body can be reused; non-seekable readers may be exhausted after first try. `Decode(&ret)` pattern may be subtle and deserves scrutiny in future refactors. Backoff/abort logic is shared with plugin discovery and affects perceived startup reliability.
- **Study notes:** Trace `transport.HTTPTransport.NewRequest` to confirm path/host behavior and verify body replay guarantees for retries.

### `sources/virtualization-containers/moby/pkg/plugins/client_test.go`
- **Purpose:** Validates client transport behavior: connection failure, retry after transient failure, echo semantics, scheme mapping, timeout paths, stream/file APIs.
- **Important coverage:** `TestFailedConnection`, `TestFailOnce`, `TestEchoInputOutput`, `TestBackoff`, `TestAbortRetry`, `TestClientScheme`, `TestNewClientWithTimeout`, `TestClientStream`, `TestClientSendFile`, `TestClientWithRequestTimeout`.
- **Dependencies:** `httptest` servers/mux, `tlsconfig.Options`, `transport.VersionMimetype`, `gotest.tools/assert`.
- **Integration role:** Regression safety net for plugin RPC core, especially timeout cancellation and retry behavior that higher-level plugin activation depends on.
- **Risks/gaps:** Tests are mostly happy-path for JSON payload shapes; limited coverage of malformed non-200 plugin error bodies and reader-retry exhaustion.
- **Study notes:** Add focused tests around non-200 structured error parsing and repeated retries with one-shot readers.

### `sources/virtualization-containers/moby/pkg/plugins/discovery.go`
- **Purpose:** Local plugin discovery/lookup from socket directories and spec files (`.spec`, `.json`), plus file parsing into `Plugin` objects.
- **Important symbols/config:** `ErrNotFound`, `defaultSocketsPath`, `LocalRegistry{ socketsPath, specsPaths }`, `Scan`, `Plugin(name)`, `SpecsPaths`, `readPluginInfo`, `readPluginJSONInfo`, `pluginPaths`.
- **Dependencies:** filesystem APIs, `userns.RunningInUserNS()` for permission handling, `log`, `pkg/errors`.
- **Integration role:** Primary source of plugin instances for `loadWithRetry` in `plugins.go`; discovery order influences which plugin endpoint is used.
- **Risks:** `Scan()` can return duplicate names from multiple paths/extensions; no dedup in this file. Directory heuristics are permissive and may skip/bypass malformed entries silently.
- **Study notes:** Check callers for dedup expectations and whether ordering priority is relied on externally.

### `sources/virtualization-containers/moby/pkg/plugins/discovery_test.go`
- **Purpose:** Verifies spec-based discovery from `.spec` and `.json`, including TLS field parsing and missing TLS config behavior.
- **Important coverage:** file layout variants (`name.spec` and `name/name.spec`), unknown protocol failure, JSON TLS paths preserved, TLSConfig nil case.
- **Dependencies:** temp dirs, direct file writes.
- **Integration role:** Guards compatibility with legacy text specs and JSON plugin definitions.
- **Risks/gaps:** No direct assertions for error wrapping type (`ErrNotFound`) in negative lookup paths here.
- **Study notes:** Consider explicit checks for precedence when both `.spec` and `.json` exist for same plugin name.

### `sources/virtualization-containers/moby/pkg/plugins/discovery_unix.go`
- **Purpose:** Unix-specific plugin spec path resolution with rootless vs non-rootless mode split.
- **Important symbols/config:** `specsPaths()`, `ROOTLESSKIT_STATE_DIR` env switch, rootless config/lib helper functions.
- **Dependencies:** `homedir.GetConfigHome/GetLibHome`, environment variables, filepath joining.
- **Integration role:** Feeds `NewLocalRegistry().specsPaths`; controls where daemon searches for plugin specs on Unix.
- **Risks:** `rootlessConfigPluginsPath()` logic appears inverted (`err != nil` branch uses `configHome`), which may produce incorrect rootless config path fallback behavior.
- **Study notes:** Validate this helper against intended `homedir` API contract and rootless expectations.

### `sources/virtualization-containers/moby/pkg/plugins/discovery_unix_test.go`
- **Purpose:** Unix-only validation of socket plugin lookup and scanning behavior, including non-plugin filtering.
- **Important coverage:** `.sock` in root and nested dir, `Scan()` empty/non-empty behavior, ignoring mismatched names, sanity positive case.
- **Dependencies:** unix sockets via `net.Listen("unix", ...)`, filesystem setup, `gotest.tools/assert`.
- **Integration role:** Protects socket-based discovery heuristics used in production Linux/Unix deployments.
- **Risks/gaps:** Does not validate duplicate scan entries across socket/spec overlap.
- **Study notes:** Add dedup/ordering assertions if caller behavior requires deterministic plugin list.

### `sources/virtualization-containers/moby/pkg/plugins/discovery_windows.go`
- **Purpose:** Windows-specific implementation of spec path lookup.
- **Important symbols/config:** `specsPaths()` returns `%programdata%\docker\plugins`.
- **Dependencies:** `os.Getenv("programdata")`, `filepath.Join`.
- **Integration role:** Platform abstraction point consumed by common discovery logic.
- **Risks:** If `programdata` env var is unset/altered, resulting path may be unexpected; no validation here.
- **Study notes:** Confirm environment normalization in Windows runtime environment or upstream caller safeguards.

### `sources/virtualization-containers/moby/pkg/plugins/errors.go`
- **Purpose:** Defines plugin HTTP status error wrapper and helper checks.
- **Important symbols/config:** `statusError{status, method, err}`, `Error()`, `IsNotFound`, internal `isStatusError`.
- **Dependencies:** `net/http` status constants.
- **Integration role:** Returned by client call paths on non-200 responses; used by callers to branch on not-found semantics.
- **Risks:** Type assertion in `isStatusError` requires concrete `*statusError`; wrapped errors won’t match unless unwrapped beforehand.
- **Study notes:** If error wrapping was introduced elsewhere, migrate to `errors.As` pattern for robustness.

### `sources/virtualization-containers/moby/pkg/plugins/plugin_test.go`
- **Purpose:** Tests plugin lifecycle and registry behavior: activation wait/handler deadlock regression, `Get` semantics, lazy activation, and `GetAll`.
- **Important coverage:** `TestPluginAddHandler`, `TestPluginWaitBadPlugin`, `TestGet` success/failure modes, `TestPluginWithNoManifest` activation RPC, `TestGetAll`.
- **Dependencies:** global `storage`/`handlers` state, remote `httptest` activation endpoint, TLS options, manifest structures.
- **Integration role:** Validates concurrency and activation correctness in core plugin manager (`plugins.go`).
- **Risks/gaps:** Shared global mutable state across tests with partial `t.Parallel()` usage can hide ordering sensitivity; comments already note parallelization constraints.
- **Study notes:** Long-term hardening could isolate/reset global state per test to reduce inter-test coupling.

### `sources/virtualization-containers/moby/pkg/plugins/plugins.go`
- **Purpose:** Central v1 plugin manager: in-memory cache, activation handshake, implementation checks, handler registration, and bulk retrieval by capability.
- **Important symbols/config:** `ProtocolSchemeHTTPV1`, `ErrNotImplements`, global `storage` and `handlers`, `Plugin` struct, `NewLocalPlugin`, activation methods (`activate`, `activateWithLock`, `waitActive`), lookup APIs (`Get`, `get`, `loadWithRetry`), `Handle`, `LocalRegistry.GetAll`.
- **Dependencies:** discovery (`LocalRegistry.Plugin/Scan`), client RPC (`NewClient`, `Call`), sync primitives (`Mutex`, `Cond`), logging, `slices.Contains`.
- **Integration role:** Public entry point for other daemon subsystems to resolve plugins by interface and obtain ready client handles.
- **Risks:** Heavy reliance on global mutable maps may complicate test isolation and long-lived daemon behavior. Retry/backoff can delay failures noticeably. Handler execution happens under plugin activation coordination and must avoid slow/blocking callbacks.
- **Study notes:** Review callback execution expectations (`Handle` + `runHandlers`) and lock interaction to ensure no hidden contention in high plugin-count environments.

