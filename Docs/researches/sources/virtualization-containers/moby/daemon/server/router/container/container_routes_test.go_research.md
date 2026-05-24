# Research: sources/virtualization-containers/moby/daemon/server/router/container/container_routes_test.go

Source group: `group-032649-c6cfda5659a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/backend.go`
- **Purpose**: Defines the container router’s backend contract as interface slices (`execBackend`, `copyBackend`, `stateBackend`, etc.) and composes them into a single `Backend`.
- **Important symbols/config**:
  - `Backend` (composed interface) is the core dependency injected into `containerRouter`.
  - `sysInfoProvider.RawSysInfo()` exposes host/cgroup capabilities needed for request decoding/back-compat.
- **Dependencies**: API type packages (`container`, `network`), daemon backend config types (`backend`), filters, sysinfo, archive change types.
- **Integration role**: Decouples HTTP layer from daemon implementation; router handlers call these methods without direct daemon coupling.
- **Risks**:
  - Large interface surface increases breakage risk when methods/signatures evolve.
  - Mixing API-facing and daemon-internal types in signatures requires careful version coordination.
- **Study notes**: This file is the boundary map; useful to understand all operations the router can trigger and which handlers likely exist elsewhere.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/container.go`
- **Purpose**: Builds and exposes the container HTTP route table.
- **Important symbols/config**:
  - `containerRouter{backend, routes}`.
  - `NewRouter(b Backend)` initializes router and calls `initRoutes()`.
  - `initRoutes()` registers HEAD/GET/POST/PUT/DELETE endpoints and one API gate (`/containers/prune` min version `1.25`).
- **Dependencies**: `daemon/server/router` route constructors (`NewGetRoute`, `NewPostRoute`, etc.).
- **Integration role**: Central mapping from REST paths to handler methods in this package.
- **Risks**:
  - Route ordering or path pattern mistakes can cause wrong handler dispatch.
  - API version policy can drift if minimum-version constraints are not kept in sync with handler logic.
- **Study notes**: Best quick index for endpoint coverage and handler entry points.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/container_routes.go`
- **Purpose**: Main implementation of container REST handlers: create/start/stop/wait/logs/stats/inspect-related ops (except routes split into other files), plus extensive API-version compatibility transforms.
- **Important symbols/config**:
  - `decodeCommitRequest`, `postCommit`.
  - `getContainersJSON`, `getContainersLogs`, `getContainersStats`.
  - Lifecycle handlers: `postContainersStart/Stop/Kill/Restart/Pause/Unpause/Wait`, `deleteContainers`, `postContainersResize`.
  - Create path: `postContainersCreate` + BC helpers:
    - `handleVolumeDriverBC`
    - `rejectLegacyCapabilities`
    - `handleMACAddressBC`
    - `handleSysctlBC`
    - `handlePortBindingsBC`
    - `epConfigForNetMode`
- **Dependencies**:
  - Internal compatibility/versioning: `versions`, `runconfig`, `filters`, `timestamp`, `compat`-adjacent behavior.
  - Streaming/logging: `logstream`, `contenttype`, `ioutils`, websocket/hijack flows.
  - Backend contracts in `backend` package.
- **Integration role**:
  - This is the API adaptation layer between external Docker API versions and current daemon model.
  - Enforces/relaxes validation based on client API version and maps deprecated fields to modern structures.
- **Risks**:
  - High complexity from many version branches (`<1.40`, `<1.44`, `>=1.52`, etc.) risks subtle regressions.
  - Mutating request-derived structs in-place can create behavior surprises if assumptions change.
  - Streaming/hijack paths can fail after headers are sent; error reporting becomes in-band only.
  - Back-compat migrations (MAC/sysctl/port bindings) can become stale as API behavior evolves.
- **Study notes**:
  - Treat this as the canonical container API compatibility matrix.
  - `postContainersCreate` is the densest logic hotspot and should be read alongside tests first.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/container_routes_test.go`
- **Purpose**: Unit-tests compatibility helpers from `container_routes.go`.
- **Important symbols/config**:
  - `TestHandleMACAddressBC`
  - `TestEpConfigForNetMode`
  - `TestRejectLegacyCapabilities`
  - `TestHandleSysctlBC`
- **Dependencies**: `gotest.tools` assertions, `cmpopts.EquateEmpty`, `netlabel.EndpointSysctls`.
- **Integration role**: Regression guard for API-version-dependent transformation behavior and error/warning contracts.
- **Risks**:
  - Coverage is focused on helper functions, not full handler integration paths.
  - String-based warning/error expectations can be brittle if message wording changes.
- **Study notes**:
  - Useful executable spec for intended BC semantics across API versions.
  - Especially helpful for understanding migration vs rejection thresholds (e.g., 1.44, 1.48, 1.52).

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/copy.go`
- **Purpose**: Implements archive/stat endpoints for container filesystem copy operations.
- **Important symbols/config**:
  - `setContainerPathStatHeader` writes `X-Docker-Container-Path-Stat` (base64 JSON).
  - `headContainersArchive`, `getContainersArchive`, `putContainersArchive`.
  - `writeCompressedResponse` negotiates `gzip`/`deflate`.
  - `allowOverwriteDirWithFile` defaults to permissive behavior unless `noOverwriteDirNonDir=true`.
- **Dependencies**: `httputils.ArchiveFormValues`, backend copy methods, gzip/flate, gddo content-encoding negotiation.
- **Integration role**: Bridge between HTTP copy/archive semantics and backend tar/stat extraction logic.
- **Risks**:
  - Header encoding contract must stay stable for clients relying on stat metadata.
  - Compression path must correctly close writers to avoid truncated responses.
  - TODO indicates legacy default that may be flipped in future (behavioral compatibility concern).
- **Study notes**: Small, focused file; key is request/response protocol details rather than business logic.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/exec.go`
- **Purpose**: Handles exec lifecycle APIs: inspect, create, start, resize.
- **Important symbols/config**:
  - `execCommandError` marks invalid parameter when command is missing.
  - `postContainerExecCreate` version-gates `ConsoleSize` (<1.42 unsupported).
  - `postContainerExecStart` performs hijack/upgrade streaming setup and stdio multiplexing (`stdcopy`).
  - `postContainerExecResize` parses `h/w`.
- **Dependencies**: backend exec methods, `httputils.HijackConnection`, `stdcopymux`, API version helpers.
- **Integration role**: Converts HTTP request into interactive exec session wiring with backend process execution.
- **Risks**:
  - Uses `context.Background()` for `ContainerExecStart` (explicit TODO), so request cancellation isn’t propagated.
  - Some response writes ignore errors (`fmt.Fprint`), potentially hiding wire failures.
  - Existence check pattern (`ExecExists`) must preserve backend error semantics.
- **Study notes**: Streaming control flow is subtle; inspect detached vs attached paths separately.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/inspect.go`
- **Purpose**: Implements container inspect endpoint with API-version compatibility shaping.
- **Important symbols/config**:
  - `getContainersByName` invokes backend inspect with optional size.
  - Adds legacy aliases for user-defined networks for `<1.45`.
  - Removes fields for older clients (`ImageManifestDescriptor` for `<1.48`).
  - For `<1.52`, injects deprecated top-level bridge fields, migrates desired MAC to `Config.MacAddress`, restores `GraphDriver` from `Storage` snapshotter data.
  - Uses `compat.Wrap` with `compat.WithExtraFields`.
- **Dependencies**: `stringid`, `sliceutil`, `compat`, storage/container API types.
- **Integration role**: Presentation-layer transformer ensuring inspect payload matches historical client expectations.
- **Risks**:
  - Dynamic extra-field wrapping can drift from canonical type definitions.
  - Legacy field synthesis may mask underlying model changes if not updated with storage/network evolution.
- **Study notes**: Good example of response-side compatibility (contrasts with request-side compatibility in create routes).

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/notify_linux.go`
- **Purpose**: Linux-specific connection-close notification helper for attach flows.
- **Important symbols/config**:
  - `notifyClosed(ctx, conn, notify)`:
    - Asserts `syscall.Conn`.
    - Gets raw FD via `SyscallConn`.
    - Uses epoll (`EPOLLHUP`) to block until hang-up then calls `notify()`.
- **Dependencies**: `golang.org/x/sys/unix`, internal `unix_noeintr`, containerd logger.
- **Integration role**: Enables background cancellation/cleanup when client disconnects from hijacked attach connection.
- **Risks**:
  - Low-level FD/epoll path is OS-sensitive; failures degrade to logs only.
  - Blocking wait inside control flow relies on correct goroutine usage from caller.
- **Study notes**: Reliability helper; behavior is best understood with attach handler in `container_routes.go`.

---

### FILE: `sources/virtualization-containers/moby/daemon/server/router/container/notify_unsupported.go`
- **Purpose**: Non-Linux stub for `notifyClosed`.
- **Important symbols/config**: Build tag `//go:build !linux`; no-op implementation.
- **Dependencies**: none beyond basic types.
- **Integration role**: Keeps cross-platform builds compiling while Linux-only close detection is unavailable.
- **Risks**:
  - On non-Linux, no close notification side-channel; attach cancellation behavior may differ.
- **Study notes**: Confirms platform-dependent behavior is intentional, not missing implementation.

