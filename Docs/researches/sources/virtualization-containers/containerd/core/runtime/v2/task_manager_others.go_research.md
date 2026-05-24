# Research: sources/virtualization-containers/containerd/core/runtime/v2/task_manager_others.go

Source group: `group-028407-cda67b3dadd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/README.md`
- **Purpose:** Canonical design/usage/authoring guide for containerd Runtime v2 (shim-first model), replacing v1 runtime API.
- **Important symbols/config:** Runtime name resolution (`io.containerd.runc.v2` -> `containerd-shim-runc-v2`), `CreateTaskRequest.options` for shim/runtime options, CRI `runtime_handler`, bootstrap protocol (`BootstrapParams`/`BootstrapResult`) from containerd 2.3+, legacy `start`/`delete` flags and env vars.
- **Dependencies/protocols:** ttRPC (recommended), optional gRPC, OCI image/runtime specs, snapshotter-provided mounts, CRI integration labels (e.g., sandbox/pod grouping).
- **Integration role:** Defines lifecycle contract between containerd and shim (create/start/wait/kill/delete), event ordering guarantees, logging URI schemes, and compatibility expectations for shim implementers.
- **Risks/study notes:** Event ordering is mandatory to avoid race conditions; legacy startup path is deprecated and will be removed; shim grouping semantics can vary by runtime; delete-path cleanup is critical for dead-shim recovery.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/binary.go`
- **Purpose:** Executes shim binary for `start`/`delete`, captures bootstrap response, opens shim log stream, and materializes runtime connection.
- **Important symbols/config:** `shimBinaryConfig`, `binary.Start`, `binary.Delete`, persistence files `shim-binary-path` and `bootstrap.json`.
- **Dependencies:** `pkg/shim` command launcher, task v2 `DeleteResponse`, namespace context, log pipe helpers, protobuf marshaling/unmarshaling.
- **Integration role:** Bridge from Task/Shim manager into concrete process invocation and reconnect metadata persistence (needed for daemon restart recovery).
- **Risks/study notes:** Startup success depends on parsing mixed-format shim responses; delete behavior differs on Windows/FreeBSD CWD rules; log copy goroutine must ignore expected close errors to avoid noise.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bridge.go`
- **Purpose:** Compatibility layer exposing one `TaskServiceClient` API over multiple transport/protocol versions.
- **Important symbols/config:** `NewTaskClient(client, version)`, `ttrpcV2Bridge`, `grpcV3Bridge`, accepted combinations: TTRPC v2/v3, GRPC v3.
- **Dependencies:** task API v2 and v3 packages, `ttrpc.Client`, `grpc.ClientConnInterface`, `emptypb`.
- **Integration role:** Lets higher-level runtime code call one interface while handling protocol/version differences centrally.
- **Risks/study notes:** Manual request/response field mapping in v2 bridge is a compatibility hotspot; unsupported version/type errors are explicit and expected.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bundle.go`
- **Purpose:** Creates, loads, and atomically deletes OCI bundle/work directories for tasks.
- **Important symbols/config:** `NewBundle`, `LoadBundle`, `Bundle.Delete`, `atomicDelete`; writes OCI config as `config.json`; links `work` symlink.
- **Dependencies:** namespace resolution, ID validation, mount recursive unmount, OCI/typeurl helpers, platform hook `prepareBundleDirectoryPermissions`.
- **Integration role:** Filesystem foundation for shim lifecycle and task state persistence.
- **Risks/study notes:** Cleanup is best-effort with multi-path error joining; rootfs must unmount before removal; partial-creation rollback logic is critical for crash safety.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bundle_default.go`
- **Purpose:** Non-Linux no-op implementation for bundle permission adjustments.
- **Important symbols/config:** `prepareBundleDirectoryPermissions` returns `nil`.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Keeps cross-platform compile path while Linux-specific userns behavior lives elsewhere.
- **Risks/study notes:** Non-Linux platforms do not get userns remapped-GID chmod/chown behavior.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bundle_linux.go`
- **Purpose:** Linux-specific bundle directory permission handling for user namespace remapping.
- **Important symbols/config:** `prepareBundleDirectoryPermissions`, `remappedGID`, lightweight partial structs for JSON unmarshal.
- **Dependencies:** OCI runtime-spec `LinuxIDMapping`, `os.Chown`/`os.Chmod`.
- **Integration role:** Ensures remapped root GID can access bundle dir when userns is enabled.
- **Risks/study notes:** Invalid spec JSON fails bundle setup; only mapping for container GID 0 is considered.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bundle_linux_test.go`
- **Purpose:** Validates Linux bundle permissions/chown behavior and `remappedGID` parsing.
- **Important symbols/config:** `TestNewBundle`, `TestRemappedGID`, root-required test, expected mode `0710` under userns mapping.
- **Dependencies:** `testutil.RequiresRoot`, typeurl marshal, syscall stat checks, testify.
- **Integration role:** Regression guard for userns remap semantics and bundle creation contract.
- **Risks/study notes:** Root dependency can limit CI environments; test focuses on GID mapping only.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/bundle_test.go`
- **Purpose:** Cross-platform test import harmonization.
- **Important symbols/config:** Blank import of `pkg/testutil`.
- **Dependencies:** Go test build behavior across platform-specific test files.
- **Integration role:** Keeps package test dependency graph consistent.
- **Risks/study notes:** No runtime behavior coverage here; purely build/test plumbing.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/manager_unix.go`
- **Purpose:** Default runtime platform list for non-Windows.
- **Important symbols/config:** `defaultPlatforms()` returns `platforms.DefaultString()`.
- **Dependencies:** `containerd/platforms`.
- **Integration role:** Initializes runtime plugin metadata/platform support defaults.
- **Risks/study notes:** Single-platform default may differ from Windows mixed-mode needs.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/manager_windows.go`
- **Purpose:** Windows-specific default platform list.
- **Important symbols/config:** `defaultPlatforms()` returns default platform plus `"linux/amd64"`.
- **Dependencies:** `containerd/platforms`.
- **Integration role:** Enables Windows host to advertise additional Linux/amd64 support scenarios.
- **Risks/study notes:** Extra platform exposure implies downstream runtime availability assumptions.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/process.go`
- **Purpose:** Implements exec-process operations (`runtime.ExecProcess`) over shim task API.
- **Important symbols/config:** `process` struct, methods `Kill/State/ResizePty/CloseIO/Start/Wait/Delete`, `statusFromProto`.
- **Dependencies:** task v3 API, tasktypes status enum, `errgrpc` translation, ttrpc closed-connection handling.
- **Integration role:** Per-exec abstraction used by `shimTask.Exec` and `shimTask.Process`.
- **Risks/study notes:** Closed ttrpc is translated to `ErrNotFound` in `State`; status mapping must track enum additions to avoid silent zero-value status.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim.go`
- **Purpose:** Core shim connection/lifecycle machinery: load existing shim, parse bootstrap response, connect via ttrpc/grpc, and implement `shimTask` runtime API.
- **Important symbols/config:** timeouts (`load/cleanup/shutdown`), `CurrentShimVersion=3`, `parseStartResponse`, `makeConnection`, `grpcDialContext`, `shim` and `shimTask` types, downgrade path.
- **Dependencies:** bootstrap/task APIs, ttrpc/grpc + OpenTelemetry interceptors, archive/compression for restore, timeout package, event and errdefs types.
- **Integration role:** Central adapter between containerd runtime.Task interface and shim RPC, including restart recovery, protocol negotiation, and delete/shutdown sequencing.
- **Risks/study notes:** Legacy response fallback can interpret malformed JSON as raw address; downgrade logic is compatibility-critical for 1.7->2.x transitions; delete path intentionally tolerates duplicate exit/delete event scenarios.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_load.go`
- **Purpose:** Startup-time discovery/reload of existing shims and cleanup of stale/leaked state.
- **Important symbols/config:** `LoadExistingShims`, `loadShims`, `loadShim`, `loadShimTask`, `cleanupWorkDirs`; parallel loading via `errgroup` with `GOMAXPROCS` limit.
- **Dependencies:** namespace scoping, bundle loader, container metadata store, mount unmount helper, timeout.
- **Integration role:** Makes daemon restart resilient by reconnecting to active shims, deleting broken bundles, and pruning orphaned work dirs.
- **Risks/study notes:** Per-shim load failures are mostly logged and skipped (service continues); heuristic for leaked shim cleanup depends on sandbox-store presence and `Pids` behavior.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_manager.go`
- **Purpose:** Shim manager plugin registration/config migration plus runtime-path resolution and shim start/get/delete orchestration.
- **Important symbols/config:** `ShimConfig` (`env`, `socket_dir`), `ManagerConfig`, `ShimManager.Start/startShim/resolveRuntimePath`, `restoreBootstrapParams`, runtime/shim info caches.
- **Dependencies:** plugin registry, metadata/event/sandbox stores, shim binary utilities, timeout, exec/path lookup.
- **Integration role:** Control plane for shim lifecycle across task and sandbox consumers; enforces socket-dir constraints and runtime binary discovery.
- **Risks/study notes:** Runtime path caching can stale if binaries move; startup path branches on sandbox API/version compatibility; migration from older address-file format to `bootstrap.json` is automatic but file-I/O sensitive.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_test.go`
- **Purpose:** Tests bootstrap response parsing and legacy-address migration.
- **Important symbols/config:** `TestParseStartResponse`, `TestRestoreBootstrapParams`, unsupported version check (`ErrNotImplemented`).
- **Dependencies:** bootstrap API types, filesystem temp dirs, testify.
- **Integration role:** Guards compatibility parsing logic for legacy/plain-string/JSON/protobuf-style responses.
- **Risks/study notes:** Ensures forward-version rejection behavior is explicit.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_unix.go`
- **Purpose:** Unix implementations for shim log FIFO handling and socket directory selection.
- **Important symbols/config:** `openShimLog`, `checkCopyShimLogError`, `defaultSocketDir`, `ensureSocketDir`.
- **Dependencies:** FIFO package, unix flags, state-dir defaults, ownership/mode checks.
- **Integration role:** Provides robust per-user socket path selection under UNIX path-length limits and secure directory ownership.
- **Risks/study notes:** Non-root path probing can fail all candidates and force explicit config; strict UID ownership check prevents unsafe shared dirs.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_unix_test.go`
- **Purpose:** Verifies Unix shim-log error filtering behavior.
- **Important symbols/config:** `TestCheckCopyShimLogError` with context-canceled vs active behavior.
- **Dependencies:** FIFO error constants, context cancellation.
- **Integration role:** Prevents noisy false-positive logging after intentional shutdown.
- **Risks/study notes:** Behavior is intentionally context-sensitive.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_windows.go`
- **Purpose:** Windows shim log connection implementation with deferred named-pipe dial and Windows-specific log error policy.
- **Important symbols/config:** `deferredPipeConnection`, Windows `openShimLog`, `checkCopyShimLogError`, `defaultSocketDir`.
- **Dependencies:** named pipe dialer contract, namespace-aware pipe naming, sync primitives.
- **Integration role:** Allows containerd to reconnect to shim logs across daemon restarts on Windows.
- **Risks/study notes:** Multi-container shim may not expose per-container log pipe; `os.ErrNotExist` is deliberately ignored to reduce noise.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/shim_windows_test.go`
- **Purpose:** Tests Windows log-copy error filtering.
- **Important symbols/config:** `TestCheckCopyShimLogError`.
- **Dependencies:** standard errors/os packages.
- **Integration role:** Confirms only `ErrNotExist` is suppressed.
- **Risks/study notes:** Minimal unit scope; does not exercise actual pipe reconnection.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/socket_linux.go`
- **Purpose:** Defines Linux max shim socket directory length constant.
- **Important symbols/config:** `maxSocketDirLen = 42` derived from Unix socket path limits and hashed filename format.
- **Dependencies:** None runtime; compile-time constant.
- **Integration role:** Used by socket-dir validation/selection to avoid kernel path limit failures.
- **Risks/study notes:** Must stay aligned with actual socket naming scheme assumptions.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/socket_unix.go`
- **Purpose:** Defines non-Linux Unix max socket directory length.
- **Important symbols/config:** `maxSocketDirLen = 38` (macOS-oriented 104-byte limit assumption).
- **Dependencies:** Build tags `!windows && !linux`.
- **Integration role:** Platform-safe limit for runtime socket placement.
- **Risks/study notes:** Assumes hashed socket filename length remains constant.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/socket_windows.go`
- **Purpose:** Defines Windows socket directory length constant (same numeric limit as Linux in comments).
- **Important symbols/config:** `maxSocketDirLen = 42`.
- **Dependencies:** None runtime.
- **Integration role:** Shared validation for configured shim socket dir.
- **Risks/study notes:** Comment references Unix-style calculation; correctness depends on actual transport/path handling in Windows shim code.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/task_manager.go`
- **Purpose:** Runtime v2 task plugin: creates/deletes/tasks over shims, mount activation, feature validation, and runtime info querying.
- **Important symbols/config:** plugin registration `io.containerd.runtime.v2.task`, `TaskManager.Create/Delete/Get/Tasks`, `allowedMounts` annotation key, `supportedLogURISchemes`, `validateRuntimeFeatures` (idmap mount checks).
- **Dependencies:** ShimManager, mount manager, warning service, OCI/runtime-spec features, metadata and timeout helpers.
- **Integration role:** High-level runtime service entrypoint consumed by containerd APIs; orchestrates bundle creation -> shim startup -> task RPC create.
- **Risks/study notes:** Complex rollback path on create failure (mount/shim cleanup); idmap feature check avoids silent runtime ignore; downgrade retry on `NotImplemented` is critical for mixed-version shims.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/task_manager_linux.go`
- **Purpose:** Linux-only platform warning emission.
- **Important symbols/config:** `emitPlatformWarnings` emits deprecation warning when not on cgroup v2 unified mode.
- **Dependencies:** `cgroups/v3`, deprecation catalog, warning service.
- **Integration role:** Surfaces runtime environment deprecation to operators at plugin init.
- **Risks/study notes:** Advisory only; does not block runtime.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/task_manager_others.go`
- **Purpose:** Non-Linux no-op warning hook.
- **Important symbols/config:** `emitPlatformWarnings` does nothing.
- **Dependencies:** Build tag `!linux`.
- **Integration role:** Keeps platform abstraction uniform without Linux-specific checks.
- **Risks/study notes:** No platform warnings outside Linux.

### FILE: `sources/virtualization-containers/containerd/core/runtime/v2/task_manager_test.go`
- **Purpose:** Tests runtime path resolution behavior in ShimManager.
- **Important symbols/config:** `setupAbsoluteShimPath`, `TestResolveRuntimePath` cases for absolute path, runtime name mapping, invalid/relative forms.
- **Dependencies:** temp PATH mutation, executable file setup.
- **Integration role:** Protects runtime binary discovery/validation semantics used at shim startup.
- **Risks/study notes:** Focuses on returned path only; error content/edge-case platform differences are not deeply asserted.

