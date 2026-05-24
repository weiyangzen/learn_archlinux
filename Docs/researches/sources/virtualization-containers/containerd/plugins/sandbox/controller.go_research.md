# Research: sources/virtualization-containers/containerd/plugins/sandbox/controller.go

Source group: `group-028579-58a36bfbd4e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/sandbox/controller.go`

### Purpose
Implements containerd’s local sandbox controller plugin (`Type: SandboxControllerPlugin`, `ID: "shim"`), backed by v2 shims and the sandbox ttrpc API. It is responsible for sandbox lifecycle operations: create/start/stop/shutdown/wait/status/metrics.

### Important Symbols / Configuration
- `init()` plugin registration:
  - Requires `plugins.ShimPlugin` and `plugins.EventPlugin`.
  - Reads `plugins.PropertyStateDir` and `plugins.PropertyRootDir`.
  - Ensures both dirs exist and enforces mode `0700` (explicit chmod for upgrade compatibility from older `0711` dirs).
  - Calls `shims.LoadExistingShims(...)` to recover pre-existing shim sandboxes.
- `type controllerLocal`:
  - Fields: `root`, `state`, `shims *v2.ShimManager`, `publisher events.Publisher`.
  - Declared to satisfy `sandbox.Controller`.
- Lifecycle methods:
  - `Create`: creates bundle, starts shim, issues `CreateSandbox`; defers bundle deletion on failure.
  - `Start`: calls `StartSandbox`, returns `sandbox.ControllerInstance` with shim endpoint and timestamps/spec.
  - `Stop`: best-effort stop; tolerates `NotFound`/`Unavailable`.
  - `Shutdown`: calls `ShutdownSandbox` then deletes shim.
  - `Wait`, `Status`, `Platform`, `Metrics`: proxy to shim sandbox service and normalize response types.
- Internal helper:
  - `cleanupShim`: shutdown + bounded-time shim delete (5s timeout) on failure paths.
  - `getSandbox`: resolve shim by ID and create ttrpc sandbox client.
- `Update(...)` is currently a no-op (`return nil`).

### Dependencies
- Runtime/shim:
  - `core/runtime/v2` (`ShimManager`, `NewBundle`)
  - `core/runtime` (`CreateOpts`)
  - sandbox ttrpc API: `api/runtime/sandbox/v1`
- Error/logging:
  - `errdefs`, `errgrpc` for gRPC-native error conversion
  - `log` for structured errors
- Data conversions:
  - `mount.ToProto`, `typeurl.MarshalProto`, OCI `imagespec.Platform`
- Plugin system:
  - `plugin`, `registry`, `plugins`, event exchange plugin (`exchange.Exchange`)

### Integration Role
This is the bridge between containerd’s sandbox controller interface and per-sandbox shim processes. It handles persistence/recovery (`LoadExistingShims`), creates shim+bundle state, forwards lifecycle RPCs to sandbox runtime services, and exposes runtime metadata (PID, endpoint, metrics, status) to higher layers.

### Risks / Edge Cases
- `Update` unimplemented but returns success; callers may assume mutation occurred when it did not.
- `publisher` is injected but unused in this file, suggesting missing/unfinished event emission wiring.
- `Stop` converts timeout to `uint32(seconds)` via truncation; sub-second precision is dropped.
- `Status` on missing shim returns synthetic exited status with `ExitedAt: time.Now()`, which can blur true exit timing.
- Error consistency varies: some paths wrap with `errgrpc.ToNative`, others return raw errors.

### Study Notes
- Compare behavior with task/container controllers for consistency in error normalization and event publication.
- Trace how `sandbox.CreateOptions` (`Rootfs`, `Options`, `NetNSPath`, `Annotations`) is populated by callers.
- Verify expected semantics for `Stop` vs `Shutdown` in upstream runtime/shim implementations.
- Check whether no-op `Update` is intentionally reserved for future API support or technical debt.

