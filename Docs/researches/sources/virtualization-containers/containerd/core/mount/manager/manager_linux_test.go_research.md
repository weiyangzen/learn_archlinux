# Research: sources/virtualization-containers/containerd/core/mount/manager/manager_linux_test.go

Source group: `group-028397-2b3f769de754`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/buckets.go`
- Purpose: Defines BoltDB schema keys and GC back-reference label keys for the mount manager package.
- Important symbols/configuration: `bucketKey*` byte-slice constants (`id`, `mounts`, `leases`, `active`, `system`, `labels`, etc.); GC label prefixes (`containerd.io/gc.bref.*`).
- Dependencies: No imports; consumed by manager/GC logic in other files.
- Integration role: Centralizes on-disk key names so read/write paths stay consistent across activate/deactivate/info/GC.
- Risks: Schema is largely convention-based; comment marks some fields as unused, so stale fields and migration drift are possible if writers/readers diverge.
- Study notes: The top block comment is the canonical schema map for `v1/<namespace>/...` and is essential for understanding all Bolt transactions in `manager.go`.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/format.go`
- Purpose: Implements `mountFormatter`, a transformer that template-expands mount `Source`, `Target`, and `Options` using prior active mounts.
- Important symbols/configuration: `formatCheck = "{{"` gate; template funcs `source(i)`, `target(i)`, `mount(i)`, `overlay(start,end)`.
- Dependencies: `text/template`, `strings`, `bytes`, `fmt`; containerd `mount` types.
- Integration role: Registered in `Activate()` transform map as `"format"` for mount types like `format/overlay` and similar prefix chains.
- Risks: Template parse/execute happens at runtime for each formatted field; malformed templates and index/range errors fail activation. `strings.Contains("{{")` is a simple trigger and may treat accidental braces as templates.
- Study notes: `overlay` supports forward and reverse ranges, joining mount points with `:` for overlay `lowerdir` style strings.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/format_test.go`
- Purpose: Unit tests for formatting behavior in `mountFormatter.Transform`.
- Important symbols/configuration: Covers empty/no-format/simple/source-target substitution and `overlay` variants (forward, reverse, single index).
- Dependencies: `testify/assert`; containerd `mount` package.
- Integration role: Validates template expansion semantics used by activation-time transform chain.
- Risks: No negative-path coverage (template parse errors, OOB indices, bad ranges), so error behavior is less guarded by tests.
- Study notes: Tests confirm options are copy-on-write only when formatting occurs.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/manager.go`
- Purpose: Core implementation of Bolt-backed mount lifecycle management (`Activate`, `Deactivate`, `Info`, `List`) plus GC collection/cleanup.
- Important symbols/configuration:  
  - Interface: `BoltManager` (`mount.Manager` + `metadata.Collector` + `Sync`).  
  - Options: `WithMountHandler`, `WithAllowedRoot`.  
  - Concurrency: `rwlock` (blocks GC vs activation), `activate` keyed lock (serialize same-name activate).  
  - Transform pipeline map: `"format"`, `"mkfs"`, `"mkdir"`.  
  - Persistent metadata: IDs (`NextSequence`), timestamps, labels, lease mapping.
- Dependencies: bbolt, containerd `mount`, `metadata`, `leases`, `gc`, `namespaces`, `errdefs`, `log`, internal `kmutex`, stdlib fs/path/sync/time.
- Integration role: Bridge between high-level activation requests and low-level mount operations, while persisting state for query/recovery and participating in metadata GC.
- Risks:
  - Potential panic in activation rollback defer: `lbkt.Cursor()` is called even if `lbkt == nil`.
  - Potential out-of-range access: `mountConv[firstSystemMount]` when `firstSystemMount == len(mounts)` and transforms exist.
  - `Deactivate` ignores return value from `abkt.ForEachBucket`, so read errors can be dropped.
  - Cleanup order relies on directory scanning behavior; ordering assumptions can be fragile.
  - Limits: system mounts explicitly capped at 255; active mount indexing also uses `byte(i)` with no explicit pre-check.
- Study notes:
  - Activation is two-phase DB write: create record first, perform mounts, then mark `active/system`; stale incomplete records are detected (missing `active` bucket) and cleaned.
  - Temporary mode can append a final bind system mount to expose the managed mount tree (used by `ctr images mount` style workflows).
  - GC `ActiveWithBackRefs` derives edges from label prefixes for container/content/image/snapshot resources.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/manager_linux_test.go`
- Purpose: Root-required integration tests for real Linux mount behavior (loopback, ext4, overlay, temporary activation path).
- Important symbols/configuration: `TestLoopbackMount`, `TestLoopbackOverlay` table, `TestTemporaryMountActivation`, `TestTemporaryOverlayMountActivation`, helper `initalizeBlockDevice`.
- Dependencies: `mkfs.ext4` external binary, root privileges, containerd `mount`, `fstest`, `namespaces`, `testutil`.
- Integration role: End-to-end validation that transform+handler orchestration produces usable system mounts and real filesystem contents.
- Risks: Environment-sensitive/flaky on systems lacking loop/overlay/kernel features or `mkfs.ext4`.
- Study notes: Temporary mode assertions verify returned `info.System` is a bind mount to an already-mounted manager-created directory.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/manager_test.go`
- Purpose: Unit and behavioral tests for manager semantics, GC integration, stale recovery, concurrency, info/list, and close behavior.
- Important symbols/configuration: `noopHandler`, `errOnceHandler`, `TestGC` multi-run scenarios, stale incomplete activation test, same-name concurrent activate test.
- Dependencies: bbolt, `testify`, containerd `metadata/gc/mount/namespaces`.
- Integration role: Guards contract-level behavior without requiring full Linux mount stacks for most cases.
- Risks:
  - Some setup activations in `TestGC` do not assert returned errors, which may hide failures.
  - TODOs indicate missing direct test coverage for `Deactivate` details and `Sync`.
- Study notes: Confirms per-name lock behavior (one activate succeeds, one gets `ErrAlreadyExists`) and validates stale bucket cleanup path.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/mkdir.go`
- Purpose: `mkdir` transformer that consumes `X-containerd.mkdir.*` mount options and ensures directories exist before subsequent mount steps.
- Important symbols/configuration: Option format `X-containerd.mkdir.path=<dir>[:mode[:uid:gid]]`; defaults mode `0700`, uid/gid current process.
- Dependencies: stdlib fs/path parsing; `errdefs`; containerd `mount`.
- Integration role: Registered as `"mkdir"` transform in activation pipeline, commonly for pre-creating overlay dirs.
- Risks:
  - Root resolution is prefix-based over a map; overlapping roots can be ambiguous.
  - Existing dir ownership checks/chown/chmod updates are not implemented (returns `ErrNotImplemented` in needed cases).
  - Option parser accepts only 1,2,4 split segments; unsupported forms error.
- Study notes: Successfully handled mkdir options are removed from `m.Options` so downstream mount sees only kernel-relevant options.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/mkdir_linux_test.go`
- Purpose: Linux test for `mkdir` transformer behavior and root confinement checks.
- Important symbols/configuration: Verifies created dir mode/uid/gid and failure when requested path is outside configured root map.
- Dependencies: `syscall.Stat_t`, namespaces/logtest, containerd `mount`.
- Integration role: Confirms transformer side effects on host filesystem match parsed option intent.
- Risks: Test validates uid/gid using current user values; it does not exercise unsupported chown/chmod mutation paths.
- Study notes: Outside-root request is expected to map to `ErrNotImplemented`, documenting current security boundary model.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/mkfs.go`
- Purpose: `mkfs` transformer that prepares a writable image file and formats it (`ext2/3/4` or `xfs`) based on `X-containerd.mkfs.*` options.
- Important symbols/configuration: Requires `X-containerd.mkfs.size`; optional `fs` (default `ext4`), `uuid`; supported binaries `mkfs.ext*` and `mkfs.xfs`.
- Dependencies: `exec.CommandContext`, `docker/go-units` for size parsing, containerd `mount`, `errdefs`, `log`.
- Integration role: Registered as `"mkfs"` transform; enables mount specs to request on-demand filesystem image creation before mount.
- Risks:
  - If source file already exists, filesystem validity is not verified yet (TODO).
  - External tool dependency and permissions can fail at runtime.
  - Same prefix-based root selection ambiguity as `mkdir`.
- Study notes: Transformer strips mkfs-specific options from mount options before returning.

### FILE: `sources/virtualization-containers/containerd/core/mount/manager/transformer.go`
- Purpose: Shared transformer helpers/constants for manager-specific mount option prefixes and mount-type rewriting.
- Important symbols/configuration: `prefixMkdir`, `prefixMkfs`; `typeTransformer` sets `m.Type` to stripped subtype before delegating.
- Dependencies: containerd `mount` interfaces.
- Integration role: Enables chained type prefixes like `format/overlay` or `mkdir/overlay` to be interpreted as transformer stack + final mount type.
- Risks: Minimal; correctness depends on upstream parsing order in `Activate`.
- Study notes: This wrapper is key to making transform prefixes transparent to downstream handlers/system mounts.

