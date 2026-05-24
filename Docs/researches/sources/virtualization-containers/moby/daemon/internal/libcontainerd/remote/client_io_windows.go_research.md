# Research: sources/virtualization-containers/moby/daemon/internal/libcontainerd/remote/client_io_windows.go

Source group: `group-032466-ec2057d8fe3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/remote/client.go`
- **Purpose:** Core libcontainerd remote client implementation used by Docker daemon to manage containerd containers/tasks/processes, wire stdio, handle checkpoints, and consume task lifecycle events.
- **Important symbols/configuration:** `DockerContainerBundlePath`; structs `client`, `container`, `task`, `process`; `NewClient` (starts `processEventStream`); `NewContainer`; `container.NewTask`; `task.Exec`; `container.Delete`; `task.CreateCheckpoint`; `createIO` + `stdinCloseSync`; `processEventStream`; `waitServe`; `writeContent` (`containerd.io/gc.root` label).
- **Dependencies:** containerd v2 client/services (`Container`, `Task`, `EventService`, `ContentStore`), containerd event/type APIs, runc options protobuf, Moby `libcontainerd/types`, Moby error mapping (`errdefs`), OpenTelemetry spans, OCI/image spec parsing, archive/content helpers.
- **Integration role:** Main adapter layer between daemon backend (`backend.ProcessEvent`) and containerd runtime APIs; serializes per-container event handling via `eventQ`; abstracts container/task lifecycle with Docker-oriented error translation and bundle/stdio conventions.
- **Risks:** heavy reliance on `WithoutRefreshedMetadata` may read stale labels/spec; `closeStdin` suppresses errors via string match (`"transport is closing"`); event-stream restart logic can churn goroutines under unstable containerd; cleanup paths use deferred best-effort deletion and can leak temp artifacts on repeated failures.
- **Study notes:** Trace call flow `NewContainer -> NewTask -> Start/Exec -> Event callbacks -> Delete`; focus on checkpoint upload/download path (`writeContent`, OCI index scan for checkpoint media type); verify how `queue.Queue` guarantees event ordering and backpressure behavior.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/remote/client_io_windows.go`
- **Purpose:** Windows-specific stdio pipe setup for containerd IO using delayed named-pipe accept semantics.
- **Important symbols/configuration:** `delayedConnection` (listener + deferred accepted conn + waitgroup gate), `stdioPipes`, `newStdioPipes` (creates/accepts stdin/stdout/stderr named pipes asynchronously).
- **Dependencies:** `go-winio` (`ListenPipe`, `ErrPipeListenerClosed`), containerd `cio.FIFOSet`, Go `net/io/sync`, containerd logging.
- **Integration role:** Supplies concrete IO endpoints consumed by `client_windows.go:newDirectIO` (`cio.NewDirectIOFromFIFOSet`), enabling attach callbacks to operate before shim side connects.
- **Risks:** async accept goroutines can linger if not closed in edge cases; no IO deadlines/timeouts; correctness depends on `Close()` being called to unblock waiters when connection never arrives.
- **Study notes:** Inspect race safety around `dc.con` assignment/read; review how failure paths in `newStdioPipes` ensure all listeners are closed.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/remote/client_linux.go`
- **Purpose:** Linux-specific implementations for bundle path ownership handling, FIFO path creation/cleanup, resource updates, and UID/GID mapping from user namespaces.
- **Important symbols/configuration:** `UpdateResources`; `hostIDFromMap`; `getSpecUser`; `WithBundle`; `newFIFOSet`; `newDirectIO`; stub `summaryFromInterface`; `withLogLevel` panic stub.
- **Dependencies:** containerd client/container opts/cio, OCI runtime spec (`LinuxIDMapping`, namespaces), `moby/sys/user` for chown/mkdir behavior, filesystem path utilities.
- **Integration role:** Provides Linux build-target behaviors used by shared `client.go` logic (task creation IO ownership, bundle label resolution, FIFO lifecycle).
- **Risks:** `withLogLevel` panics if ever called on Linux path unexpectedly; `summaryFromInterface` returns empty summary (feature gap vs Windows); userns bundle path rewriting (`.<uid>.<gid>`) may create non-obvious paths and complicate debugging/cleanup.
- **Study notes:** Validate expectations when `ociSpec.Linux`/mappings are absent; follow bundle label value into delete path to ensure actual directory removal target is correct.

### `sources/virtualization-containers/moby/daemon/internal/libcontainerd/remote/client_windows.go`
- **Purpose:** Windows-specific remote client pieces: process summary decoding, bundle setup, runhcs debug option wiring, named-pipe FIFO naming, direct IO construction, and no-op resource/user mapping stubs.
- **Important symbols/configuration:** `summaryFromInterface` (`*options.ProcessDetails` mapping); `WithBundle`; `withLogLevel` (sets `options.Options{Debug:true}`); `pipeName`; `newFIFOSet`; `newDirectIO`; stubbed `UpdateResources` and `getSpecUser`.
- **Dependencies:** `hcsshim` runhcs options/process details, containerd client/cio, runtime spec, Windows filesystem and named-pipe conventions.
- **Integration role:** Windows counterpart to Linux file, enabling shared lifecycle code in `client.go` to function with runhcs/containerd shim semantics.
- **Risks:** resource update is intentionally unimplemented (silent no-op); user mapping always `(0,0)`; pipe naming derives `containerID` from `filepath.Base(bundleDir)` so malformed bundle labels could affect endpoint naming.
- **Study notes:** Compare behavior parity gaps with Linux (`UpdateResources`, UID/GID mapping); confirm debug-level propagation expectations for runhcs shim troubleshooting.

