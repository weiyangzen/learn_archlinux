# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go

Source group: `group-037589-3cab0834f7fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/chmod.go`
- **Purpose:** EINTR-safe wrapper around `os.Chmod`.
- **Key symbols/config:** `Chmod(name, mode)` retries while `errors.Is(err, syscall.EINTR)`.
- **Dependencies/integration:** Uses stdlib `os`, `errors`, `syscall`; gives callers a more robust chmod in signal-heavy environments.
- **Risks/study notes:** Only handles EINTR; all other errors pass through unchanged.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/chtimes.go`
- **Purpose:** Cross-platform file timestamp setter with bounds checks.
- **Key symbols/config:** `Chtimes`; clamps `atime`/`mtime` to `[Unix(0,0), maxTime]`; then `os.Chtimes`; then platform hook `setCTime`.
- **Dependencies/integration:** Depends on `maxTime` from `init.go` and `setCTime` from OS-specific files.
- **Risks/study notes:** Out-of-range times are silently normalized to epoch, which may hide bad upstream metadata.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/chtimes_unix.go`
- **Purpose:** Unix implementation of create-time hook.
- **Key symbols/config:** `setCTime` is a no-op.
- **Dependencies/integration:** Selected by `!windows` build tag; satisfies shared API for `Chtimes`.
- **Risks/study notes:** Assumes Unix semantics where ctime behavior is not explicitly settable/needed here.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/chtimes_windows.go`
- **Purpose:** Windows create-time setter used by `Chtimes`.
- **Key symbols/config:** `setCTime(path, ctime)` opens file with `FILE_WRITE_ATTRIBUTES` and calls `SetFileTime` for creation time.
- **Dependencies/integration:** Uses `golang.org/x/sys/windows`; invoked after `os.Chtimes` in common path.
- **Risks/study notes:** Requires attribute-write access; errors on path encoding/open/SetFileTime are surfaced directly.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/errors.go`
- **Purpose:** Shared sentinel for unsupported platform operations.
- **Key symbols/config:** `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Returned by unsupported stubs (`xattrs`, `extattr`, `mknod`, `umask`, etc.).
- **Risks/study notes:** Generic message lacks per-feature detail.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/exitcode.go`
- **Purpose:** Extract/normalize process exit status from command errors.
- **Key symbols/config:** `GetExitCode(err)` expects `*exec.ExitError` + `syscall.WaitStatus`; `ProcessExitCode` falls back to `127`.
- **Dependencies/integration:** Used where command execution status needs shell-like numeric handling.
- **Risks/study notes:** Non-`exec.ExitError` collapses to 127 in `ProcessExitCode`; TODO notes fragile behavior.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/extattr_freebsd.go`
- **Purpose:** FreeBSD symlink-aware extattr get/set/list implementation.
- **Key symbols/config:** `ExtattrGetLink`, `ExtattrSetLink`, `ExtattrListLink`; namespace constants mapped from `unix`.
- **Dependencies/integration:** Uses `golang.org/x/sys/unix` raw extattr APIs and wraps errors as `os.PathError`.
- **Risks/study notes:** Manual packed-list parsing in `ExtattrListLink`; malformed kernel payload truncates parsing (breaks loop).

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go`
- **Purpose:** Non-FreeBSD fallback for extattr APIs.
- **Key symbols/config:** Namespace constants set to `0`; all extattr functions return `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Ensures compile-time API presence across OSes.
- **Risks/study notes:** Callers must branch on platform/support or handle runtime unsupported errors.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/init.go`
- **Purpose:** Initializes time upper bound used by `Chtimes`.
- **Key symbols/config:** `maxTime`; computed from `Timespec.Nsec` width (64-bit vs 32-bit).
- **Dependencies/integration:** Guards `os.Chtimes` undefined behavior for out-of-range timestamps.
- **Risks/study notes:** Assumes `Timespec.Nsec` size is a reliable proxy for effective time range.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/init_windows.go`
- **Purpose:** Initializes LCOW capability flag on Windows.
- **Key symbols/config:** package var `lcowSupported`; set if env `LCOW_SUPPORTED` is non-empty.
- **Dependencies/integration:** Used by `LCOWSupported()` and path defaults logic.
- **Risks/study notes:** Env-var gating is legacy/heuristic, not feature-detection by build number.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lchflags_bsd.go`
- **Purpose:** FreeBSD `lchflags` syscall wrapper plus file-flag constants.
- **Key symbols/config:** Many `UF_*`/`SF_*` constants; `Lchflags(path, flags)`.
- **Dependencies/integration:** Used by FreeBSD remove logic (`resetFileFlags`) to clear immutable flags.
- **Risks/study notes:** Raw syscall invocation; portability limited to FreeBSD build tag.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lchown.go`
- **Purpose:** EINTR-safe symlink ownership change.
- **Key symbols/config:** `Lchown(name, uid, gid)` loops on `syscall.EINTR`; wraps errors in `os.PathError`.
- **Dependencies/integration:** Common helper for metadata-preserving file operations.
- **Risks/study notes:** No context cancellation/backoff; pure retry on EINTR.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lcow_unix.go`
- **Purpose:** Non-Windows LCOW capability stub.
- **Key symbols/config:** `LCOWSupported() bool` always `false`.
- **Dependencies/integration:** Enables shared codepaths to compile and branch safely.
- **Risks/study notes:** None beyond expected stub behavior.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lcow_windows.go`
- **Purpose:** Windows LCOW capability accessor.
- **Key symbols/config:** `LCOWSupported()` returns initialized `lcowSupported`.
- **Dependencies/integration:** Used by `DefaultPathEnv` when platform mismatch implies Linux-on-Windows containers.
- **Risks/study notes:** Accuracy depends on initialization policy in `init_windows.go`.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lstat_unix.go`
- **Purpose:** Unix symlink-preserving stat wrapper.
- **Key symbols/config:** `Lstat(path)` calls `syscall.Lstat`, converts via `fromStatT`.
- **Dependencies/integration:** Bridges raw syscall structs to package `StatT`.
- **Risks/study notes:** Conversion correctness depends on per-OS `fromStatT` implementation.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/lstat_windows.go`
- **Purpose:** Windows `Lstat` adapter using `os.Lstat`.
- **Key symbols/config:** `Lstat(path)` -> `os.FileInfo` -> `fromStatT(&fi)`.
- **Dependencies/integration:** Mirrors Unix API shape with Windows-backed `StatT`.
- **Risks/study notes:** Inherits Windows `StatT` field limitations (UID/GID/dev unavailable).

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo.go`
- **Purpose:** Cross-platform memory stats data model.
- **Key symbols/config:** `MemInfo{MemTotal, MemFree, SwapTotal, SwapFree}`.
- **Dependencies/integration:** Populated by OS-specific `ReadMemInfo` implementations.
- **Risks/study notes:** Field semantics depend on platform-specific source interpretation.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo_freebsd.go`
- **Purpose:** FreeBSD+cgo memory/swap retrieval.
- **Key symbols/config:** `getMemInfo` via `vm.vmtotal`; `getSwapInfo` via `vm.nswapdev` + `vm.swap_info`; exported `ReadMemInfo`.
- **Dependencies/integration:** Uses C headers/struct sizes and `unix.Sysctl*`.
- **Risks/study notes:** Strong coupling to kernel struct layouts; cgo and sysctl availability required.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo_linux.go`
- **Purpose:** Linux memory/swap retrieval from `/proc/meminfo`.
- **Key symbols/config:** `ReadMemInfo` opens `/proc/meminfo`; `parseMemInfo` parses `kB` lines and converts with `units.KiB`.
- **Dependencies/integration:** Depends on procfs format and `github.com/docker/go-units`.
- **Risks/study notes:** Silently skips malformed/unexpected lines; may return zeroed fields if keys missing.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo_solaris.go`
- **Purpose:** Solaris+cgo memory/swap retrieval via `sysconf`, `kstat`, `swapctl`.
- **Key symbols/config:** C helpers `getPpKernel`, `allocSwaptable`; Go `ReadMemInfo`, `getSysSwap`.
- **Dependencies/integration:** Requires `-lkstat` and Solaris C APIs.
- **Risks/study notes:** Manual C memory management and API error surfaces increase complexity/risk.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo_unsupported.go`
- **Purpose:** Unsupported-platform fallback.
- **Key symbols/config:** `ReadMemInfo` returns `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Build-tag guard for non linux/windows/solaris/freebsd+cgo.
- **Risks/study notes:** Callers need graceful degradation path.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/meminfo_windows.go`
- **Purpose:** Windows memory stats via `GlobalMemoryStatusEx`.
- **Key symbols/config:** `memorystatusex` struct; lazy proc binding; `ReadMemInfo`.
- **Dependencies/integration:** Uses `golang.org/x/sys/windows` dynamic DLL/proc calls.
- **Risks/study notes:** On call failure returns empty `MemInfo` with `nil` error, which can mask failures.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/mknod.go`
- **Purpose:** Non-Windows/non-FreeBSD mknod helpers.
- **Key symbols/config:** `Mknod(path, mode, dev uint32)` and Linux-style `Mkdev(major, minor) uint32`.
- **Dependencies/integration:** Uses `unix.Mknod`; supports device node creation workflows.
- **Risks/study notes:** `Mkdev` bit packing assumes Linux dev encoding semantics.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/mknod_freebsd.go`
- **Purpose:** FreeBSD mknod variant.
- **Key symbols/config:** `Mknod(..., dev uint64)` and `Mkdev(... ) uint64`.
- **Dependencies/integration:** Aligns function signatures/types with FreeBSD syscall expectations.
- **Risks/study notes:** Comments mention Linux encoding; verify compatibility expectations in FreeBSD callers.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/mknod_windows.go`
- **Purpose:** Windows stubs for unsupported device-node APIs.
- **Key symbols/config:** `Mknod` returns `ErrNotSupportedPlatform`; `Mkdev` panics.
- **Dependencies/integration:** Compile-time API parity on Windows.
- **Risks/study notes:** `Mkdev` panic is hazardous if called without platform guards.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/path.go`
- **Purpose:** Default executable PATH selection with Windows container nuance.
- **Key symbols/config:** `defaultUnixPathEnv`; `DefaultPathEnv(platform string)`.
- **Dependencies/integration:** Uses `runtime.GOOS` and `LCOWSupported`.
- **Risks/study notes:** Empty PATH for Windows-on-Windows containers delegates fully to container image config.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/path_unix.go`
- **Purpose:** Non-Windows no-op path normalization shim.
- **Key symbols/config:** `CheckSystemDriveAndRemoveDriveLetter(path)` returns input unchanged.
- **Dependencies/integration:** Keeps cross-platform call sites uniform.
- **Risks/study notes:** None; intentionally trivial on Unix.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/path_windows.go`
- **Purpose:** Validate/normalize Windows paths, enforce system drive policy.
- **Key symbols/config:** Rejects bare `C:` and non-`C:` absolute drives; removes drive letter; `filepath.FromSlash`.
- **Dependencies/integration:** Used in path validation flows (e.g., copy semantics).
- **Risks/study notes:** Hardcoded `C:` assumption; custom system drive setups may be incompatible.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/process_unix.go`
- **Purpose:** Unix process liveness and termination helpers.
- **Key symbols/config:** `IsProcessAlive(pid)` via `kill(pid,0)` treating `EPERM` as alive; `KillProcess(pid)` sends `SIGKILL`.
- **Dependencies/integration:** Uses `golang.org/x/sys/unix`.
- **Risks/study notes:** `KillProcess` ignores errors; liveness check can race with process exit.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/rm.go`
- **Purpose:** Robust directory tree removal with retries, unmount handling, and FreeBSD flag reset hook.
- **Key symbols/config:** `EnsureRemoveAll(dir)`; retry maps (`notExistErr`, `exitOnErr`), `maxRetry=1000`; handles `EPERM`, `ENOENT`, `EBUSY`.
- **Dependencies/integration:** Uses `mount.RecursiveUnmount`, `mount.Unmount`, `IsEBUSY`, `resetFileFlags`, `logrus`.
- **Risks/study notes:** Potentially long retry loop; complex race/error-state logic; platform-specific semantics around mounts and immutable flags.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/rm_common.go`
- **Purpose:** Non-FreeBSD file-flag reset stub.
- **Key symbols/config:** `resetFileFlags` no-op.
- **Dependencies/integration:** Called by `EnsureRemoveAll` before retry after `EPERM`.
- **Risks/study notes:** On non-FreeBSD, `EPERM` due to immutable-like mechanisms won’t be remediated by this hook.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/rm_freebsd.go`
- **Purpose:** FreeBSD implementation to clear file flags recursively.
- **Key symbols/config:** `resetFileFlags(dir)` via `filepath.WalkDir` + `Lchflags(path, 0)`.
- **Dependencies/integration:** Enables `EnsureRemoveAll` to handle immutable flags.
- **Risks/study notes:** Walk aborts on first error; assumes clearing flags on all nodes is permitted.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_common.go`
- **Purpose:** Non-FreeBSD `platformStatT` placeholder.
- **Key symbols/config:** Empty `platformStatT`; `StatT.Flags()` returns `0`.
- **Dependencies/integration:** Keeps `StatT` API stable where file flags unsupported.
- **Risks/study notes:** Callers may misinterpret `0` as real value vs unsupported feature.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_darwin.go`
- **Purpose:** Darwin conversion from `syscall.Stat_t` to package `StatT`.
- **Key symbols/config:** `fromStatT` maps size/mode/uid/gid/rdev/`Mtimespec`.
- **Dependencies/integration:** Used by Unix `Stat`, `Fstat`, `Lstat`.
- **Risks/study notes:** No explicit `dev` mapping here (unlike Linux/FreeBSD), so filesystem ID may remain default.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_freebsd.go`
- **Purpose:** FreeBSD `StatT` conversion with file flags support.
- **Key symbols/config:** `platformStatT{flags}`; `Flags()` accessor; `fromStatT` maps `Flags` and `Dev`.
- **Dependencies/integration:** Enables FreeBSD-specific metadata handling downstream.
- **Risks/study notes:** Duplicate assignment `st.dev = s.Dev` (benign redundancy).

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_linux.go`
- **Purpose:** Linux `Stat_t` conversion and exported bridge.
- **Key symbols/config:** `fromStatT`; exported `FromStatT` for external package usage.
- **Dependencies/integration:** Referenced by archive/changes logic per comment.
- **Risks/study notes:** Linux-only export can create portability constraints for consumers.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_netbsd.go`
- **Purpose:** NetBSD `Stat_t` conversion.
- **Key symbols/config:** `fromStatT` maps core metadata + `Mtimespec`.
- **Dependencies/integration:** Part of Unix stat abstraction matrix.
- **Risks/study notes:** Similar to Darwin/OpenBSD variants; verify per-OS timespec field correctness when upgrading Go/syscall ABI.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_openbsd.go`
- **Purpose:** OpenBSD `Stat_t` conversion.
- **Key symbols/config:** `fromStatT` uses `Mtim`.
- **Dependencies/integration:** Supports shared Unix `StatT` API.
- **Risks/study notes:** Divergent timestamp field naming across BSDs is a maintenance hotspot.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_solaris.go`
- **Purpose:** Solaris `Stat_t` conversion.
- **Key symbols/config:** `fromStatT` maps fields including `Mtim`.
- **Dependencies/integration:** Used by generic Unix stat helpers.
- **Risks/study notes:** Solaris syscall struct compatibility should be watched across toolchain changes.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_unix.go`
- **Purpose:** Core Unix stat abstraction (`StatT`) + `Stat`/`Fstat` helpers.
- **Key symbols/config:** `StatT` fields/accessors (`Mode`, `UID`, `GID`, `Rdev`, `Size`, `Mtim`, `Dev`, `IsDir`); `Stat`; `Fstat`.
- **Dependencies/integration:** Relies on OS-specific `fromStatT`; includes `platformStatT` embedding for optional metadata.
- **Risks/study notes:** Uses raw syscall types/fields, so per-OS conversions must stay aligned.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/stat_windows.go`
- **Purpose:** Windows `StatT` model and `Stat` conversion path.
- **Key symbols/config:** `StatT` (mode/size/mtime), `UID/GID/Dev` hardcoded to `0`; `fromStatT(*os.FileInfo)`.
- **Dependencies/integration:** Backing implementation for Windows `Stat`/`Lstat`.
- **Risks/study notes:** Reduced metadata fidelity vs Unix; `fromStatT` takes pointer to interface (`*os.FileInfo`), unusual but functional.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/syncfs_linux.go`
- **Purpose:** Linux filesystem-level sync for path’s mount.
- **Key symbols/config:** `Syncfs(path)` opens path fd then `unix.Syncfs(fd)`.
- **Dependencies/integration:** More targeted than global sync; used when persistence guarantees needed.
- **Risks/study notes:** Requires opening target path; returns wrapped errors for open/sync separately.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/syncfs_unix.go`
- **Purpose:** Non-Linux Unix fallback sync.
- **Key symbols/config:** `Syncfs(path)` ignores `path`, calls global `unix.Sync()`.
- **Dependencies/integration:** Keeps API parity where `syncfs(2)` unavailable.
- **Risks/study notes:** Broader side effects/perf impact than Linux path-scoped sync.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/syncfs_windows.go`
- **Purpose:** Windows unsupported stub for syncfs behavior.
- **Key symbols/config:** `Syncfs` returns explicit error string.
- **Dependencies/integration:** Prevents silent no-op for unsupported primitive.
- **Risks/study notes:** Callers must handle unsupported error for cross-platform flows.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/syscall_unix.go`
- **Purpose:** Unix syscall utility shims.
- **Key symbols/config:** `Unmount(dest)` -> `unix.Unmount`; `CommandLineToArgv` returns single-element slice; `IsEBUSY` via `errors.Is(..., unix.EBUSY)`.
- **Dependencies/integration:** Used by remove/unmount and command parsing abstractions.
- **Risks/study notes:** Unix `CommandLineToArgv` is intentionally non-parsing; callers must not expect shell tokenization.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/syscall_windows.go`
- **Purpose:** Windows system helpers (OS version/SKU checks, argv parsing, win32k support, stubs).
- **Key symbols/config:** `GetOSVersion`, `IsWindowsClient`, `IsIoTCore`, `CommandLineToArgv`, `HasWin32KSupport`, `Unmount` no-op, `IsEBUSY` false.
- **Dependencies/integration:** Uses `x/sys/windows`, `logrus`, lazy DLL/proc loading; integrates licensing/feature gating logic.
- **Risks/study notes:** Relies on legacy APIs (`GetVersionExW`) and manifest behavior; `Unmount`/`IsEBUSY` stubs can hide semantic differences.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/umask.go`
- **Purpose:** Unix umask wrapper.
- **Key symbols/config:** `Umask(newmask)` returns previous mask with nil error.
- **Dependencies/integration:** Thin wrapper around `unix.Umask`.
- **Risks/study notes:** Process-global side effect; callers must coordinate in multithreaded contexts.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/umask_windows.go`
- **Purpose:** Windows unsupported stub for umask.
- **Key symbols/config:** `Umask` returns `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Cross-platform API compatibility.
- **Risks/study notes:** Comment indicates should not be on CLI path; runtime call indicates wrong codepath selection.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/utimes_freebsd.go`
- **Purpose:** FreeBSD symlink timestamp update via `utimensat(..., AT_SYMLINK_NOFOLLOW)`.
- **Key symbols/config:** `LUtimesNano(path, ts)` with raw `Syscall6`.
- **Dependencies/integration:** Complements `Chtimes` for link-specific metadata preservation.
- **Risks/study notes:** Assumes `ts[0]` exists (no length check); treats `ENOSYS` as non-fatal.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/utimes_linux.go`
- **Purpose:** Linux version of symlink timestamp update helper.
- **Key symbols/config:** Same `LUtimesNano` syscall pattern as FreeBSD.
- **Dependencies/integration:** Used when nofollow timestamp modification is required.
- **Risks/study notes:** Same `ts` length assumption and `ENOSYS` handling as FreeBSD variant.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/utimes_unsupported.go`
- **Purpose:** Unsupported-platform stub for `LUtimesNano`.
- **Key symbols/config:** Always returns `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Build-tag safety for non linux/freebsd targets.
- **Risks/study notes:** Callers must avoid assuming link timestamp mutability cross-platform.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/xattrs_darwin.go`
- **Purpose:** Darwin xattr get/set/list for symlink paths.
- **Key symbols/config:** errno aliases `E2BIG`, `ENOTSUP`; `Lgetxattr`, `Lsetxattr`, `Llistxattr`; dynamic buffer growth on `ERANGE`.
- **Dependencies/integration:** Uses `x/sys/unix`; wraps most syscall errors as `os.PathError`.
- **Risks/study notes:** `bytes.SplitSeq` implies newer Go API baseline; ensure toolchain compatibility.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/xattrs_freebsd.go`
- **Purpose:** FreeBSD xattr compatibility layer on top of extattr API.
- **Key symbols/config:** `namespaceMap`, `xattrToExtattr`, `Lgetxattr`, `Lsetxattr`, `Llistxattr`; defines `E2BIG/ENOTSUP/EOVERFLOW`.
- **Dependencies/integration:** Bridges Linux-style `namespace.attr` naming to FreeBSD namespaces.
- **Risks/study notes:** Flags in `Lsetxattr` unsupported (nonzero rejected); namespace parsing strict.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/xattrs_linux.go`
- **Purpose:** Linux symlink xattr get/set/list helpers.
- **Key symbols/config:** errno aliases; `Lgetxattr` (`ENODATA` => nil), `Lsetxattr`, `Llistxattr` with `ERANGE` resizing.
- **Dependencies/integration:** Uses `x/sys/unix`; wrapped errors include operation/path context.
- **Risks/study notes:** Similar parser/toolchain note re `bytes.SplitSeq`; repeated syscall loops should be reviewed for large attribute sets.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/system/xattrs_unsupported.go`
- **Purpose:** Stub xattr API for unsupported OSes.
- **Key symbols/config:** Placeholder errno constants set to zero-valued `syscall.Errno`; all functions return `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Preserves compile-time interface parity.
- **Risks/study notes:** Zero-valued errno aliases are not meaningful for comparisons; only useful as symbols.

