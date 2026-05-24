# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container_checkpoint_opts.go

Source group: `group-033133-6d2507b73cad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/client.go`
- Purpose: Main `Client` implementation for containerd v2; owns connection lifecycle, default namespace/runtime/sandboxer/platform behavior, service accessors, and high-level operations (`NewContainer`, `Pull` helpers, `Push`, `Fetch`, `Restore`, health/version/introspection).
- Important symbols/configuration: `New`, `NewWithConn`, `Reconnect`, `WithLease` usage in mutating flows, `RemoteContext`, `defaultRuntime/defaultSandboxer` namespace-label fallback, Windows `resolver.SetDefaultScheme("passthrough")`, gRPC dial/call option setup and namespace interceptors.
- Dependencies: containerd API/service clients, core proxies/stores (`contentproxy`, `eventsproxy`, `snproxy`, etc.), `platforms`, `typeurl`, OCI/runtime specs, grpc health, tracing.
- Integration role: Central façade used by higher-level Docker/Moby code to talk to containerd uniformly, with either real gRPC backing or injected in-memory/custom services.
- Risks: Connection-dependent methods frequently assume `c.conn` exists; injected-service mode must provide required services. Default runtime/sandboxer are cached and can become stale if namespace labels change. `TransferService` method name typo (`TranferService` comment) can confuse navigation.
- Study notes: Start here to understand object graph creation and how every other file hangs off `Client` service getters.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/client_opts.go`
- Purpose: Option builders for constructing `Client` and remote image-transfer behavior.
- Important symbols/configuration: `Opt`, `WithDefaultNamespace/Runtime/Sandboxer/Platform`, `WithDialOpts` vs `WithExtraDialOpts` semantics, `WithServices`, `WithTimeout`; `RemoteOpt` family (`WithPlatform`, `WithResolver`, concurrency limits, unpack/referrer/labels knobs).
- Dependencies: gRPC option types, `platforms`, `remotes`, `images`, `snapshots`, `content.ReferrersProvider`, semaphore.
- Integration role: Defines the extension surface used by callers to customize client connectivity and pull/push/fetch behavior without changing call sites.
- Risks: `WithDialOpts` replaces defaults (easy to accidentally drop required default dialer/call-size config). Platform matcher options can override each other unexpectedly.
- Study notes: Read alongside `client.go` and `pull.go` to see which fields are consumed where.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container.go`
- Purpose: Concrete `Container` implementation for metadata operations and task lifecycle entrypoints.
- Important symbols/configuration: `Container` interface; methods `Info`, `SetLabels` (field-mask update), `NewTask`, `Delete`, `Checkpoint`, `Restore`, `Task/loadTask`, `handleMounts`, FIFO attach/cleanup helpers.
- Dependencies: tasks API, container/image stores, OCI spec, `cio`, snapshotter interfaces, SELinux mount label utilities, tracing.
- Integration role: Bridge between metadata (`containers.Container`) and runtime (`TaskService`), preparing task create requests from container config + snapshot mounts.
- Risks: `Delete` checks running task by probing `loadTask`; race possible between check and delete. FIFO cleanup removes files/dirs best-effort. Restore path is CRI-oriented and relies on annotation contract.
- Study notes: Key file for understanding container-vs-task separation in containerd client APIs.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container_checkpoint_opts.go`
- Purpose: Option functions composing container checkpoint content (image, task state, runtime opts, RW diff).
- Important symbols/configuration: `CheckpointOpts`, `WithCheckpointImage`, `WithCheckpointTask`, `WithCheckpointRuntime`, `WithCheckpointRW`, `WithCheckpointTaskExit`, `GetIndexByMediaType`.
- Dependencies: task checkpoint RPC, content store writes, rootfs diff creation, runtime options protobuf/typeurl conversion.
- Integration role: Plug-ins for `container.Checkpoint` workflow to select checkpoint artifact contents.
- Risks: `WithCheckpointTask` returns `nil` on marshal failure (`if err != nil { return nil }`) and can silently skip error propagation. `GetIndexByMediaType` returns pointer to range variable copy (safe for read, surprising if caller expects in-slice mutability).
- Study notes: Compare with task-level checkpoint code (`task.go`) to see duplicated but not identical checkpoint pipelines.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container_opts.go`
- Purpose: Container create/update/delete option helpers.
- Important symbols/configuration: `NewContainerOpts`, `DeleteOpts`, `UpdateContainerOpts`, `WithRuntime`, `WithImage*`, label helpers, `WithSnapshot*`, `WithNewSpec/WithSpec`, `WithContainerExtension`, `WithSnapshotCleanup`, `WithoutRefreshedMetadata`.
- Dependencies: images/content/snapshots APIs, namespace helpers, OCI spec generation/apply, typeurl.
- Integration role: Primary API surface used by callers to assemble container metadata before `Create`.
- Risks: Option ordering matters (`WithSnapshotter` should precede snapshot options). Some options do remote lookups/mutations during option application (non-trivial side effects).
- Study notes: Good map of expected metadata fields and their provenance.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container_opts_unix.go`
- Purpose: Unix-only snapshot remapping options for user namespaces.
- Important symbols/configuration: `WithRemappedSnapshot*`, `WithUserNSRemappedSnapshot*`, `withRemappedSnapshotBase`, `remapRootFS`, `chown`.
- Dependencies: snapshotter APIs, `internal/userns`, filesystem walk/chown, mount temp-mount helper, OCI ID mapping structs.
- Integration role: Provides fallback/manual ownership remap flow where snapshotter-native idmap is unavailable or not used.
- Risks: Potentially expensive full-filesystem `filepath.Walk` + `Lchown`; partial-failure cleanup paths may leave temp snapshots. Uses type assertion `i.(*image)` (assumes concrete client image).
- Study notes: Pairs with `snapshotter_opts_unix.go` capability-aware remap path.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/container_restore_opts.go`
- Purpose: Restore-time option helpers to rebuild container metadata/state from checkpoint index.
- Important symbols/configuration: `RestoreOpts`, errors for missing annotations, `WithRestoreImage`, `WithRestoreRuntime`, `WithRestoreSpec`, `WithRestoreRW`.
- Dependencies: checkpoint index parsing, content reads, snapshot prep, diff apply, runtime options protobuf decode.
- Integration role: Converts checkpoint artifact descriptors/annotations back into `NewContainerOpts`.
- Risks: In `WithRestoreImage`, snapshotter presence check uses `name == ""` instead of `snapshotter == ""` (likely logic bug). Assumes expected media types exist and match checkpoint producer behavior.
- Study notes: Strong coupling to annotation keys and media types written by checkpoint code.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/containerstore.go`
- Purpose: gRPC-backed implementation of `containers.Store`.
- Important symbols/configuration: `remoteContainers`, `List` with `ListStream` fallback to non-streaming `List`, proto conversion helpers (`containerToProto`, `containerFromProto`).
- Dependencies: containers service API, grpc status/codes, errdefs conversion, protobuf/typeurl.
- Integration role: Adapter layer used by `Client.ContainerService()`.
- Risks: Streaming fallback relies on `codes.Unimplemented`; other stream failures propagate directly. Conversion copies extensions but not deep clone of nested values.
- Study notes: Useful for tracing metadata field mapping across API boundary.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/diff.go`
- Purpose: Thin wrapper exposing a combined diff comparer/applier service.
- Important symbols/configuration: `DiffService` interface embedding `diff.Comparer` + `diff.Applier`; `NewDiffServiceFromClient`.
- Dependencies: diff gRPC API and proxy package.
- Integration role: Normalizes diff API access for callers needing layer apply/compare.
- Risks: Minimal logic; behavior entirely delegated to proxy.
- Study notes: Reference point for dependency injection in `services.go`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/events.go`
- Purpose: gRPC-backed `EventService` (`Publish`, `Forward`, `Subscribe`).
- Important symbols/configuration: `eventRemote`, envelope/protobuf conversions, goroutine-based subscribe bridge with `evq` and `errq`.
- Dependencies: events API/types, errgrpc, typeurl, timestamp conversion helpers.
- Integration role: Enables event publish/forward and consumer subscriptions through client façade.
- Risks: `Subscribe` closes `errq` but not `evq`; consumers must follow documented contract (watch `errs`). Initial subscribe error is returned raw (not always converted).
- Study notes: Check caller patterns to ensure proper channel handling and cancellation.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/export.go`
- Purpose: Client convenience wrapper to export images/content as OCI tar archive.
- Important symbols/configuration: `Client.Export(ctx, writer, archive.ExportOpt...)`.
- Dependencies: `core/images/archive`.
- Integration role: Direct passthrough from client to archive subsystem using client content store.
- Risks: No extra validation/lease management here; caller must supply correct export opts and context lifecycle.
- Study notes: Small but important public API for image portability workflows.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/grpc.go`
- Purpose: Namespace-injecting gRPC interceptors.
- Important symbols/configuration: `namespaceInterceptor` with `unary`/`stream`, `newNSInterceptors`.
- Dependencies: `pkg/namespaces`, gRPC interceptor APIs.
- Integration role: Ensures calls inherit `Client` default namespace when context lacks one.
- Risks: Silent namespace injection can hide missing explicit namespace usage in callers.
- Study notes: Critical to multi-tenant isolation semantics in client usage.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/image.go`
- Purpose: Concrete `Image` abstraction for metadata/content access, usage calculation, and unpack.
- Important symbols/configuration: `Image` interface, cached `RootFS`, `UsageOpt` family, `UnpackConfig`/`UnpackOpt`, `Unpack`, layer derivation and snapshot GC-label update.
- Dependencies: content, images/usage helpers, diff/snapshot/rootfs packages, platform matchers, labels, semaphore/kmutex.
- Integration role: Core image object consumed by container/task creation and pull/import flows.
- Risks: `diffIDs` cache can stale if underlying image mutates externally. Unpack path is complex and sensitive to platform filtering and snapshotter capabilities.
- Study notes: Pair with `pull.go` for end-to-end image acquisition + unpack behavior.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/image_store.go`
- Purpose: gRPC-backed `images.Store`.
- Important symbols/configuration: CRUD methods, optional `SourceDateEpoch` propagation from context, proto conversions.
- Dependencies: images service API, errgrpc, protobuf timestamp helpers, `epoch` package, OCI descriptor conversion.
- Integration role: Adapter behind `Client.ImageService()`.
- Risks: Update/Create conflict handling is caller responsibility (handled in `createNewImage` elsewhere).
- Study notes: `epoch.FromContext` integration is relevant for reproducible builds/imports.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/import.go`
- Purpose: Import OCI/docker tar content into content store and image store with configurable reference/label/platform behavior.
- Important symbols/configuration: `ImportOpt` set (`WithIndexName`, digest refs, platform filters, compression, discard layers, skip missing, referrers), `Client.Import`.
- Dependencies: archive import APIs, content/images walkers/handlers, platform matchers, errdefs.
- Integration role: Ingest pipeline complementing `Export`/`Pull`; produces image records from imported index manifests.
- Risks: Reference generation rules are annotation-dependent; can create multiple tags per manifest. `skipMissing` may silently drop graph branches.
- Study notes: Handler pipeline composition (`FilterPlatforms`, `SetChildrenLabels`, `WalkNotEmpty`) is the key mechanism.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/install.go`
- Purpose: Install binaries/libs from an image into managed opt path.
- Important symbols/configuration: `Client.Install`, `getInstallPath`, tar layer extraction filter (`bin`/`lib` or Windows `Files\bin/lib`), `Replace` behavior.
- Dependencies: image manifest/content readers, compression/decompression, archive apply helpers, introspection plugin exports.
- Integration role: Client-side support for managed opt service workflows.
- Risks: File replacement protection depends on `Lstat`; partial extraction across layers can leave mixed state on failure.
- Study notes: Behavior differs notably by OS path conventions and ownership handling.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/install_opts.go`
- Purpose: Option/config struct for binary install behavior.
- Important symbols/configuration: `InstallConfig`, `WithInstallLibs`, `WithInstallReplace`, `WithInstallPath`.
- Dependencies: none beyond local package.
- Integration role: Small config layer consumed by `install.go`.
- Risks: Simple flags; main risk is misuse of custom `Path`.
- Study notes: Read with `Install` to understand default safety (no overwrite unless `Replace`).

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/lease.go`
- Purpose: Ensure operations run under a content lease, creating default lease when absent.
- Important symbols/configuration: `Client.WithLease`, default opts (`WithRandomID`, 24h expiration), cleanup closure deleting lease.
- Dependencies: core leases manager.
- Integration role: Used broadly by pull/import/checkpoint/container creation flows to protect temporary content from GC.
- Risks: Callers must invoke returned cleanup function; otherwise stale leases may accumulate.
- Study notes: Common pattern in this package; verify every `WithLease` call defers cleanup.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/namespaces.go`
- Purpose: gRPC-backed `namespaces.Store`.
- Important symbols/configuration: `Create`, `Labels`, `SetLabel` (field mask), `List`, `Delete`.
- Dependencies: namespaces service API, errgrpc, field mask type.
- Integration role: Backend for namespace metadata and default runtime/snapshotter/sandboxer label lookups.
- Risks: No client-side retries/conflict handling; label updates are per-key partial updates.
- Study notes: Label methods directly affect default resolution logic in `client.go`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/process.go`
- Purpose: Exec-process implementation (non-init processes inside tasks).
- Important symbols/configuration: `Process` interface methods, `ExitStatus` helpers, `process.Start/Kill/Wait/Delete/Status/Resize/CloseIO`.
- Dependencies: tasks API, errdefs/errgrpc, `cio`, tracing, timestamp conversion.
- Integration role: Returned by `Task.Exec`/`LoadProcess`, enabling lifecycle management of exec sessions.
- Risks: `Wait` returns raw RPC error in `ExitStatus.err` (not normalized). Deletion requires stopped state; races possible around status transitions.
- Study notes: Similar shape to `task` methods; compare differences in container vs exec IDs.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/pull.go`
- Purpose: High-level pull pipeline: resolve/fetch content, optional unpack, image record create/update.
- Important symbols/configuration: `Client.Pull`, `fetch`, `createNewImage`; platform selection rules; unpacker config from `RemoteContext` + `UnpackOpts`; schema1 rejection.
- Dependencies: remotes/docker, images dispatch handlers, transfer/unpack packages, semaphore, tracing, errdefs/platforms.
- Integration role: Primary image acquisition path for runtime consumers.
- Risks: Complex handler/wrapper composition; wrong platform config can unexpectedly filter manifests. Unpack wait/deferred errors require careful propagation (implemented via `retErr` + defer).
- Study notes: `fetch` is shared conceptually with `Fetch` API; read both for metadata-vs-platform behavior differences.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/sandbox.go`
- Purpose: High-level sandbox API wrapper (metadata + controller operations).
- Important symbols/configuration: `Sandbox` interface, `NewSandbox`, `LoadSandbox`, `Start/Stop/Wait/Shutdown`, `NewSandboxOpts` (`WithSandboxRuntime/Spec/Extension/Labels`).
- Dependencies: sandbox store/controller interfaces, OCI spec helpers, typeurl, errdefs.
- Integration role: Encapsulates sandbox lifecycle and links container creation to sandbox membership.
- Risks: `NewSandbox` writes metadata then calls controller `Create`; failure after metadata creation can leave orphaned store record.
- Study notes: Important for CRI-style pod sandbox flows.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/services.go`
- Purpose: Service dependency container and injection options for `Client`.
- Important symbols/configuration: `services` struct, `ServicesOpt` setters, `WithInMemoryServices` plugin-init wiring.
- Dependencies: containerd plugin init context/types, service plugin names, core interfaces/stores/clients.
- Integration role: Enables running client against either remote gRPC or in-process plugin-backed services.
- Risks: `WithInMemoryServices` uses hard type assertions; mismatched plugin wiring fails at runtime. Missing services cause explicit errors.
- Study notes: Key for testability and in-memory integration patterns (e.g., CRI plugin internals).

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/signals.go`
- Purpose: Stop-signal helpers sourced from container labels or OCI image config.
- Important symbols/configuration: `StopSignalLabel`, `GetStopSignal`, `GetOCIStopSignal`.
- Dependencies: image config blob reading/parsing, `moby/sys/signal`, images media-type checks.
- Integration role: Harmonizes signal behavior between image metadata and runtime stop handling.
- Risks: Requires valid signal syntax; bad default signal or malformed image config causes errors.
- Study notes: Used by container option `WithImageStopSignal`.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/snapshotter_opts_unix.go`
- Purpose: Unix snapshot option helpers and fallback remap resolution based on snapshotter capabilities.
- Important symbols/configuration: `WithRemapperLabels`, `WithUserNSRemapperLabels`, `resolveSnapshotOptions`, capabilities `remap-ids` / `only-remap-ids`, `remappedSnapshot.ID()`.
- Dependencies: snapshotter APIs, userns mappings, JSON/digest hashing, remap filesystem helpers.
- Integration role: Decides whether idmap is native snapshotter feature or requires slow chown-based preprocessing snapshot.
- Risks: Fallback remap is expensive; capability mismatch can produce hard error requiring host config (`slow_chown`). Relies on correct root UID/GID mapping presence.
- Study notes: Central logic for userns-friendly snapshot parent resolution used by new snapshot opts.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/snapshotter_opts_windows.go`
- Purpose: Windows stub for `resolveSnapshotOptions`.
- Important symbols/configuration: returns `parent` unchanged.
- Dependencies: snapshotter type only.
- Integration role: Keeps cross-platform call sites uniform while disabling Unix remap logic.
- Risks: No remap support path here by design.
- Study notes: Confirms userns remap features are Unix-specific in this client layer.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/task.go`
- Purpose: Init task lifecycle implementation (start/kill/pause/resume/wait/delete/exec/metrics/checkpoint/update).
- Important symbols/configuration: `Task` interface, `TaskInfo`, `CheckpointTaskInfo`, runtime option handling (`getRuncOptions`), checkpoint helpers, `UnknownExitStatus`.
- Dependencies: tasks API, OCI/spec/runtime options, diff/rootfs/content/images, tracing, errdefs, typeurl.
- Integration role: Core runtime control surface after container metadata is created.
- Risks: Delete logic is stateful and runtime-specific (Windows created-state exception). Checkpoint pauses/resumes task and has multiple artifact modes; caller expectations must match.
- Study notes: Large file; focus on request construction patterns and cleanup guarantees around IO and checkpoint.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/task_opts.go`
- Purpose: Option helpers for task creation/checkpoint/update/delete/kill behavior.
- Important symbols/configuration: `WithRootFS`, `WithRuntimePath`, `WithTaskAPIEndpoint`, `WithTaskCheckpoint`, CRIU path opts, `WithProcessKill`, kill opts, `WithResources`, `WithAnnotations`.
- Dependencies: runtime v2 runc options, images/checkpoint index parsing, mount types, errdefs.
- Integration role: Customization layer consumed by `container.NewTask` and `task.Checkpoint/Update/Delete`.
- Risks: `WithProcessKill` blocks waiting for wait channel; misuse with canceled contexts can hang caller behavior. `WithTaskCheckpoint` expects checkpoint media type in index.
- Study notes: `TaskInfo.getRuncOptions` coupling means many opts are runtime-v2-specific despite generic signatures.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/task_opts_unix.go`
- Purpose: Unix-only task opts for runc behaviors and IO ownership.
- Important symbols/configuration: `WithNoNewKeyring`, `WithNoPivotRoot`, `WithShimCgroup`, `WithUIDOwner`, `WithGIDOwner`.
- Dependencies: task runtime option mutation via `getRuncOptions`.
- Integration role: Fine-grained Linux runtime tuning at task create time.
- Risks: These options are runtime-specific; invalid in non-runc contexts conceptually (though API shape permits calls).
- Study notes: Small but operationally important for rootless/userns and host integration constraints.

### `sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/client/transfer.go`
- Purpose: High-level transfer API wrapper.
- Important symbols/configuration: `Client.Transfer`, per-call lease wrapping, stream creator wiring.
- Dependencies: transfer proxy, streaming proxy.
- Integration role: Generic source/destination transfer path using the same client connection.
- Risks: Uses `c.conn` directly; requires valid gRPC connection path when no injected transfer service is used.
- Study notes: Minimal wrapper; most behavior lives in transfer/proxy stack.

