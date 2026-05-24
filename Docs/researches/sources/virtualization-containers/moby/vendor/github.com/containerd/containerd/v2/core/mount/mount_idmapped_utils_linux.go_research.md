# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/containerd/v2/core/mount/mount_idmapped_utils_linux.go

Source group: `group-033152-c5c64d153d85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `fuse_linux.go`
- **Purpose:** Linux FUSE detection/unmount helpers used by generic unmount flow.
- **Important symbols/config:** `fuseSuperMagic=0x65735546`; `isFUSE(dir)` via `unix.Statfs`; `unmountFUSE(target)` tries `fusermount3` then `fusermount`.
- **Dependencies:** `golang.org/x/sys/unix`, `os/exec`.
- **Integration role:** Called from Unix unmount path to prefer FUSE-native helpers before raw `umount(2)`.
- **Risks:** Helper binary availability/path differences; returns only last helper error; no stderr capture.

## `fuse_unsupported.go`
- **Purpose:** Non-Linux, non-Windows fallback stubs.
- **Important symbols/config:** Build tag `!linux && !windows`; `isFUSE` hardcoded `false`; `unmountFUSE` returns unsupported error.
- **Dependencies:** `fmt`.
- **Integration role:** Keeps cross-platform build consistent where FUSE logic is not implemented.
- **Risks:** Callers relying on FUSE-specific behavior get generic platform error only.

## `lookup_unix.go`
- **Purpose:** Resolve mount info for a path on Unix-like systems (non-Windows).
- **Important symbols/config:** `Lookup(dir)` canonicalizes path, queries `mountinfo.ParentsFilter`, picks longest matching `Mountpoint`.
- **Dependencies:** local `CanonicalizePath`, `github.com/moby/sys/mountinfo`.
- **Integration role:** Used by mount flows that need mount identity checks (e.g., ECHILD retry logic).
- **Risks:** Requires path to exist; ambiguous/empty results become hard errors.

## `lookup_unsupported.go`
- **Purpose:** Windows stub for `Lookup`.
- **Important symbols/config:** Build tag `windows`; returns `mount.Lookup is not implemented on GOOS/GOARCH`.
- **Dependencies:** `fmt`, `runtime`.
- **Integration role:** Explicitly blocks unsupported code paths at runtime on Windows.
- **Risks:** Any feature expecting `Lookup` on Windows must gate behavior elsewhere.

## `loopback_handler_linux.go`
- **Purpose:** `Handler` implementation for custom mount type `"loop"`.
- **Important symbols/config:** `LoopbackHandler()`, `loopbackHandler.Mount/Unmount`; uses `SetupLoop`, symlink mountpoint -> loop device, toggles loop autoclear.
- **Dependencies:** `SetupLoop`, `setLoopAutoclear`, `errdefs`, `containerd/log`.
- **Integration role:** Mount-manager plugin path for loop-backed device activation outside direct syscall mount flow.
- **Risks:** Symlink-based tracking is fragile if link manipulation fails; TODOs for readonly/direct-io not handled here.

## `losetup_linux.go`
- **Purpose:** Core loop-device attach/detach implementation for Linux.
- **Important symbols/config:** `LoopParams{Readonly,Autoclear,Direct}`; `SetupLoop`; `setupLoopDev`; `setLoopAutoclear`; `AttachLoopDevice`/`DetachLoopDevice`.
- **Dependencies:** `unix` ioctls, kernel version check (`pkg/kernelversion`), retry jitter (`internal/randutil`).
- **Integration role:** Shared primitive used by loop mount handler and `loop` mount option in Linux mount path.
- **Risks:** EBUSY retry detection is string-based (`"device or resource busy"`); kernel-version branch complexity; requires loop-control device permissions.

## `manager.go`
- **Purpose:** Defines mount activation management contracts and option model.
- **Important symbols/config:** Interfaces `Manager`, `Handler`, `Transformer`; structs `ActivateOptions`, `ActiveMount`, `ActivationInfo`; opts `WithTemporary`, `WithLabels`, `WithAllowMountType`.
- **Dependencies:** `context`, `time`.
- **Integration role:** API surface for higher-level orchestration of custom mount preparation + remaining system mounts.
- **Risks:** Interface-only file; behavior depends on implementations elsewhere (policy/race handling not visible here).

## `mount.go`
- **Purpose:** Core mount data model and common helpers.
- **Important symbols/config:** `Mount{Type,Source,Target,Options}`; `All`, `UnmountMounts`, `CanonicalizePath`, `ReadOnly`, `readonlyMounts`, `readonlyOverlay`, `ToProto`, `FromProto`, `HasBindMounts`.
- **Dependencies:** `continuity/fs`, containerd API `types`.
- **Integration role:** Canonical representation exchanged across snapshotters/runtime and OS-specific mount backends.
- **Risks:** `CanonicalizePath` requires existing path; readonly overlay rewriting assumes expected option layout.

## `mount_darwin.go`
- **Purpose:** Darwin mount stub.
- **Important symbols/config:** `(*Mount).mount` returns `errdefs.ErrNotImplemented`.
- **Dependencies:** `containerd/errdefs`.
- **Integration role:** Explicit platform gate for unsupported mount backend.
- **Risks:** Any Darwin use must rely on alternate mechanisms outside this package.

## `mount_freebsd.go`
- **Purpose:** FreeBSD mount implementation via external `mount(8)` command.
- **Important symbols/config:** Option-to-CLI translation; ECHILD retry loop (`retriesOnECHILD=10`); pre/post `Lookup` and compensating `unmount`.
- **Dependencies:** `os/exec`, `unix` (ECHILD), local `Lookup`, `unmount`.
- **Integration role:** Platform backend where Go syscall wrappers are insufficient.
- **Risks:** Shelling out adds environment/tooling dependency; ECHILD workaround may still leave uncertain intermediate state.

## `mount_idmapped_linux.go`
- **Purpose:** Parse idmap options and perform idmapped mount cloning on Linux.
- **Important symbols/config:** `parseIDMapping`, `parseIDMappingList`; `IDMapMount`, `IDMapMountWithAttrs`; `GetUsernsFD`.
- **Dependencies:** `unix.OpenTree/MountSetattr/MoveMount`, `syscall.SysProcIDMap`.
- **Integration role:** Enables UID/GID-shifted mounts for user namespace scenarios.
- **Risks:** Strict mapping format; kernel feature requirements; error messages reference target/source inconsistently in places.

## `mount_idmapped_utils_linux.go`
- **Purpose:** Create/pin a user namespace FD used for idmapped mounts.
- **Important symbols/config:** `getUsernsFD`, `pidfdWaitid`; starts `/proc/self/exe` with `CLONE_NEWUSER`, mappings, `PidFD`.
- **Dependencies:** `pkg/sys` (`SupportsPidFD`, `IgnoringEINTR`), `unix` pidfd/wait APIs.
- **Integration role:** Infrastructure helper consumed by idmapped mount setup.
- **Risks:** Requires pidfd-capable kernel; process lifecycle/ptrace behavior is subtle; failure windows around child liveness validation.

## `mount_linux.go`
- **Purpose:** Main Linux mount backend with overlay, FUSE helper, loop, propagation, and idmap handling.
- **Important symbols/config:** `mountOpt`; `parseMountOptions`; `mountAt`; `mountWithHelper`; `prepareIDMappedOverlay`; `compactLowerdirOption`; `getUnprivilegedMountFlags`; `allowedHelperBinaries`.
- **Dependencies:** `unix`, `moby/sys/userns`, `os/exec`, local loop/idmap/temp helpers, `containerd/log`.
- **Integration role:** Central execution path for most Linux mounts in containerd/moby vendored stack.
- **Risks:** Complex branching (overlay page-size limits, userns, remount semantics); thread/unshare logic in `mountAt` is sensitive; helper-command ECHILD workaround mirrors FreeBSD fragility.

## `mount_unix.go`
- **Purpose:** Unix unmount routines (`Unmount`, `UnmountAll`, `UnmountRecursive`) with retry behavior.
- **Important symbols/config:** Canonicalization + mount discovery via `mountinfo`; depth-first unmount ordering; `unmount` retries EBUSY up to 50x; optional FUSE helper first.
- **Dependencies:** `mountinfo`, `unix.Unmount`, local `isFUSE`/`unmountFUSE`.
- **Integration role:** Common teardown path used by temp mounts and general mount cleanup.
- **Risks:** `UnmountAll` treats `EINVAL` as success (can mask invalid-flag issues); FUSE helper errors are ignored if syscall unmount later succeeds.

## `mount_unsupported.go`
- **Purpose:** OpenBSD unsupported stubs for mount/unmount APIs.
- **Important symbols/config:** Build tag `openbsd`; all functions return `errdefs.ErrNotImplemented`.
- **Dependencies:** `containerd/errdefs`.
- **Integration role:** Compile-time platform fence.
- **Risks:** No degraded behavior; hard unsupported.

## `mount_windows.go`
- **Purpose:** Windows-layer mount/unmount backend plus CimFS option parsing helpers.
- **Important symbols/config:** `sourceStreamName`; `(*Mount).mount` for `"windows-layer"`; `GetParentPaths`; `Unmount/UnmountAll/UnmountRecursive`; CimFS constants and getters (`GetParentCimPaths`, `GetCimPath`, flags checks).
- **Dependencies:** `hcsshim`, `go-winio/bindfilter`, `windows` errors, JSON.
- **Integration role:** Integrates containerd mount model with Windows layer activation/preparation and bind filtering.
- **Risks:** Relies on ADS metadata for cleanup linkage; partial cleanup paths depend on deferred best-effort operations; mount type validation is strict.

## `mountinfo.go`
- **Purpose:** Re-export mount info type.
- **Important symbols/config:** `type Info = mountinfo.Info`.
- **Dependencies:** `github.com/moby/sys/mountinfo`.
- **Integration role:** Gives package-local stable alias used by `Lookup` and callers.
- **Risks:** Thin alias; behavior/versioning tied directly to external package.

## `temp.go`
- **Purpose:** Temporary mount lifecycle utilities with safety-focused cleanup.
- **Important symbols/config:** `WithTempMount`, `WithReadonlyTempMount`, `RemoveVolatileOption`, `RemoveIDMapOption`, `copyMounts`, `tempMountLocation`.
- **Dependencies:** `os`, local `All`/`UnmountMounts`/readonly transforms, `containerd/log`.
- **Integration role:** Common helper for short-lived mount access during unpack/inspection workflows.
- **Risks:** Uses `os.Remove` (not `RemoveAll`) to avoid data loss, but can leak dirs if unmount fails; option removal mutates copied slices only when needed.

## `temp_unix.go`
- **Purpose:** Unix-specific temp mount root management and cleanup sweep.
- **Important symbols/config:** `SetTempMountLocation` (mkdir + canonicalize), `CleanupTempMounts` (prefix-filter mounts, deepest-first unmount + remove, warnings accumulation).
- **Dependencies:** `mountinfo`, `sort`, local `UnmountAll`/`CanonicalizePath`.
- **Integration role:** Enables daemon startup/shutdown hygiene for leaked temp mounts.
- **Risks:** Prefix-based cleanup assumes dedicated temp root; returns warnings but may leave residuals.

## `temp_unsupported.go`
- **Purpose:** Windows no-op implementations for temp-mount admin APIs.
- **Important symbols/config:** `SetTempMountLocation` returns `nil`; `CleanupTempMounts` returns `(nil,nil)`.
- **Dependencies:** none.
- **Integration role:** Keeps API surface consistent across platforms where Unix cleanup logic is inapplicable.
- **Risks:** Silent no-op may hide expectations if callers assume cleanup actually occurred.

