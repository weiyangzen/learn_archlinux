# Research: sources/virtualization-containers/containerd/plugins/snapshots/erofs/erofs_linux_test.go

Source group: `group-028613-75168706f285`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/snapshots/erofs/erofs.go`

**Purpose**
Implements the core EROFS snapshotter logic for containerd: snapshot lifecycle (`Prepare/View/Commit/Remove`), mount assembly, metadata transactions, and optional integrity features (fs-verity + dm-verity policy signaling).

**Important symbols/configuration**
- `SnapshotterConfig` + `Opt` (`WithOvlOptions`, `WithFsverity`, `WithImmutable`, `WithDmverityMode`, `WithDefaultSize`, `WithRemapIDs`): runtime behavior toggles.
- `NewSnapshotter`: validates config, checks support, initializes metastore and on-disk layout.
- `snapshotter` fields:
  - `defaultWritable` + `blockMode`: switches between directory upperdir vs loopback ext4 writable layer.
  - `dmverityMode`: `"auto"|"on"|"off"` policy gate.
  - `remapIDs`: enables idmapped overlay options from snapshot labels.
- Mount-path helpers: `upperPath`, `workPath`, `writablePath`, `layerBlobPath`, `fsMetaPath`.
- `mounts(...)`: central mount graph builder (EROFS lower mounts, optional fsmeta flattening, overlay compose).
- `applyDmverityPolicy`/`createErofsMount`: inject `X-containerd.dmverity=<path>` when metadata exists/policy requires.
- `createSnapshot`: transaction + tempdir staging + ownership remap/chown flow.
- `commitBlock`: fallback conversion when EROFS differ didn’t produce `layer.erofs`.
- `verifyFsverity`: enforces fs-verity on read path when feature enabled.

**Dependencies**
- containerd internals: `core/mount`, `core/snapshots`, `core/snapshots/storage`.
- integrity helpers: `internal/dmverity`, `internal/fsverity`.
- userns mapping: `internal/userns`.
- filesystem accounting: `continuity/fs`.
- error/logging: `errdefs`, `log`.

**Integration role**
Bridges snapshot metadata DB and runtime mount manager expectations:
- Produces mount specs with containerd-specific pseudo-options (`format/mkdir/overlay`, `X-containerd.*`).
- Assumes EROFS differ can generate `layer.erofs` (+ optional `.dmverity`), but supports conversion fallback.
- Coordinates ownership/mapping labels with overlay/idmap mount semantics.

**Risks**
- dm-verity mode `"on"` can break existing images lacking `.dmverity`; code returns explicit hard error.
- Fallback convert path (`commitBlock`) has multiple mount/unmount/cleanup branches; operationally fragile under I/O or mount failures.
- `setImmutable` failures are only warnings on commit; integrity intent may silently degrade.
- Active usage accounting scans upperdir only; block-mode accounting nuances may differ from perceived writable usage.
- ID-map behavior depends on labels correctness; malformed mappings fail snapshot creation.

**Study notes**
- Read `mounts(...)` and `createSnapshot(...)` together; they encode most behavioral branching.
- Track how `fsmeta.erofs` short-circuits lower layer expansion (`mountFsMeta`).
- dm-verity is policy/signaling here; actual device activation is delegated to mount handler.

---

## `sources/virtualization-containers/containerd/plugins/snapshots/erofs/erofs_linux.go`

**Purpose**
Linux-specific primitives used by core snapshotter: compatibility checks, inode immutable flag handling, EROFS conversion helper, and ownership probing.

**Important symbols/configuration**
- `defaultWritableSize = 0`: Linux default favors non-block-mode behavior unless configured otherwise.
- `FindErofs`: detects kernel EROFS support via `/proc/filesystems`.
- `checkCompatibility`: enforces `d_type` support and EROFS kernel availability.
- `setImmutable`: toggles `FS_IMMUTABLE_FL` via `FS_IOC_GETFLAGS/SETFLAGS`.
- `cleanupUpper`: unmounts stacked mounts at upper path.
- `convertDirToErofs`: invokes `erofsutils.ConvertErofs` then clears upperdir contents.
- `getParentOwnership`: retrieves uid/gid from `syscall.Stat_t`.

**Dependencies**
- `erofsutils` for image conversion.
- `mount.UnmountAll`, `continuity/fs.SupportsDType`, `plugin.ErrSkipPlugin`.
- `golang.org/x/sys/unix` ioctl calls.

**Integration role**
Provides Linux-only implementations behind shared function names used in `erofs.go` (build-tag split). Determines plugin viability and performs privileged filesystem operations needed for commit/removal paths.

**Risks**
- ioctl-based immutable flag ops may fail due to FS/kernel/capability constraints.
- Conversion cleanup removes all children under upperdir; unexpected layout assumptions could cause data loss if reused elsewhere.
- Compatibility failure causes plugin skip or init failure.

**Study notes**
- This file is the operational backend for abstract hooks in `erofs.go`; read both side-by-side.
- `plugin.ErrSkipPlugin` wrapping is intentional for plugin manager behavior.

---

## `sources/virtualization-containers/containerd/plugins/snapshots/erofs/erofs_linux_test.go`

**Purpose**
End-to-end and unit test coverage for Linux EROFS snapshotter features: base snapshotter suite, quota/block mode, fs-verity, tar-index differ path, dm-verity policy + integration, and fsmeta mounting behavior.

**Important symbols/configuration**
- `newSnapshotter(...)`: test factory with `mkfs.erofs` + kernel support gating.
- `TestErofs`, `TestErofsWithQuota`: runs generic snapshotter conformance.
- `TestErofsFsverity`: verifies enablement + tamper resistance expectation.
- `TestErofsDifferWithTarIndexMode`: validates differ apply + commit + view readback.
- dm-verity tests:
  - `TestDmverityModeValidation`
  - `TestApplyDmverityPolicy`
  - `TestDmverityEndToEnd` (includes mount manager + erofs mount handler activation/deactivation).
- `TestMountFsMeta`: verifies merged fsmeta option/device ordering logic.

**Dependencies**
- containerd testsuite, content/local store, differ/mount plugins, bbolt mount manager backend.
- `dmverity`, `fsverity`, `erofsutils`, `tartest`, `testutil`.
- `stretchr/testify` assertions.

**Integration role**
Acts as regression shield for cross-component contracts:
- Snapshotter ↔ differ (`layer.erofs`, `.dmverity` creation).
- Snapshotter ↔ mount handler (`X-containerd.dmverity` signaling and runtime mount behavior).
- Snapshotter internal metadata/mount assembly branches.

**Risks**
- Heavy root/kernel/tooling requirements make CI/environment-sensitive skips common.
- Some assertions rely on platform capabilities (dm-verity/fs-verity/tar-mode support), so feature drift may hide regressions behind skips.
- End-to-end tests are broad; failures may be multi-causal and harder to localize quickly.

**Study notes**
- `testDmverityEndToEndWithMode` is the best integration flow map.
- `TestMountFsMeta` documents expected parent/device ordering semantics clearly.

---

## `sources/virtualization-containers/containerd/plugins/snapshots/erofs/erofs_other.go`

**Purpose**
Non-Linux stub implementations to satisfy build and API surface while marking unsupported operations.

**Important symbols/configuration**
- Build tag: `//go:build !linux`.
- `defaultWritableSize = 64MiB` for non-Linux.
- `setImmutable` and `convertDirToErofs` return `errdefs.ErrNotImplemented`.
- Other helpers are no-op/sentinel (`checkCompatibility` nil, `cleanupUpper` nil, `getParentOwnership` unknown ids).

**Dependencies**
- Minimal: `context`, `errdefs`.

**Integration role**
Enables cross-platform compilation without pretending full functionality; core logic can branch on returned `ErrNotImplemented` (notably commit fallback behavior).

**Risks**
- Functional gaps are intentional; callers must handle `ErrNotImplemented` correctly.
- Silent no-op helpers (`cleanupUpper`, `checkCompatibility`) are acceptable for build portability but provide no runtime guarantees.

**Study notes**
- Key to understanding why some paths in `erofs.go` explicitly special-case `ErrNotImplemented`.
- Confirms EROFS snapshotter is effectively Linux-focused despite portable build.

