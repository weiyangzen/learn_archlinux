# Research: sources/virtualization-containers/containerd/core/mount/mount_idmapped_utils_linux.go

Source group: `group-028396-ecc40edd477c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/core/mount/fuse_linux.go`
- Purpose: Linux-specific FUSE detection/unmount helpers used by generic unmount flow.
- Important symbols/configuration: `fuseSuperMagic` (`statfs` magic), `isFUSE(dir)`, `unmountFUSE(target)` trying `fusermount3` then `fusermount`.
- Dependencies: `golang.org/x/sys/unix` (`Statfs`), `os/exec` (helper binaries).
- Integration role: Called from Unix unmount path to prefer FUSE helper semantics before raw `umount(2)`.
- Risks: Requires helper binaries in PATH; returns only last helper error; no stderr capture for diagnosis.
- Study notes: Compare with `mount_unix.go` TODO comment about ignored helper error handling.

### `sources/virtualization-containers/containerd/core/mount/fuse_unsupported.go`
- Purpose: Non-Linux/non-Windows fallback stubs for FUSE helpers.
- Important symbols/configuration: build tag `!linux && !windows`; `isFUSE` always `false`; `unmountFUSE` returns explicit unsupported error.
- Dependencies: `fmt` only.
- Integration role: Keeps cross-platform compile consistency for shared unmount code paths.
- Risks: Any platform-specific FUSE capability outside Linux is intentionally unavailable.
- Study notes: Behavior means fallback unmount logic won’t take FUSE-special path on these platforms.

### `sources/virtualization-containers/containerd/core/mount/lookup_linux_test.go`
- Purpose: Linux integration tests for mount lookup behavior across ext4/xfs/overlay/bind/subdir cases.
- Important symbols/configuration: `checkLookup`, `testLookup`, tests `TestLookupWithExt4/XFS/Overlay`; root-required; loopback device and real `mount`/`mkfs` commands.
- Dependencies: `continuity/testutil`, `continuity/testutil/loopback`, `os/exec`, `stretchr/testify`.
- Integration role: Validates `Lookup` chooses expected mountpoint/FSType in realistic kernel mount stacks.
- Risks: Environment-dependent (root, mkfs tools, filesystem support), so tests may skip often.
- Study notes: Good coverage for “longest matching mountpoint” behavior, including bind and nested path lookup.

### `sources/virtualization-containers/containerd/core/mount/lookup_unix.go`
- Purpose: Unix `Lookup` implementation using mountinfo parent filtering.
- Important symbols/configuration: `CanonicalizePath`, `mountinfo.GetMounts(mountinfo.ParentsFilter(resolvedDir))`, longest `Mountpoint` selection.
- Dependencies: `github.com/moby/sys/mountinfo`, local `Info` alias.
- Integration role: Core utility for mount operations/tests and ECHILD retry cleanup checks in mount helpers.
- Risks: Assumes longest string mountpoint equals best match; canonicalization fails if path missing.
- Study notes: Error messages include resolved path, useful for debugging namespace/path issues.

### `sources/virtualization-containers/containerd/core/mount/lookup_unsupported.go`
- Purpose: Windows stub for `Lookup`.
- Important symbols/configuration: build tag `windows`; returns error with GOOS/GOARCH.
- Dependencies: `fmt`, `runtime`.
- Integration role: Explicitly disables mountinfo-based lookup where unsupported.
- Risks: Callers must handle not-implemented error on Windows.
- Study notes: Keeps API surface consistent across platforms.

### `sources/virtualization-containers/containerd/core/mount/loopback_handler_linux.go`
- Purpose: Mount manager `Handler` for synthetic `"loop"` mount type via symlinked loop devices.
- Important symbols/configuration: `LoopbackHandler()`, `Mount` uses `SetupLoop(... Autoclear:true)` then symlink + `setLoopAutoclear(false)`; `Unmount` flips autoclear true then removes symlink.
- Dependencies: local losetup helpers, `errdefs`, `containerd/log`.
- Integration role: Plugin-style lifecycle wrapper around loop devices for manager-driven activation/deactivation.
- Risks: Symlink removal failure path is subtle; relies on autoclear toggling to avoid device reuse races.
- Study notes: `TODO` marks missing readonly/direct-io handling in handler-level options.

### `sources/virtualization-containers/containerd/core/mount/losetup_linux.go`
- Purpose: Linux loop device provisioning/teardown primitives.
- Important symbols/configuration: `LoopParams` (`Readonly`, `Autoclear`, `Direct`), `SetupLoop`, kernel>=5.8 `IoctlLoopConfigure` fast path, legacy `LOOP_SET_FD`+`SetStatus64` path, EBUSY retry with jitter.
- Dependencies: `x/sys/unix`, kernel version helper, internal `randutil`.
- Integration role: Used by direct mount path (`loop` option) and loopback handler/utility APIs (`AttachLoopDevice`, `DetachLoopDevice`).
- Risks: EBUSY detection is string-based; kernel/driver behavior differences across versions; loop fd lifecycle must be correct to honor autoclear semantics.
- Study notes: `setLoopAutoclear` is shared control point for race-sensitive cleanup behavior.

### `sources/virtualization-containers/containerd/core/mount/losetup_linux_test.go`
- Purpose: Root-only tests for loop setup semantics (RO/RW, autoclear true/false, attach/detach).
- Important symbols/configuration: `createTempFile`, tests for missing backing file failure, write behavior, autoclear eventual cleanup polling.
- Dependencies: `continuity/testutil`, `x/sys/unix`, `testify/require`.
- Integration role: Regression guard for kernel ioctl path correctness and cleanup timing.
- Risks: Timing-sensitive assertions (`Sleep`, retries) can be flaky under heavy load.
- Study notes: Autoclear test validates by inode match, not only device existence, which is stronger.

### `sources/virtualization-containers/containerd/core/mount/manager.go`
- Purpose: Defines mount activation abstraction and plugin interfaces.
- Important symbols/configuration: `Manager`, `Handler`, `Transformer`, `ActivateOptions`, `WithTemporary`, `WithLabels`, `WithAllowMountType`, `ActivationInfo`, `ActiveMount`.
- Dependencies: `context`, `time`.
- Integration role: Contracts for higher-level lifecycle orchestration separating “active custom mounts” vs remaining system mounts.
- Risks: Semantics rely on implementers; option interactions (`AllowMountTypes`, `Temporary`) can be complex without strict validation.
- Study notes: Key conceptual layer for plugins like loop/fuse/device activators.

### `sources/virtualization-containers/containerd/core/mount/mount.go`
- Purpose: Core cross-platform mount model and generic helpers.
- Important symbols/configuration: `Mount` struct, `All`, `UnmountMounts`, `CanonicalizePath`, `ReadOnly`, `readonlyMounts`, `readonlyOverlay`, proto converters, `HasBindMounts`.
- Dependencies: containerd API mount proto, continuity `fs.RootPath`.
- Integration role: Shared data model consumed by platform-specific `mount` implementations and temp-mount utilities.
- Risks: `readonlyMounts` mutates provided slice; overlay option rewriting depends on option format assumptions.
- Study notes: `isSkippedReadonlyOption` intentionally drops `uidmap/gidmap` for readonly temp overlay mounts.

### `sources/virtualization-containers/containerd/core/mount/mount_darwin.go`
- Purpose: Darwin mount method stub.
- Important symbols/configuration: `Mount.mount` returns `errdefs.ErrNotImplemented`.
- Dependencies: `containerd/errdefs`.
- Integration role: Explicit unsupported behavior instead of partial implementation.
- Risks: Any Darwin caller needs fallback/feature gating.
- Study notes: `HasBindMounts` already false on Darwin in `mount.go`.

### `sources/virtualization-containers/containerd/core/mount/mount_freebsd.go`
- Purpose: FreeBSD mount implementation via `mount(8)` command instead of syscall wrapper.
- Important symbols/configuration: argument ordering for `mount`; retries on `ECHILD` with lookup-before/after and cleanup unmount on ambiguous success.
- Dependencies: `os/exec`, `x/sys/unix`, local `Lookup`, `unmount`.
- Integration role: Platform bridge preserving retry/error semantics similar to Linux helper path.
- Risks: External command dependency; `ECHILD` retry logic still heuristic when mount state is ambiguous.
- Study notes: Mirrors shim-related signal handling workaround referenced by issue comment.

### `sources/virtualization-containers/containerd/core/mount/mount_idmapped_linux.go`
- Purpose: ID-mapped mount utilities for Linux user namespace remapping.
- Important symbols/configuration: parsing `uidmap/gidmap` strings, `IDMapMount`, `IDMapMountWithAttrs` using `OpenTree`/`MountSetattr`/`MoveMount`, `GetUsernsFD`.
- Dependencies: `x/sys/unix`, `syscall`, local `getUsernsFD`.
- Integration role: Used by Linux mount path for uid/gid remap and idmapped overlay preparation.
- Risks: Requires kernel/fs support; mapping parsing is strict and rejects negatives/invalid format.
- Study notes: `IDMapMountWithAttrs` supports extra `attrSet/attrClr`, enabling readonly idmapped clone usage.

### `sources/virtualization-containers/containerd/core/mount/mount_idmapped_linux_test.go`
- Purpose: Benchmarks and integration tests for userns FD creation and idmapped mount behavior.
- Important symbols/configuration: concurrent benchmark for `getUsernsFD`, kernel>=5.12 gating, writable/readonly checks, UID/GID translation verification.
- Dependencies: `x/sys/unix`, kernelversion helper, `continuity/testutil`, `testify/require`.
- Integration role: Regression coverage for remap correctness and mount attribute handling.
- Risks: Root + kernel/filesystem capability dependent; concurrency benchmark panics on errors.
- Study notes: Verifier checks actual `stat` ownership translation from container IDs to host IDs.

### `sources/virtualization-containers/containerd/core/mount/mount_idmapped_utils_linux.go`
- Purpose: Low-level creation of pinnable user namespace FD using reexec child + pidfd safety.
- Important symbols/configuration: `getUsernsFD`, `sys.SupportsPidFD`, `os.StartProcess` with `CLONE_NEWUSER`, `PidFD` capture, liveness checks via `PidfdSendSignal`, `pidfdWaitid`.
- Dependencies: containerd `pkg/sys`, `x/sys/unix`, `syscall`.
- Integration role: Supplies stable namespace fd consumed by ID-mapped mount operations.
- Risks: Highly kernel-feature dependent; subtle process lifecycle/race handling; error path correctness is critical.
- Study notes: Design explicitly mitigates pid reuse and keeps userns alive independent of child lifetime.

### `sources/virtualization-containers/containerd/core/mount/mount_linux.go`
- Purpose: Main Linux mount implementation with option parsing, helper dispatch, losetup, idmap, overlay lowerdir compaction, and propagation handling.
- Important symbols/configuration: `parseMountOptions`, `mountAt`, `mountWithHelper`, `prepareIDMappedOverlay`, `doPrepareIDMappedOverlay`, `getCommonDirectory`, `buildIDMappedPaths`, page-size guard, `X-containerd.*` rejection.
- Dependencies: `x/sys/unix`, `moby/sys/userns`, local loop/idmap/lookup/unmount/temp helpers, `os/exec`.
- Integration role: Central execution engine behind `Mount.Mount` on Linux.
- Risks: Complex branching and kernel-feature coupling; option length/chdir/idmap interactions are sensitive; helper command behavior may vary.
- Study notes: Strong compatibility logic for `ECHILD` retries and userns bind-remount flag preservation.

### `sources/virtualization-containers/containerd/core/mount/mount_linux_test.go`
- Purpose: Linux tests for helpers/utilities and integration behavior (FUSE helper, mountAt, recursive unmount, idmapped overlay prep, option filtering).
- Important symbols/configuration: tests for prefix/compaction/common-dir/path rewriting; `supportsIDMap`; cleanup-failure scenarios.
- Dependencies: root privileges, external binaries (`fuse-overlayfs`, `sleep`), `x/sys/unix`, kernel checks.
- Integration role: Broad regression suite around tricky edge-case logic in `mount_linux.go`.
- Risks: Heavy reliance on host capabilities and timing; some tests skip in constrained CI.
- Study notes: Includes regression tests for data-loss-sensitive cleanup and `X-containerd.*` option enforcement.

### `sources/virtualization-containers/containerd/core/mount/mount_test.go`
- Purpose: Platform-neutral unit tests for option-rewrite helpers.
- Important symbols/configuration: `TestReadonlyMounts`, `TestRemoveVolatileTempMount`, verifies copy-vs-mutate expectations.
- Dependencies: standard `testing`, `reflect`.
- Integration role: Guards mount-option transformation correctness used by temp readonly mounts.
- Risks: Focused on slice content; does not validate runtime mount syscall effects.
- Study notes: Explicitly checks original mounts stay unchanged for `RemoveVolatileOption`.

### `sources/virtualization-containers/containerd/core/mount/mount_unix.go`
- Purpose: Unix (non-Windows/OpenBSD) unmount implementations, including recursive unmount and retry handling.
- Important symbols/configuration: `UnmountRecursive`, internal `unmount`, `Unmount`, `UnmountAll`; FUSE-aware first attempt; retry loop on `EBUSY`.
- Dependencies: `moby/sys/mountinfo`, `x/sys/unix`, local FUSE helpers.
- Integration role: Core teardown path used across temp mounts and cleanup utilities.
- Risks: `EINVAL` squelched by `UnmountAll` can hide invalid-flag bugs; FUSE helper failure currently ignored (not fatal before syscall fallback).
- Study notes: Deduplicates mountpoints before deepest-first recursive unmount.

### `sources/virtualization-containers/containerd/core/mount/mount_unsupported.go`
- Purpose: OpenBSD unsupported stubs for mount/unmount APIs.
- Important symbols/configuration: build tag `openbsd`; all operations return `ErrNotImplemented`.
- Dependencies: `containerd/errdefs`.
- Integration role: Explicit platform boundary for unsupported lifecycle ops.
- Risks: Any caller expecting fallback behavior will fail.
- Study notes: Complements `HasBindMounts` gating and platform-specific files.

### `sources/virtualization-containers/containerd/core/mount/mount_windows.go`
- Purpose: Windows layer mount/unmount implementation (WCIFS/bind filter, HCS layer prep/activate, optional CimFS option utilities).
- Important symbols/configuration: mount type `"windows-layer"`, ADS `containerd.io-source`, `ParentLayerPathsFlag`, CimFS constants and option parsers, `GetParentPaths`, `Unmount`.
- Dependencies: `go-winio/bindfilter`, `hcsshim`, `x/sys/windows`, `containerd/log`.
- Integration role: Windows-specific backend for snapshot/layer mounting and metadata tracking.
- Risks: Many cleanup paths rely on deferred rollback; ADS and bindfilter behavior is NTFS/host-feature dependent.
- Study notes: Mount options include JSON-encoded lists; parsing failures return explicit errors.

### `sources/virtualization-containers/containerd/core/mount/mountinfo.go`
- Purpose: Re-export alias for mount metadata type.
- Important symbols/configuration: `type Info = mountinfo.Info`.
- Dependencies: `github.com/moby/sys/mountinfo`.
- Integration role: Keeps local package API stable while using upstream mountinfo struct.
- Risks: Upstream type changes propagate directly.
- Study notes: Used by `Lookup` and mount manager-facing data.

### `sources/virtualization-containers/containerd/core/mount/temp.go`
- Purpose: Temporary mount lifecycle helpers around callback execution.
- Important symbols/configuration: `WithTempMount`, `WithReadonlyTempMount`, `RemoveVolatileOption`, `RemoveIDMapOption`, `copyMounts`, `tempMountLocation`.
- Dependencies: local mount/unmount helpers, `containerd/log`.
- Integration role: Safe “mount/do work/unmount” wrapper used by higher-level workflows.
- Risks: Uses `os.Remove` (not `RemoveAll`) intentionally to avoid data loss on unmount failure, but may leak dirs.
- Study notes: Overlay `volatile`/`fsync=volatile` stripped for temp remount compatibility.

### `sources/virtualization-containers/containerd/core/mount/temp_unix.go`
- Purpose: Unix support for configuring and cleaning temporary mount root.
- Important symbols/configuration: `SetTempMountLocation` canonicalizes and stores global path; `CleanupTempMounts` prefix-scans mountinfo and unmounts deepest-first, collecting warnings.
- Dependencies: `moby/sys/mountinfo`, `os`, `sort`.
- Integration role: Operational cleanup hook for stale temp mounts.
- Risks: Global mutable `tempMountLocation`; warnings are accumulated but not fatal.
- Study notes: Canonicalization is required for `PrefixFilter` matching correctness.

### `sources/virtualization-containers/containerd/core/mount/temp_unsupported.go`
- Purpose: Windows no-op stubs for temp mount location/cleanup APIs.
- Important symbols/configuration: `SetTempMountLocation` returns nil; `CleanupTempMounts` returns nil,nil.
- Dependencies: none beyond package.
- Integration role: API compatibility where Unix mountinfo-based cleanup is inapplicable.
- Risks: No cleanup behavior on Windows via this path.
- Study notes: Windows mount lifecycle is handled by dedicated code in `mount_windows.go`.

