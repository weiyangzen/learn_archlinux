# Research: sources/virtualization-containers/containerd/client/container_checkpoint_opts.go

Source group: `group-028311-45462e76acc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/client/client.go`
- **Purpose:** Core `Client` construction/lifecycle and high-level operations (containers, images, pull/fetch/push helpers, health/version/introspection, sandbox/snapshotter/runtime queries).
- **Important symbols/config:** `New`, `NewWithConn`, `Reconnect`, `WithLease` usage, lazy service getters, cached defaults (`defaultRuntime/defaultSandboxer`), `RemoteContext`, Windows resolver workaround (`passthrough`), OCI/runtime `typeurl.Register` in `init`.
- **Dependencies/integration:** Heavy gRPC API clients + proxy adapters (`content/events/images/snapshots/sandbox/transfer/...`), namespace interceptors, default platform logic, tracing spans, plugin introspection for snapshotter capabilities/platforms.
- **Risks/study notes:** Lots of implicit defaults (namespace/runtime/snapshotter/platform); reconnection mutates shared conn under lock; remote ops rely on resolver/handler composition; typoed method comment/name (`TranferService`) suggests historical API surface quirks.

## `sources/virtualization-containers/containerd/client/client_opts.go`
- **Purpose:** Option plumbing for client construction (`Opt`) and remote transfer behavior (`RemoteOpt`).
- **Important symbols/config:** `WithDefaultNamespace/Runtime/Sandboxer/Platform`, `WithDialOpts` vs `WithExtraDialOpts`, `WithTimeout`, platform and unpack knobs (`WithPlatform`, `WithPullUnpack`, concurrency limiters, metadata/referrers toggles).
- **Dependencies/integration:** Feeds directly into `New` and `Pull/Fetch/Push` via `clientOpts`/`RemoteContext`.
- **Risks/study notes:** `WithDialOpts` fully overrides default dial options; repeated remote opts append/overwrite in mixed ways (caller ordering matters).

## `sources/virtualization-containers/containerd/client/container.go`
- **Purpose:** Concrete `Container` implementation for metadata, task creation/loading, checkpoint/restore orchestration.
- **Important symbols/config:** `Container` interface, `NewTask`, `Delete`, `Checkpoint`, `Restore`, `handleMounts`, FIFO attach/load helpers.
- **Dependencies/integration:** Uses `ContainerService`, `TaskService`, snapshotter mounts, OCI spec decode, `errgrpc.ToNative`, tracing spans.
- **Risks/study notes:** Delete precondition depends on task lookup behavior; IO lifecycle cleanup is delicate; checkpoint flow mixes image/index/task artifacts and lease scoping.

## `sources/virtualization-containers/containerd/client/container_checkpoint_opts.go`
- **Purpose:** Composable checkpoint enrichers (`CheckpointOpts`) for image/runtime/task/RW layer material.
- **Important symbols/config:** `WithCheckpointImage`, `WithCheckpointTask`, `WithCheckpointRuntime`, `WithCheckpointRW`, `WithCheckpointTaskExit`, `GetIndexByMediaType`.
- **Dependencies/integration:** Calls task checkpoint RPC, writes typed blobs to content store, appends OCI descriptors into checkpoint index.
- **Risks/study notes:** `GetIndexByMediaType` returns address of range variable copy (`&d`) pattern; works for read-only use but worth caution when extending.

## `sources/virtualization-containers/containerd/client/container_opts.go`
- **Purpose:** Container creation/update/delete option set.
- **Important symbols/config:** Runtime/image/spec/snapshot/labels/extensions options; snapshot allocators (`WithNewSnapshot`, `WithNewSnapshotView`), cleanup (`WithSnapshotCleanup`), metadata refresh control.
- **Dependencies/integration:** Couples image metadata/rootfs chain IDs with snapshotter operations and OCI spec generation.
- **Risks/study notes:** Option ordering matters (e.g., snapshotter before snapshot opts); extension types must be `typeurl.Register`ed or create fails.

## `sources/virtualization-containers/containerd/client/container_opts_unix.go`
- **Purpose:** Unix-only UID/GID remapped snapshot creation helpers for user namespaces.
- **Important symbols/config:** `WithRemappedSnapshot*`, `withRemappedSnapshotBase`, `remapRootFS`, `chown`.
- **Dependencies/integration:** Uses snapshotter prepare/commit/view and `internal/userns` ID mapping conversion.
- **Risks/study notes:** Performs recursive chown walk (expensive on large rootfs); cleanup on remap failure is partial and relies on snapshotter semantics.

## `sources/virtualization-containers/containerd/client/container_restore_opts.go`
- **Purpose:** Restore-time container option builders from checkpoint index.
- **Important symbols/config:** `WithRestoreImage/Runtime/Spec/RW`, index annotation errors (`Err*NotFoundInIndex`).
- **Dependencies/integration:** Reads checkpoint blobs from content store, reconstructs runtime/spec, prepares snapshot and applies RW diff.
- **Risks/study notes:** Annotation check in `WithRestoreImage` uses `name == ""` in snapshotter branch (likely bug: should check snapshotter string).

## `sources/virtualization-containers/containerd/client/containerstore.go`
- **Purpose:** gRPC-backed `containers.Store` adapter with proto<->core mapping.
- **Important symbols/config:** `remoteContainers`, `List` with stream fallback, `containerToProto/containerFromProto`.
- **Dependencies/integration:** Uses containers service RPCs, `errgrpc`, field masks, timestamps.
- **Risks/study notes:** Streaming path gracefully handles `Unimplemented`; conversion keeps extensions opaque (`typeurl.Any`) so schema discipline is external.

## `sources/virtualization-containers/containerd/client/diff.go`
- **Purpose:** Thin bridge defining `DiffService` and constructing proxy implementation.
- **Important symbols/config:** `DiffService` interface (`diff.Comparer` + `diff.Applier`), `NewDiffServiceFromClient`.
- **Dependencies/integration:** Delegates to core diff proxy package.
- **Risks/study notes:** Minimal surface; behavior/risk mostly in proxied implementation.

## `sources/virtualization-containers/containerd/client/events.go`
- **Purpose:** gRPC-backed event publish/forward/subscribe service implementation.
- **Important symbols/config:** `EventService`, `eventRemote.Publish/Forward/Subscribe`.
- **Dependencies/integration:** Marshals events via `typeurl`, maps envelope timestamps, async receive goroutine per subscription.
- **Risks/study notes:** Subscriber goroutine sends raw recv errors (not always normalized); caller must drain `errs` channel as documented elsewhere.

## `sources/virtualization-containers/containerd/client/export.go`
- **Purpose:** Expose image archive export from client.
- **Important symbols/config:** `Client.Export`.
- **Dependencies/integration:** Direct pass-through to `archive.Export` with client content store.
- **Risks/study notes:** No extra safety/translation layer; correctness tied to archive package behavior and passed options.

## `sources/virtualization-containers/containerd/client/grpc.go`
- **Purpose:** Namespace-injecting gRPC unary/stream interceptors.
- **Important symbols/config:** `namespaceInterceptor`, `newNSInterceptors`.
- **Dependencies/integration:** Uses `namespaces.WithNamespace` if absent in context; attached during `Client.New` when default namespace set.
- **Risks/study notes:** Only injects when namespace missing; explicit caller namespace always wins.

## `sources/virtualization-containers/containerd/client/image.go`
- **Purpose:** Client-side `Image` abstraction (metadata, config/rootfs access, usage, unpack).
- **Important symbols/config:** `Image` interface, `image.Unpack`, `UnpackConfig/UnpackOpt`, usage opts, platform-aware manifest/layer resolution.
- **Dependencies/integration:** Content store, diff/snapshot services, rootfs apply pipeline, snapshotter platform capability checks, GC label updates.
- **Risks/study notes:** Caches `diffIDs` under mutex (staleness acceptable but notable); unpack path sensitive to manifest/layer mismatch and labels updates.

## `sources/virtualization-containers/containerd/client/image_store.go`
- **Purpose:** gRPC-backed `images.Store` adapter.
- **Important symbols/config:** `remoteImages` CRUD, epoch propagation (`SourceDateEpoch`), proto mappers.
- **Dependencies/integration:** images service RPC + `oci.Descriptor` conversion utilities.
- **Risks/study notes:** Update masking relies on caller-provided fields; delete may target descriptor when supplied.

## `sources/virtualization-containers/containerd/client/import.go`
- **Purpose:** Tar archive import pipeline into content store + image records.
- **Important symbols/config:** `importOpts`, `ImportOpt` set (platform filtering, digest refs, labels, compression, discard layers, skip missing, referrers), `imageName`.
- **Dependencies/integration:** `archive.ImportIndex`, `images.WalkNotEmpty`, label/referrer handlers, image store upsert.
- **Risks/study notes:** Behavior is highly option-order/combination dependent; missing-content tolerance only when `WithSkipMissing` enabled.

## `sources/virtualization-containers/containerd/client/install.go`
- **Purpose:** Install binaries/libs from an image into managed opt path.
- **Important symbols/config:** `Install`, `getInstallPath`, tar header filter (`bin`/`lib` or Windows `Files\...`), replace/owner handling.
- **Dependencies/integration:** Reads image layers from content store, decompresses, applies archive into opt service path discovered via introspection plugin `id==opt`.
- **Risks/study notes:** Path filtering is strict directory-based; replace protection can fail installs on existing files unless explicitly enabled.

## `sources/virtualization-containers/containerd/client/install_opts.go`
- **Purpose:** Config knobs for install behavior.
- **Important symbols/config:** `InstallConfig` (`Libs`, `Replace`, `Path`) and opts (`WithInstallLibs`, `WithInstallReplace`, `WithInstallPath`).
- **Dependencies/integration:** Consumed by `Install`.
- **Risks/study notes:** Simple toggles; no validation of custom path in this file.

## `sources/virtualization-containers/containerd/client/lease.go`
- **Purpose:** Acquire/reuse containerd leases for scoped operations.
- **Important symbols/config:** `Client.WithLease` with default random ID + 24h expiration.
- **Dependencies/integration:** Uses `LeasesService` manager and context propagation.
- **Risks/study notes:** Caller must `defer done(ctx)` to avoid lease buildup; already-leased context returns no-op cleanup.

## `sources/virtualization-containers/containerd/client/namespaces.go`
- **Purpose:** gRPC-backed namespace store adapter.
- **Important symbols/config:** `remoteNamespaces` CRUD + label patch via field mask (`labels.<key>`).
- **Dependencies/integration:** namespaces API RPC + native error conversion.
- **Risks/study notes:** Delete opts are parsed into local `DeleteInfo` but not encoded into RPC request (future extension point).

## `sources/virtualization-containers/containerd/client/process.go`
- **Purpose:** Non-init process (exec) lifecycle implementation.
- **Important symbols/config:** `Process` interface methods, `ExitStatus`, `process.Start/Kill/Wait/Delete/Status`.
- **Dependencies/integration:** Task service RPCs (`Start`, `Kill`, `Wait`, `DeleteProcess`, `Get`), IO attach/cleanup, tracing.
- **Risks/study notes:** Wait is goroutine-based; delete enforces stopped-state precondition; IO cleanup timing affects data drain behavior.

## `sources/virtualization-containers/containerd/client/pull.go`
- **Purpose:** High-level image pull + optional unpack orchestration.
- **Important symbols/config:** `Pull`, `fetch`, `createNewImage`, concurrency transfer options, unpack integration with `unpack.Unpacker`.
- **Dependencies/integration:** Resolver/fetcher handlers, platform filtering/limiting, schema1 rejection, lease scoping, image store upsert race retry.
- **Risks/study notes:** Pull forbids multi-platform local pull (use `Fetch`); unpack wait/error propagation is deferred and subtle; handler chain order is critical.

## `sources/virtualization-containers/containerd/client/sandbox.go`
- **Purpose:** Sandbox abstraction and lifecycle (`create/start/stop/wait/shutdown`) plus sandbox-scoped container creation.
- **Important symbols/config:** `Sandbox` interface, `NewSandbox`, `LoadSandbox`, opts (`WithSandboxRuntime/Spec/Extension/Labels`).
- **Dependencies/integration:** Sandbox store + controller dual-path operations; defaults sandboxer from namespace label/default.
- **Risks/study notes:** Create is two-phase (store then controller); partial failures can leave metadata/controller skew if not handled externally.

## `sources/virtualization-containers/containerd/client/services.go`
- **Purpose:** Dependency injection surface for replacing client backends with in-memory or custom services.
- **Important symbols/config:** `services` struct, `ServicesOpt` setters, `WithInMemoryServices`.
- **Dependencies/integration:** Bridges plugin init context (`plugin.InitContext`) to client service fields, including service plugins and typed plugins.
- **Risks/study notes:** Missing plugin/service causes hard error during setup; map copies prevent direct aliasing for snapshotter maps.

## `sources/virtualization-containers/containerd/client/signals.go`
- **Purpose:** Stop-signal helpers for containers/images.
- **Important symbols/config:** `StopSignalLabel`, `GetStopSignal`, `GetOCIStopSignal`.
- **Dependencies/integration:** Reads container labels or OCI image config blob; uses moby signal parser.
- **Risks/study notes:** Invalid default signal string fails fast; unknown config media type is explicit error.

## `sources/virtualization-containers/containerd/client/snapshotter_opts_unix.go`
- **Purpose:** Unix snapshot option helpers for userns remap labels and fallback remap workflow.
- **Important symbols/config:** remap capabilities constants (`remap-ids`, `only-remap-ids`), `WithRemapperLabels`, `resolveSnapshotOptions`, `remappedSnapshot.ID`.
- **Dependencies/integration:** Snapshotter capability introspection, label parsing, possible slow chown remap fallback via `remapRootFS`.
- **Risks/study notes:** If snapshotter advertises `only-remap-ids` without host support, hard error suggests `slow_chown`; digest ID depends on sorted mapping stability.

## `sources/virtualization-containers/containerd/client/snapshotter_opts_windows.go`
- **Purpose:** Windows no-op snapshot option resolver.
- **Important symbols/config:** `resolveSnapshotOptions` returns original parent unchanged.
- **Dependencies/integration:** Build-tag split counterpart to Unix implementation.
- **Risks/study notes:** Any remap semantics are intentionally absent on Windows path.

## `sources/virtualization-containers/containerd/client/task.go`
- **Purpose:** Main task (init process) implementation: lifecycle, exec management, checkpointing, metrics, resize/IO/update.
- **Important symbols/config:** `Task`/`Status`/`TaskInfo`/`CheckpointTaskInfo`; `UnknownExitStatus`; checkpoint naming constants; helper `writeContent`.
- **Dependencies/integration:** Task RPC surface, container metadata/runtime options, snapshot diff creation, OCI index/image creation, tracing.
- **Risks/study notes:** Delete behavior has OS/runtime-specific branches (notably Windows); checkpoint logic has “path mode” returning empty image metadata object; pause/resume wrapping can fail mid-flow.

## `sources/virtualization-containers/containerd/client/task_opts.go`
- **Purpose:** Task creation/checkpoint/update/kill/delete option set.
- **Important symbols/config:** `WithRootFS`, `WithRuntimePath`, `WithTaskAPIEndpoint` (plus deprecated runc fields), restore/checkpoint path opts, `WithProcessKill`, `WithResources`, `WithAnnotations`.
- **Dependencies/integration:** Mutates `TaskInfo`/`CheckpointTaskInfo` and runtime v2 runc options, interacts with `decodeIndex` and checkpoint media type lookup.
- **Risks/study notes:** `WithTaskCheckpoint` depends on specific checkpoint media type in index; force-kill flow intentionally tolerates some NotFound/FailedPrecondition cases.

## `sources/virtualization-containers/containerd/client/task_opts_unix.go`
- **Purpose:** Unix-only task opts targeting runc behavior.
- **Important symbols/config:** `WithNoNewKeyring`, `WithNoPivotRoot`, `WithShimCgroup`, `WithUIDOwner`, `WithGIDOwner`.
- **Dependencies/integration:** All route through `TaskInfo.getRuncOptions`.
- **Risks/study notes:** These opts are runtime-format specific; misuse with non-runc option types will fail in `getRuncOptions`.

## `sources/virtualization-containers/containerd/client/transfer.go`
- **Purpose:** Generic source→destination transfer entrypoint using transfer proxy.
- **Important symbols/config:** `Client.Transfer`, `streamCreator`.
- **Dependencies/integration:** Acquires lease, then delegates to transfer proxy with streaming creator over current gRPC conn.
- **Risks/study notes:** Assumes valid connection-backed client path; service-injected alternatives may prefer `TransferService()` elsewhere.

