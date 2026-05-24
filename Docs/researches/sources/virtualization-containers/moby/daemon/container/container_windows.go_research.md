# Research: sources/virtualization-containers/moby/daemon/container/container_windows.go

Source group: `group-032413-cc59f47a48b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/container/archive_windows.go`
- **Purpose:** Windows-specific path resolution/stat helpers for archive/cp-style access into container filesystems.
- **Important symbols/config:** `ResolvePath`, `StatPath`; enforces non-empty `Container.BaseFS`; uses `archive.CheckSystemDriveAndRemoveDriveLetter` and `archive.PreserveTrailingDotOrSeparator`.
- **Dependencies:** `github.com/moby/go-archive`, `os`, `filepath`, `containertypes.PathStat`.
- **Integration role:** Bridges container-absolute paths to host paths via `GetResourcePath`, then builds API-facing `PathStat` with symlink target normalized relative to container root.
- **Risks/study notes:** TOCTOU remains possible after symlink resolution; correctness depends on `GetResourcePath` scope guarantees and stable path components during later file operations.

## `sources/virtualization-containers/moby/daemon/container/attach_context.go`
- **Purpose:** Shared lifecycle context for attach sessions.
- **Important symbols/config:** `attachContext{mu, ctx, cancelFunc}`, `init()`, `cancel()`.
- **Dependencies:** `context`, `sync.Mutex`.
- **Integration role:** `Container.AttachContext()`/`CancelAttachContext()` use this to fan-out cancellation to all active attach calls.
- **Risks/study notes:** Thread-safe lazy init/reset pattern; cancel sets `ctx=nil`, allowing subsequent re-init for future attaches.

## `sources/virtualization-containers/moby/daemon/container/container.go`
- **Purpose:** Core container model plus persistence, path scoping, logging init, environment building, restart/attach/task integration.
- **Important symbols/config:** `Container` struct, `SecurityOptions`, constants `config.v2.json`, `hostconfig.json`, `defaultStopSignal`; methods like `FromDisk`, `CheckpointTo`, `GetResourcePath`, `StartLogger`, `CreateDaemonEnvironment`, `RestoreTask`.
- **Dependencies:** Broad daemon internals (`restartmanager`, `stream`, `logger`, `network`, `volume`, `libcontainerd`), containerd, OpenTelemetry, filesystem/path utilities.
- **Integration role:** Central nexus between on-disk config, in-memory state/view DB, runtime task handles, logging pipelines, and mount/secret/config path helpers.
- **Risks/study notes:**  
  - Heavy lock discipline assumptions (“callers must hold lock” in many methods).  
  - Path safety relies on `symlink.FollowSymlinkInScope`; comments explicitly warn about post-resolution changes.  
  - `toDisk`/`CommitInMemory` deep-copy via JSON may silently drop non-JSON fields by design.  
  - OS migration logic (`OS` deprecated -> `ImagePlatform`) is backward-compat critical.

## `sources/virtualization-containers/moby/daemon/container/container_test.go`
- **Purpose:** Unit tests for stop signal/timeout defaults, secret target path behavior, and log-path behavior for json/ring logger.
- **Important symbols/config:** `TestContainerStopSignal`, `TestContainerStopTimeout`, `TestContainerLogPathSetForJSONFileLogger`, `...RingLogger`.
- **Dependencies:** `gotest.tools/assert`, `jsonfilelog`.
- **Integration role:** Guards user-visible runtime defaults and logger path assignment contract.
- **Risks/study notes:** Focused tests; does not deeply validate logger cache/non-blocking buffer parsing edge cases.

## `sources/virtualization-containers/moby/daemon/container/container_unix.go`
- **Purpose:** Unix-specific container operations: network mount files, IPC/shm, secrets/config mounts, volume detach/unmount, resource updates, tmpfs/mountpoint projection.
- **Important symbols/config:** constants `defaultStopTimeout=10`, `containerSecretMountPath=/run/secrets`; methods `NetworkMounts`, `SecretMounts`, `UpdateContainer`, `DetachAndUnmount`, `TmpfsMounts`.
- **Dependencies:** SELinux label libs, mount/syscall, continuity `fs.CopyDir`, volume parser/mount types.
- **Integration role:** Implements platform behavior consumed by start/stop/cp/update flows.
- **Risks/study notes:**  
  - `UpdateContainer` has many conditional merges; conflict logic (NanoCPUs vs period/quota, memory vs memoryswap) is policy-sensitive.  
  - `DetachAndUnmount` best-effort unmount logs warnings and continues.  
  - Relabel/copy paths can fail by FS/SELinux capabilities; ENOTSUP is selectively ignored.

## `sources/virtualization-containers/moby/daemon/container/container_windows.go`
- **Purpose:** Windows-specific container operations for secrets/configs via internal mounts + symlinks, update restrictions, mountpoint projection.
- **Important symbols/config:** constants for `C:\...` mount roots; `defaultStopTimeout=30`; `CreateSecretSymlinks`, `CreateConfigSymlinks`, `UpdateContainer`.
- **Dependencies:** stdlib fs/path, `errdefs`.
- **Integration role:** Provides Windows parity where Unix semantics differ (single secret mount, no IPC mount behavior, restricted resource updates).
- **Risks/study notes:**  
  - Resource updates intentionally rejected on Windows (invalid parameter).  
  - Symlink creation requires path resolution and parent directory creation; failures are runtime-critical for swarm secrets/configs.

## `sources/virtualization-containers/moby/daemon/container/env.go`
- **Purpose:** Merge default env vars with overrides, including “unset” semantics.
- **Important symbols/config:** `ReplaceOrAppendEnvValues(defaults, overrides)`.
- **Dependencies:** `strings.Cut`.
- **Integration role:** Used by `CreateDaemonEnvironment` to produce final process env for container/exec.
- **Risks/study notes:** Mutates `defaults` slice in place; unsets represented transiently as empty strings then compacted.

## `sources/virtualization-containers/moby/daemon/container/env_test.go`
- **Purpose:** Validates env merge semantics and benchmarks scaling.
- **Important symbols/config:** `TestReplaceAndAppendEnvVars`, benchmark cases for 0/100/1000/10000 extra env entries.
- **Dependencies:** `crypto/rand`, `gotest.tools/assert`.
- **Integration role:** Confirms replace/append/unset behavior and rough performance profile.
- **Risks/study notes:** Random benchmark keys may include unusual bytes; useful for stress, less representative of production env key formats.

## `sources/virtualization-containers/moby/daemon/container/exec.go`
- **Purpose:** Execution-session model (`docker exec`) and in-memory tracking store.
- **Important symbols/config:** `ExecConfig`, `NewExecConfig`, `InitializeStdio`, `ExecStore` CRUD/list.
- **Dependencies:** containerd `cio`, daemon `stream`, `stringid`, `types.Process`.
- **Integration role:** Manages exec I/O wiring, lifecycle flags, and lookup of running/finished exec commands.
- **Risks/study notes:** `ExecStore.List()` order is map iteration order (non-deterministic); Windows stdin-close special case in `InitializeStdio`.

## `sources/virtualization-containers/moby/daemon/container/health.go`
- **Purpose:** Thread-safe wrapper around container health state and monitor stop channel.
- **Important symbols/config:** `Health` struct embedding `container.Health`; `OpenMonitorChannel`, `CloseMonitorChannel`, `Status`, `SetStatus`.
- **Dependencies:** `sync.Mutex`, containerd log.
- **Integration role:** Supports healthcheck monitor lifecycle and status reporting in container state/view.
- **Risks/study notes:** Closing monitor forces status to `Unhealthy` for compatibility; default empty status also maps to `Unhealthy`.

## `sources/virtualization-containers/moby/daemon/container/history.go`
- **Purpose:** Sort helper for container slices by creation time descending.
- **Important symbols/config:** `type History []*Container` with `Len/Less/Swap/sort`.
- **Dependencies:** `sort`.
- **Integration role:** Used by memory store `List()` for deterministic ordering.
- **Risks/study notes:** Simple comparator; equal timestamps preserve unstable order depending on sort behavior.

## `sources/virtualization-containers/moby/daemon/container/memory_store.go`
- **Purpose:** Non-transactional in-memory `Store` implementation.
- **Important symbols/config:** `memoryStore` map+RWMutex; methods `Add/Get/Delete/List/Size/First/ApplyAll`.
- **Dependencies:** `sync`.
- **Integration role:** Lightweight container registry abstraction, likely for daemon internals/tests where ACID snapshots are unnecessary.
- **Risks/study notes:** `ApplyAll` runs reducers concurrently per container; reducer must not mutate store structure (documented), and shared container mutations can race if reducer logic is unsafe.

## `sources/virtualization-containers/moby/daemon/container/memory_store_test.go`
- **Purpose:** Verifies basic memory store behavior and ordering/filter/apply semantics.
- **Important symbols/config:** tests for constructor, add/get/delete/list sort by `Created`, `First`, `ApplyAll`.
- **Dependencies:** `testing`, `time`.
- **Integration role:** Guards store contract conformance.
- **Risks/study notes:** `ApplyAll` test mutates container field but does not probe concurrency hazards.

## `sources/virtualization-containers/moby/daemon/container/monitor.go`
- **Purpose:** Cleanup/reset logic after container exit so container can restart safely.
- **Important symbols/config:** `Reset()`, `loggerCloseTimeout=10s`.
- **Dependencies:** containerd log, `time`.
- **Integration role:** Closes stdio/logging resources, recreates stdin pipe when needed, prevents leaked log copier goroutines.
- **Risks/study notes:** Timeout-based log copier shutdown may truncate logs; method assumes caller holds container lock.

## `sources/virtualization-containers/moby/daemon/container/mounts_unix.go`
- **Purpose:** Unix mount descriptor shape with extended propagation/recursive readonly flags.
- **Important symbols/config:** `Mount` struct fields (`Data`, `Propagation`, `NonRecursive`, etc.).
- **Dependencies:** none beyond package.
- **Integration role:** Shared mount DTO for runtime spec assembly on Unix paths.
- **Risks/study notes:** Field set differs from Windows; cross-platform code must branch carefully.

## `sources/virtualization-containers/moby/daemon/container/mounts_windows.go`
- **Purpose:** Windows mount descriptor shape.
- **Important symbols/config:** `Mount{Source, Destination, Writable}`.
- **Dependencies:** none beyond package.
- **Integration role:** Minimal mount DTO for Windows runtime integration.
- **Risks/study notes:** Lacks propagation/data flags; feature parity assumptions from Unix do not apply.

## `sources/virtualization-containers/moby/daemon/container/rwlayer.go`
- **Purpose:** Interface abstraction for container writable layer lifecycle.
- **Important symbols/config:** `RWLayer` with `Mount`, `Unmount`, `Metadata`.
- **Dependencies:** none beyond package.
- **Integration role:** Decouples container struct from concrete graphdriver/storage backend.
- **Risks/study notes:** Callers must balance mount/unmount reference counts per implementation contract.

## `sources/virtualization-containers/moby/daemon/container/state.go`
- **Purpose:** Container runtime state machine + waiter signaling + containerd handle references.
- **Important symbols/config:** `State` fields (`Running/Paused/Restarting/...`), `Wait`, `SetRunning/SetStopped/SetRestarting`, `SetRemovalError`, `State()`, `String()`.
- **Dependencies:** API container state enums, `go-units`, `libcontainerdtypes`.
- **Integration role:** Authoritative status source for API summaries, lifecycle transitions, waits, and restart/remove coordination.
- **Risks/study notes:**  
  - Requires strict lock usage around mutating operations.  
  - Waiter channels stored internally; misuse could leak waiters if transitions never happen and contexts are not canceled.  
  - Flags are intentionally non-exclusive; consumers must use `State()` precedence, not raw booleans alone.

## `sources/virtualization-containers/moby/daemon/container/state_test.go`
- **Purpose:** Tests state transitions, wait semantics, timeout behavior, and restart edge case regression.
- **Important symbols/config:** `TestStateRunStop`, `TestStateTimeoutWait`, `TestCorrectStateWaitResultAfterRestart`.
- **Dependencies:** `context`, `time`, API wait conditions.
- **Integration role:** Validates waiter notification correctness across lifecycle events and restart transitions.
- **Risks/study notes:** Covers key race-prone logic; does not exhaustively fuzz concurrent waiter registration/removal.

## `sources/virtualization-containers/moby/daemon/container/store.go`
- **Purpose:** Container store interface and functional types for filtering/reducing.
- **Important symbols/config:** `Store`, `StoreFilter`, `StoreReducer`.
- **Dependencies:** none beyond package.
- **Integration role:** Abstraction boundary enabling multiple backing stores (`memoryStore`, transactional view DB pattern nearby).
- **Risks/study notes:** `ApplyAll` contract leaves concurrency semantics to implementations; callers should assume potential parallel invocation.

## `sources/virtualization-containers/moby/daemon/container/view.go`
- **Purpose:** Transactional ACID in-memory read model (`ViewDB`) and query snapshots for container listing/lookup/name resolution.
- **Important symbols/config:** `Snapshot`, `ViewDB`, memdb schema/tables/indexers, `GetByPrefix`, `ReserveName/ReleaseName`, `transform`.
- **Dependencies:** `hashicorp/go-memdb`, daemon `errdefs`, API `container/network`.
- **Integration role:** Serves consistent query-facing projection decoupled from mutable live `Container` objects; supports fast ID-prefix and name lookups.
- **Risks/study notes:**  
  - Correctness depends on callers saving deep-copied immutable containers (explicitly documented).  
  - `transform` maps many fields and clones subsets; omissions or drift can cause API discrepancies.  
  - Prefix lookup deliberately errors on ambiguity; clients must handle conflict responses.

## `sources/virtualization-containers/moby/daemon/container/view_test.go`
- **Purpose:** Verifies ViewDB CRUD, snapshot isolation behavior, name reservation semantics, health propagation, and ID-prefix index behavior; includes benchmarks.
- **Important symbols/config:** `TestNames`, `TestTruncIndex`, `assertIndexGet`, `BenchmarkDBGetByPrefix*`.
- **Dependencies:** `gotest.tools`, containerd errdefs, uuid/stringid helpers.
- **Integration role:** Regression protection for query-plane consistency and naming/index contracts.
- **Risks/study notes:** Strong coverage of prefix conflict/delete behavior and snapshot immutability expectations; performance benchmarks focus on prefix lookups at varying cardinality.

