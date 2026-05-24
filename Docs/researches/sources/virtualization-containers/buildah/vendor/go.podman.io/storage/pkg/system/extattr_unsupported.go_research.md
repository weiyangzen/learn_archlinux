# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go

Source group: `group-028052-4133c3138214`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/chmod.go`
- **Purpose:** EINTR-safe wrapper for `os.Chmod`.
- **Important symbols/config:** `Chmod(name, mode)` retries while `errors.Is(err, syscall.EINTR)`.
- **Dependencies:** `os`, `errors`, `syscall`.
- **Integration role:** Hardens permission changes against interrupted syscalls.
- **Risks/study notes:** Only retries `EINTR`; all other errors propagate unchanged.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/chtimes.go`
- **Purpose:** Cross-platform file atime/mtime setter with range clamping.
- **Important symbols/config:** `Chtimes`; clamps times to `[Unix(0,0), maxTime]`; calls `setCTime` after `os.Chtimes`.
- **Dependencies:** `os`, `time`, package-global `maxTime`.
- **Integration role:** Unified timestamp update path used by higher layers needing safe time bounds.
- **Risks/study notes:** Out-of-range inputs are silently normalized to epoch; may hide caller bugs.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/chtimes_unix.go`
- **Purpose:** Unix implementation of create-time hook.
- **Important symbols/config:** `setCTime` is no-op on `!windows`.
- **Dependencies:** `time`.
- **Integration role:** Satisfies platform hook used by `Chtimes`.
- **Risks/study notes:** Assumes ctime semantics are sufficiently handled by mtime updates.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/chtimes_windows.go`
- **Purpose:** Windows-specific file create-time update.
- **Important symbols/config:** `setCTime(path, ctime)` opens handle with `FILE_WRITE_ATTRIBUTES` and calls `SetFileTime`.
- **Dependencies:** `golang.org/x/sys/windows`.
- **Integration role:** Completes Windows timestamp behavior after generic `os.Chtimes`.
- **Risks/study notes:** Handle open may fail on ACL/share constraints; only creation time set (not atime/mtime here).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/errors.go`
- **Purpose:** Shared sentinel error for unsupported platform operations.
- **Important symbols/config:** `ErrNotSupportedPlatform`.
- **Dependencies:** `errors`.
- **Integration role:** Common return path in `*_unsupported.go` shims.
- **Risks/study notes:** Message is generic; callers may need wrapping for context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/exitcode.go`
- **Purpose:** Extract process exit codes from command execution errors.
- **Important symbols/config:** `GetExitCode(err)`, `ProcessExitCode(err)` with fallback `127`.
- **Dependencies:** `os/exec`, `syscall`, `fmt`.
- **Integration role:** Normalizes process failure handling for command runners.
- **Risks/study notes:** Uses type assertions (`*exec.ExitError`, `syscall.WaitStatus`) and defaults to 127 on extraction failure.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/extattr_freebsd.go`
- **Purpose:** FreeBSD extended attributes on links via extattr syscalls.
- **Important symbols/config:** namespace constants; `ExtattrGetLink`, `ExtattrSetLink`, `ExtattrListLink`.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`, `os`.
- **Integration role:** Backend for FreeBSD xattr compatibility layer.
- **Risks/study notes:** Manual buffer sizing/parsing (length-prefixed list); malformed sizes are truncated by defensive break.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go`
- **Purpose:** Non-FreeBSD stubs for extattr APIs.
- **Important symbols/config:** namespace constants all `0`; all functions return `ErrNotSupportedPlatform`.
- **Dependencies:** package-local error.
- **Integration role:** Keeps API surface uniform across builds.
- **Risks/study notes:** Callers must branch by platform/capability.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/init.go`
- **Purpose:** Initialize max representable time for timestamp clamping.
- **Important symbols/config:** `maxTime` computed from `syscall.Timespec{}.Nsec` width.
- **Dependencies:** `syscall`, `time`, `unsafe`.
- **Integration role:** Supports `Chtimes` safe bounds.
- **Risks/study notes:** Relies on type-size heuristic for 32/64-bit timespec behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/init_windows.go`
- **Purpose:** Initialize LCOW capability flag from environment.
- **Important symbols/config:** `lcowSupported`, checks `LCOW_SUPPORTED` env var.
- **Dependencies:** `os`.
- **Integration role:** Feeds `LCOWSupported()` and path behavior on Windows.
- **Risks/study notes:** Env-flag based feature gate is coarse and potentially stale.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lchflags_bsd.go`
- **Purpose:** FreeBSD `lchflags` wrapper plus file-flag constants.
- **Important symbols/config:** UF_/SF_ constants; `Lchflags(path, flags)` via raw syscall.
- **Dependencies:** `golang.org/x/sys/unix`, `unsafe`.
- **Integration role:** Enables immutable-flag clearing in removal flows.
- **Risks/study notes:** Raw syscall path; incorrect flags can break mutability/deletion semantics.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lchown.go`
- **Purpose:** EINTR-safe `lchown` with path-aware error wrapping.
- **Important symbols/config:** `Lchown(name, uid, gid)` retry loop on `syscall.EINTR`.
- **Dependencies:** `syscall`, `os`.
- **Integration role:** Robust ownership changes, including symlink targets.
- **Risks/study notes:** Returns `os.PathError` for non-EINTR failures; behavior depends on permissions/capabilities.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lcow_unix.go`
- **Purpose:** Non-Windows LCOW capability response.
- **Important symbols/config:** `LCOWSupported() bool` always false.
- **Dependencies:** none.
- **Integration role:** Compile-time platform fallback.
- **Risks/study notes:** Intentional hard false outside Windows.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lcow_windows.go`
- **Purpose:** Windows LCOW capability accessor.
- **Important symbols/config:** `LCOWSupported()` returns initialized `lcowSupported`.
- **Dependencies:** package global from `init_windows.go`.
- **Integration role:** Used by Windows path/env decisions.
- **Risks/study notes:** Accuracy tied to environment initialization logic.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lstat_unix.go`
- **Purpose:** Unix `lstat` wrapper returning package `StatT`.
- **Important symbols/config:** `Lstat(path)` uses `syscall.Lstat` then `fromStatT`.
- **Dependencies:** `syscall`, `os`.
- **Integration role:** Symlink-aware metadata fetch for Unix.
- **Risks/study notes:** Error wrapped as `os.PathError`; platform-specific `fromStatT` determines fields.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/lstat_windows.go`
- **Purpose:** Windows `Lstat` via `os.Lstat`, mapped to local `StatT`.
- **Important symbols/config:** `Lstat(path)` then `fromStatT(&fi)`.
- **Dependencies:** `os`.
- **Integration role:** Keeps API parity with Unix variant.
- **Risks/study notes:** Windows `StatT` has reduced identity fields (UID/GID/Dev fixed values).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo.go`
- **Purpose:** Defines normalized memory/swap metrics struct.
- **Important symbols/config:** `MemInfo{MemTotal, MemFree, SwapTotal, SwapFree}`.
- **Dependencies:** none.
- **Integration role:** Shared return type for OS-specific `ReadMemInfo`.
- **Risks/study notes:** Semantics depend on each platform backend’s interpretation.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo_freebsd.go`
- **Purpose:** FreeBSD+cgo memory/swap data collection via sysctl/C structs.
- **Important symbols/config:** `getMemInfo`, `getSwapInfo`, `ReadMemInfo`.
- **Dependencies:** cgo headers, `golang.org/x/sys/unix`, `unsafe`, `fmt`, `errors`.
- **Integration role:** FreeBSD implementation of `ReadMemInfo`.
- **Risks/study notes:** Strong dependence on kernel struct sizes; mismatch checks are explicit and fail-fast.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo_linux.go`
- **Purpose:** Parse `/proc/meminfo` into `MemInfo`.
- **Important symbols/config:** `ReadMemInfo`, internal `parseMemInfo(reader)`; expects `kB` units and converts with `units.KiB`.
- **Dependencies:** `os`, `bufio`, `strings`, `strconv`, `io`, `github.com/docker/go-units`.
- **Integration role:** Linux memory stats source.
- **Risks/study notes:** Malformed/unknown lines are skipped silently; missing fields remain zero.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo_solaris.go`
- **Purpose:** Solaris+cgo memory and swap via `sysconf`, `kstat`, `swapctl`.
- **Important symbols/config:** C helpers (`getPpKernel`, swaptable alloc/free), `ReadMemInfo`, `getSysSwap`.
- **Dependencies:** cgo (`-lkstat`), `unsafe`, `fmt`.
- **Integration role:** Solaris backend for `ReadMemInfo`.
- **Risks/study notes:** Manual C memory management and struct bridging increase fragility; error composition may include unrelated `err` in one path.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo_unsupported.go`
- **Purpose:** Stub `ReadMemInfo` for unsupported OS/build combos.
- **Important symbols/config:** build tag excludes linux/windows/solaris/freebsd+cgo.
- **Dependencies:** package error.
- **Integration role:** Cross-platform compile completeness.
- **Risks/study notes:** Callers need graceful degradation.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/meminfo_windows.go`
- **Purpose:** Windows memory stats via `GlobalMemoryStatusEx`.
- **Important symbols/config:** `memorystatusex` struct; lazy proc lookup; `ReadMemInfo`.
- **Dependencies:** `golang.org/x/sys/windows`, `unsafe`.
- **Integration role:** Windows implementation of `ReadMemInfo`.
- **Risks/study notes:** On API call failure returns empty `MemInfo` with `nil` error, which can mask failures.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/mknod.go`
- **Purpose:** Non-Windows/non-FreeBSD node creation and device number packing.
- **Important symbols/config:** `Mknod(path, mode, dev uint32)`, `Mkdev(major, minor) uint32`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Device/special-file support in Unix-like environments.
- **Risks/study notes:** Bit packing assumes Linux-style device encoding.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/mknod_freebsd.go`
- **Purpose:** FreeBSD variant of `Mknod/Mkdev`.
- **Important symbols/config:** `Mknod(... dev uint64)`, `Mkdev(...) uint64`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Signature adaptation for FreeBSD ABI expectations.
- **Risks/study notes:** Same Linux-style `Mkdev` comment/packing may not reflect all BSD nuances.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/mknod_windows.go`
- **Purpose:** Windows stubs for unsupported node APIs.
- **Important symbols/config:** `Mknod` returns unsupported error; `Mkdev` panics.
- **Dependencies:** package error.
- **Integration role:** Explicitly blocks incompatible functionality on Windows.
- **Risks/study notes:** `Mkdev` panic is hazardous if called without OS gating.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/path.go`
- **Purpose:** Determine default `PATH` value by host/target context.
- **Important symbols/config:** `defaultUnixPathEnv`, `DefaultPathEnv(platform)`.
- **Dependencies:** `runtime`, `LCOWSupported`.
- **Integration role:** Sets exec search path defaults for container/process contexts.
- **Risks/study notes:** Windows behavior intentionally returns empty for Windows-on-Windows containers; surprising if caller expects non-empty default.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/path_unix.go`
- **Purpose:** Unix no-op implementation for Windows path validation helper.
- **Important symbols/config:** `CheckSystemDriveAndRemoveDriveLetter(path)` returns input.
- **Dependencies:** none.
- **Integration role:** API compatibility across OS.
- **Risks/study notes:** No validation on Unix by design.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/path_windows.go`
- **Purpose:** Validate/normalize Windows paths with system-drive constraint.
- **Important symbols/config:** rejects bare `C:` and non-`C:` absolute drive paths; strips drive letter; `filepath.FromSlash`.
- **Dependencies:** `fmt`, `filepath`, `strings`.
- **Integration role:** Security/consistency helper for path handling (e.g., copy operations).
- **Risks/study notes:** Hardcodes `C:` as system drive assumption.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/process_unix.go`
- **Purpose:** Basic Unix process liveness and termination helpers.
- **Important symbols/config:** `IsProcessAlive(pid)` via signal `0`; `KillProcess(pid)` sends `SIGKILL`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`.
- **Integration role:** Used in lifecycle/cleanup checks.
- **Risks/study notes:** PID reuse race possible; `KillProcess` ignores errors.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/rm.go`
- **Purpose:** Aggressive, retrying directory removal with unmount and immutability handling.
- **Important symbols/config:** `EnsureRemoveAll(dir)`; retries `os.RemoveAll`; `mount.RecursiveUnmount`; `resetFileFlags`; `IsEBUSY`; bounded retry map with sleep.
- **Dependencies:** `os`, `errors`, `syscall`, `time`, `fmt`, `logrus`, `go.podman.io/storage/pkg/mount`.
- **Integration role:** Critical cleanup primitive in storage teardown paths.
- **Risks/study notes:** Complex race/error handling; max retry per busy path is 1000; potential long waits and partial cleanup on persistent failures.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/rm_common.go`
- **Purpose:** Non-FreeBSD placeholder for file-flag reset.
- **Important symbols/config:** `resetFileFlags` no-op.
- **Dependencies:** none.
- **Integration role:** Keeps `EnsureRemoveAll` portable.
- **Risks/study notes:** EPERM due to immutable flags only remediated on FreeBSD.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/rm_freebsd.go`
- **Purpose:** FreeBSD implementation to clear file flags recursively.
- **Important symbols/config:** `resetFileFlags(dir)` walks tree, applies `Lchflags(path, 0)`.
- **Dependencies:** `filepath`, `io/fs`.
- **Integration role:** Enables deletion of immutable-flagged trees in `EnsureRemoveAll`.
- **Risks/study notes:** Walk errors abort process; flag reset applies to every entry.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_common.go`
- **Purpose:** Default platform extension for `StatT` without flags support.
- **Important symbols/config:** empty `platformStatT`; `Flags()` returns 0.
- **Dependencies:** none.
- **Integration role:** Shared fallback for non-FreeBSD builds.
- **Risks/study notes:** Consumers must treat `Flags()==0` as “unsupported or none”.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_darwin.go`
- **Purpose:** Darwin conversion from `syscall.Stat_t` to package `StatT`.
- **Important symbols/config:** `fromStatT` maps size/mode/uid/gid/rdev/`Mtimespec`.
- **Dependencies:** `syscall`.
- **Integration role:** OS-specific bridge used by `Stat/Lstat/Fstat`.
- **Risks/study notes:** No filesystem device field population shown here.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_freebsd.go`
- **Purpose:** FreeBSD stat conversion with flag support.
- **Important symbols/config:** `platformStatT{flags}`, `Flags()`, `fromStatT` including `Dev`, `Flags`.
- **Dependencies:** `syscall`.
- **Integration role:** Exposes FreeBSD file flags to callers.
- **Risks/study notes:** `st.dev` assigned twice (redundant but harmless).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_linux.go`
- **Purpose:** Linux stat conversion plus exported adapter.
- **Important symbols/config:** `fromStatT`, exported `FromStatT` for external package use.
- **Dependencies:** `syscall`.
- **Integration role:** Core Linux metadata translation, reused outside this package.
- **Risks/study notes:** Uses direct mode/dev fields; type conversions intentionally suppressed by nolint.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_netbsd.go`
- **Purpose:** NetBSD stat conversion.
- **Important symbols/config:** `fromStatT` with `Mtimespec`.
- **Dependencies:** `syscall`.
- **Integration role:** NetBSD compatibility for stat APIs.
- **Risks/study notes:** Minimal field set, no extra platform flags/dev extensions.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_openbsd.go`
- **Purpose:** OpenBSD stat conversion.
- **Important symbols/config:** `fromStatT` using `Mtim`.
- **Dependencies:** `syscall`.
- **Integration role:** OpenBSD stat support.
- **Risks/study notes:** Timespec field naming differs by OS; mapping handles that.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_solaris.go`
- **Purpose:** Solaris stat conversion.
- **Important symbols/config:** `fromStatT` with `Mtim`.
- **Dependencies:** `syscall`.
- **Integration role:** Solaris compatibility for metadata APIs.
- **Risks/study notes:** Similar minimal mapping as other BSD-like targets.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_unix.go`
- **Purpose:** Core Unix `StatT` type and `Stat/Fstat` wrappers.
- **Important symbols/config:** accessors (`Mode/UID/GID/Rdev/Size/Mtim/Dev/IsDir`), `Stat`, `Fstat`.
- **Dependencies:** `syscall`, `os`, `strconv`, `golang.org/x/sys/unix`.
- **Integration role:** Shared Unix metadata abstraction used across storage logic.
- **Risks/study notes:** Field semantics vary by OS-specific `fromStatT`; errors wrapped as `os.PathError`.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/stat_windows.go`
- **Purpose:** Windows `StatT` abstraction backed by `os.FileInfo`.
- **Important symbols/config:** `StatT` fields `mode/size/mtim`; `Stat`, `fromStatT`; UID/GID/Dev fixed to 0.
- **Dependencies:** `os`, `time`.
- **Integration role:** Windows-side compatibility layer for stat consumers.
- **Risks/study notes:** Reduced metadata fidelity versus Unix; identity fields non-informative.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/syncfs_linux.go`
- **Purpose:** Linux filesystem-local sync via `syncfs(2)`.
- **Important symbols/config:** `Syncfs(path)` opens path fd then `unix.Syncfs(fd)`.
- **Dependencies:** `golang.org/x/sys/unix`, `fmt`.
- **Integration role:** Durability helper targeted to specific filesystem.
- **Risks/study notes:** Fails if path cannot be opened; wraps errors with operation context.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/syncfs_unix.go`
- **Purpose:** Non-Linux Unix fallback sync.
- **Important symbols/config:** `Syncfs(path)` ignores path and calls global `unix.Sync()`.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Preserves API despite missing per-fs sync syscall.
- **Risks/study notes:** Broader side effect (all filesystems), not path-scoped.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/syncfs_windows.go`
- **Purpose:** Windows unsupported syncfs stub.
- **Important symbols/config:** `Syncfs` returns explicit error string.
- **Dependencies:** `errors`.
- **Integration role:** Signals unavailable feature on Windows.
- **Risks/study notes:** Callers should avoid assuming syncfs portability.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/syscall_unix.go`
- **Purpose:** Unix syscall helpers for unmount/error checks/argv handling.
- **Important symbols/config:** `Unmount(dest)`, `CommandLineToArgv` (single-element pass-through), `IsEBUSY`.
- **Dependencies:** `golang.org/x/sys/unix`, `errors`.
- **Integration role:** Shared utilities consumed by removal/mount code.
- **Risks/study notes:** `CommandLineToArgv` semantics intentionally unlike Windows parsing.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/syscall_windows.go`
- **Purpose:** Windows OS/version/product helpers and syscall compatibility methods.
- **Important symbols/config:** `OSVersion`, `GetOSVersion`, `IsWindowsClient`, `IsIoTCore`, `CommandLineToArgv`, `HasWin32KSupport`, Windows no-op `Unmount`, `IsEBUSY` false.
- **Dependencies:** `golang.org/x/sys/windows`, `unsafe`, `logrus`.
- **Integration role:** Windows-specific environment/capability detection and command-line parsing.
- **Risks/study notes:** Uses legacy APIs (`GetVersionExW`) with manifest caveats; some helpers return conservative defaults on failure.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/umask.go`
- **Purpose:** Unix umask wrapper.
- **Important symbols/config:** `Umask(newmask)` returns old mask, nil error.
- **Dependencies:** `golang.org/x/sys/unix`.
- **Integration role:** Allows callers to adjust creation mask via package API.
- **Risks/study notes:** Process-global side effect; caller must restore mask as needed.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/umask_windows.go`
- **Purpose:** Windows stub for unsupported umask.
- **Important symbols/config:** `Umask` returns `(0, ErrNotSupportedPlatform)`.
- **Dependencies:** package error.
- **Integration role:** Maintains API parity.
- **Risks/study notes:** Any shared code path must gate this on OS.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/utimes_freebsd.go`
- **Purpose:** FreeBSD symlink-aware nanosecond utime setter using `utimensat` with nofollow.
- **Important symbols/config:** `LUtimesNano(path, ts)` raw `Syscall6(SYS_UTIMENSAT, AT_SYMLINK_NOFOLLOW)`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`, `unsafe`.
- **Integration role:** Timestamp update on symlinks where higher-level APIs lack NOFOLLOW support.
- **Risks/study notes:** Returns nil on `ENOSYS` (feature absent), so caller may not detect no-op.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/utimes_linux.go`
- **Purpose:** Linux equivalent of symlink-aware `LUtimesNano`.
- **Important symbols/config:** same `utimensat` syscall pattern with `AT_SYMLINK_NOFOLLOW`.
- **Dependencies:** `golang.org/x/sys/unix`, `syscall`, `unsafe`.
- **Integration role:** Linux symlink timestamp handling.
- **Risks/study notes:** Same `ENOSYS` acceptance behavior as FreeBSD variant.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/utimes_unsupported.go`
- **Purpose:** Unsupported-platform stub for `LUtimesNano`.
- **Important symbols/config:** returns `ErrNotSupportedPlatform`.
- **Dependencies:** `syscall` (signature type).
- **Integration role:** API consistency.
- **Risks/study notes:** Requires OS-conditional caller behavior.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/xattrs_darwin.go`
- **Purpose:** Darwin xattr operations on links.
- **Important symbols/config:** errno aliases (`E2BIG`, `ENOTSUP`); `Lgetxattr`, `Lsetxattr`, `Llistxattr` with ERANGE resize loops.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `bytes`.
- **Integration role:** Darwin backend for xattr abstraction.
- **Risks/study notes:** Dynamic buffer growth handled; ENOATTR interpreted as missing attr (`nil,nil`).

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/xattrs_freebsd.go`
- **Purpose:** FreeBSD xattr shim over extattr namespaces.
- **Important symbols/config:** errno aliases including `EOVERFLOW`; `namespaceMap`; `xattrToExtattr`; `Lgetxattr/Lsetxattr/Llistxattr`.
- **Dependencies:** `golang.org/x/sys/unix`, `strings`, extattr functions in package.
- **Integration role:** Presents Linux-like xattr API using FreeBSD primitives.
- **Risks/study notes:** Flags for `Lsetxattr` unsupported (`ENOTSUP`); only `user.` and `system.` namespace prefixes accepted.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/xattrs_linux.go`
- **Purpose:** Linux xattr operations on links.
- **Important symbols/config:** errno aliases (`E2BIG`, `ENOTSUP`, `EOVERFLOW`); buffered `Lgetxattr/Llistxattr`; `Lsetxattr`.
- **Dependencies:** `golang.org/x/sys/unix`, `os`, `bytes`.
- **Integration role:** Primary xattr backend for Linux storage metadata.
- **Risks/study notes:** Missing attr returns `nil,nil` (`ENODATA`); buffer sizing loops robust against ERANGE.

### FILE: `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/system/xattrs_unsupported.go`
- **Purpose:** Stub xattr API for unsupported platforms.
- **Important symbols/config:** errno constants zero-valued; all functions return `ErrNotSupportedPlatform`.
- **Dependencies:** `syscall`.
- **Integration role:** Compile-time portability with explicit runtime unsupported behavior.
- **Risks/study notes:** Zero errno aliases are placeholders, not meaningful diagnostics.

