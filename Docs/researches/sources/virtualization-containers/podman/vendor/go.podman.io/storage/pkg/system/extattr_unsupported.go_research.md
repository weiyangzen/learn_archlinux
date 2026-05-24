# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go

Source group: `group-035781-8c67a62bfaca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/chmod.go`
- **Purpose:** EINTR-safe wrapper around `os.Chmod`.
- **Key symbols/config:** `Chmod(name, mode)` retries while `errors.Is(err, syscall.EINTR)`.
- **Dependencies/integration:** Used as a safer syscall boundary in callers that need robust metadata changes.
- **Risks/study notes:** Only retries EINTR; all other errors pass through unchanged.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/chtimes.go`
- **Purpose:** Safe timestamp update API with bounds checks and create-time hook.
- **Key symbols/config:** `Chtimes`, global `maxTime`, clamp to Unix epoch when out-of-range.
- **Dependencies/integration:** Calls `os.Chtimes` then platform `setCTime`.
- **Risks/study notes:** Out-of-range times are silently normalized to epoch (may hide caller bugs).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/chtimes_unix.go`
- **Purpose:** Unix `setCTime` no-op implementation.
- **Key symbols/config:** `//go:build !windows`, `setCTime` returns `nil`.
- **Dependencies/integration:** Satisfies `Chtimes` post-step on Unix.
- **Risks/study notes:** Assumes mtime update behavior is sufficient for Unix expectations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/chtimes_windows.go`
- **Purpose:** Explicitly set creation time on Windows.
- **Key symbols/config:** `setCTime(path, ctime)`, `CreateFile(FILE_WRITE_ATTRIBUTES)`, `SetFileTime`.
- **Dependencies/integration:** `golang.org/x/sys/windows`; invoked by `Chtimes`.
- **Risks/study notes:** Opens with backup semantics; failures can occur on permission/share constraints.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/errors.go`
- **Purpose:** Shared unsupported-platform sentinel error.
- **Key symbols/config:** `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Returned by many `*_unsupported.go` files.
- **Risks/study notes:** Coarse error (no operation-specific detail).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/exitcode.go`
- **Purpose:** Extract process exit status from command errors.
- **Key symbols/config:** `GetExitCode`, `ProcessExitCode`, fallback `127`.
- **Dependencies/integration:** `exec.ExitError` + `syscall.WaitStatus`.
- **Risks/study notes:** Non-`ExitError` becomes generic failure; TODO notes brittle behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/extattr_freebsd.go`
- **Purpose:** FreeBSD symlink-aware extended attribute CRUD.
- **Key symbols/config:** `ExtattrGetLink/SetLink/ListLink`, namespace constants.
- **Dependencies/integration:** `x/sys/unix` extattr syscalls, `unsafe`, `os.PathError` wrapping.
- **Risks/study notes:** Manual parsing of length-prefixed list; malformed kernel data is truncated by `break`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/extattr_unsupported.go`
- **Purpose:** Non-FreeBSD stubs for extattr APIs.
- **Key symbols/config:** namespace constants zeroed; all funcs return `ErrNotSupportedPlatform`.
- **Dependencies/integration:** Build-tag fallback.
- **Risks/study notes:** Callers must gate by platform/features.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/init.go`
- **Purpose:** Initialize time upper bound used by `Chtimes`.
- **Key symbols/config:** `maxTime` derived from `Timespec.Nsec` size (32/64-bit).
- **Dependencies/integration:** `syscall`, `unsafe`, `time`.
- **Risks/study notes:** Architecture/runtime assumption baked into init logic.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/init_windows.go`
- **Purpose:** Initialize LCOW feature flag from environment.
- **Key symbols/config:** package var `lcowSupported`, env `LCOW_SUPPORTED`.
- **Dependencies/integration:** consumed by `LCOWSupported()`.
- **Risks/study notes:** Env-based feature toggle is legacy and coarse.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lchflags_bsd.go`
- **Purpose:** FreeBSD file-flag constants and `lchflags` syscall wrapper.
- **Key symbols/config:** `UF_*`, `SF_*`, `Lchflags(path, flags)`.
- **Dependencies/integration:** raw `unix.Syscall(SYS_LCHFLAGS)`.
- **Risks/study notes:** Low-level syscall use; no path error wrapping.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lchown.go`
- **Purpose:** EINTR-safe `lchown` with path error context.
- **Key symbols/config:** retries `syscall.Lchown` while `EINTR`.
- **Dependencies/integration:** called where symlink ownership must be changed.
- **Risks/study notes:** Infinite loop impossible in practice but bounded only by kernel behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lcow_unix.go`
- **Purpose:** Unix stub for LCOW support query.
- **Key symbols/config:** `LCOWSupported() bool { return false }`.
- **Dependencies/integration:** Used by path/env logic.
- **Risks/study notes:** Explicitly disables cross-OS behavior on non-Windows.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lcow_windows.go`
- **Purpose:** Windows LCOW support query.
- **Key symbols/config:** returns `lcowSupported`.
- **Dependencies/integration:** depends on `init_windows.go`.
- **Risks/study notes:** Reflects environment at process start only.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lstat_unix.go`
- **Purpose:** Unix `Lstat` returning package `StatT`.
- **Key symbols/config:** `syscall.Lstat` + `fromStatT`.
- **Dependencies/integration:** normalizes OS-specific stat into common struct.
- **Risks/study notes:** Error wrapped as `os.PathError` with op `"Lstat"`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/lstat_windows.go`
- **Purpose:** Windows `Lstat` adapter via `os.Lstat`.
- **Key symbols/config:** converts `os.FileInfo` through Windows `fromStatT`.
- **Dependencies/integration:** parity with Unix API surface.
- **Risks/study notes:** No explicit path-error wrapping beyond `os.Lstat` behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo.go`
- **Purpose:** Cross-platform memory/swap DTO.
- **Key symbols/config:** `MemInfo{MemTotal, MemFree, SwapTotal, SwapFree}`.
- **Dependencies/integration:** populated by platform `ReadMemInfo`.
- **Risks/study notes:** Semantic differences across OS implementations.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo_freebsd.go`
- **Purpose:** FreeBSD+cgo memory/swap reader.
- **Key symbols/config:** `getMemInfo`, `getSwapInfo`, `ReadMemInfo`.
- **Dependencies/integration:** `unix.SysctlRaw/Uint32`, C structs (`vmtotal`, `xswdev`), `sysconf`.
- **Risks/study notes:** Sensitive to kernel struct sizes; hard-fails on mismatch.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo_linux.go`
- **Purpose:** Parse `/proc/meminfo` into `MemInfo`.
- **Key symbols/config:** `ReadMemInfo`, `parseMemInfo`, unit conversion via `go-units.KiB`.
- **Dependencies/integration:** tolerant line scanner; ignores malformed rows.
- **Risks/study notes:** Missing keys default to zero silently.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo_solaris.go`
- **Purpose:** Solaris+cgo memory/swap stats via `sysconf`, `kstat`, `swapctl`.
- **Key symbols/config:** C helpers `getPpKernel`, `allocSwaptable/freeSwaptable`; Go `ReadMemInfo`.
- **Dependencies/integration:** links `-lkstat`; subtracts kernel-locked pages from total.
- **Risks/study notes:** Mixed C/Go memory management; error reporting may include unrelated `err` in one branch.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo_unsupported.go`
- **Purpose:** Unsupported-platform stub for `ReadMemInfo`.
- **Key symbols/config:** build tag excludes linux/windows/solaris/freebsd+cgo.
- **Dependencies/integration:** returns `ErrNotSupportedPlatform`.
- **Risks/study notes:** Caller must handle absence of metrics cleanly.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/meminfo_windows.go`
- **Purpose:** Windows memory/swap stats using `GlobalMemoryStatusEx`.
- **Key symbols/config:** `memorystatusex`, lazy proc binding, `ReadMemInfo`.
- **Dependencies/integration:** `x/sys/windows` dynamic call.
- **Risks/study notes:** On API failure returns empty `MemInfo` with `nil` error, masking failures.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/mknod.go`
- **Purpose:** Non-Windows/non-FreeBSD node creation and Linux device encoding.
- **Key symbols/config:** `Mknod(path, mode, dev uint32)`, `Mkdev(major, minor) uint32`.
- **Dependencies/integration:** `unix.Mknod`; used for device/special file handling.
- **Risks/study notes:** Bit packing is Linux-specific; type width differs from FreeBSD variant.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/mknod_freebsd.go`
- **Purpose:** FreeBSD-specific `Mknod`/`Mkdev` signatures.
- **Key symbols/config:** `dev uint64`, `Mkdev(...) uint64`.
- **Dependencies/integration:** aligns with FreeBSD syscall expectations.
- **Risks/study notes:** Same bit-packing comment references Linux semantics; portability nuance.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/mknod_windows.go`
- **Purpose:** Windows stubs for node creation/device encoding.
- **Key symbols/config:** `Mknod` returns unsupported; `Mkdev` panics.
- **Dependencies/integration:** compile-time API parity.
- **Risks/study notes:** `Mkdev` panic is hazardous if called unexpectedly.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/path.go`
- **Purpose:** Compute default executable `PATH` for container context.
- **Key symbols/config:** `defaultUnixPathEnv`, `DefaultPathEnv(platform)`.
- **Dependencies/integration:** uses `runtime.GOOS` and `LCOWSupported`.
- **Risks/study notes:** Windows default empty unless LCOW cross-platform case.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/path_unix.go`
- **Purpose:** Unix no-op drive-letter validator.
- **Key symbols/config:** `CheckSystemDriveAndRemoveDriveLetter` returns input.
- **Dependencies/integration:** API compatibility with Windows path rules.
- **Risks/study notes:** Intentionally does no validation.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/path_windows.go`
- **Purpose:** Validate/sanitize Windows paths for system-drive policy.
- **Key symbols/config:** rejects bare `C:`, rejects non-`C:` absolute paths, strips drive letter.
- **Dependencies/integration:** `filepath`, `strings.EqualFold`.
- **Risks/study notes:** Hard-coded system drive as `C:`.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/process_unix.go`
- **Purpose:** Unix process liveness check and force-kill helper.
- **Key symbols/config:** `IsProcessAlive(pid)` via signal `0`; `KillProcess` with `SIGKILL`.
- **Dependencies/integration:** `x/sys/unix`.
- **Risks/study notes:** PID reuse race possible; liveness check not ownership-aware.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/rm.go`
- **Purpose:** Robust recursive deletion with retries, unmount handling, and FreeBSD flag reset hook.
- **Key symbols/config:** `EnsureRemoveAll`, retry maps (`notExistErr`, `exitOnErr`), `maxRetry=1000`.
- **Dependencies/integration:** `mount.RecursiveUnmount`, `mount.Unmount`, `IsEBUSY`, `resetFileFlags`.
- **Risks/study notes:** Retry loop can be long; broad best-effort behavior may mask root causes in noisy environments.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/rm_common.go`
- **Purpose:** Non-FreeBSD no-op immutable flag reset.
- **Key symbols/config:** `resetFileFlags(_ string) error { return nil }`.
- **Dependencies/integration:** called from `EnsureRemoveAll` on EPERM.
- **Risks/study notes:** EPERM remediation only effective on FreeBSD.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/rm_freebsd.go`
- **Purpose:** FreeBSD implementation to clear file flags before delete.
- **Key symbols/config:** `resetFileFlags(dir)` with `filepath.WalkDir` + `Lchflags(path, 0)`.
- **Dependencies/integration:** enables `EnsureRemoveAll` to handle immutable files.
- **Risks/study notes:** Walk stops on first error; may leave partially reset trees.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_common.go`
- **Purpose:** Non-FreeBSD extension for `StatT` with no extra fields.
- **Key symbols/config:** empty `platformStatT`, `Flags() uint32 { return 0 }`.
- **Dependencies/integration:** maintains uniform API across OSes.
- **Risks/study notes:** Callers must not assume flag support.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_darwin.go`
- **Purpose:** Darwin converter from `syscall.Stat_t` to `StatT`.
- **Key symbols/config:** maps `Mtimespec`, mode/uid/gid/rdev/size.
- **Dependencies/integration:** used by `Stat/Lstat/Fstat`.
- **Risks/study notes:** `dev` not populated here (zero default).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_freebsd.go`
- **Purpose:** FreeBSD converter including file flags and device ID.
- **Key symbols/config:** `platformStatT{flags}`, `Flags()`, `fromStatT`.
- **Dependencies/integration:** integrates with FreeBSD `Lchflags`/cleanup logic.
- **Risks/study notes:** `st.dev` assigned twice (benign redundancy).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_linux.go`
- **Purpose:** Linux stat converter plus exported compatibility helper.
- **Key symbols/config:** `fromStatT`, exported `FromStatT`.
- **Dependencies/integration:** `FromStatT` noted as used by `pkg/archive/changes`.
- **Risks/study notes:** Exported Linux-only API creates platform-conditional coupling.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_netbsd.go`
- **Purpose:** NetBSD `Stat_t` to `StatT` mapping.
- **Key symbols/config:** uses `Mtimespec`.
- **Dependencies/integration:** Unix stat abstraction.
- **Risks/study notes:** no filesystem `dev` population.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_openbsd.go`
- **Purpose:** OpenBSD `Stat_t` to `StatT` mapping.
- **Key symbols/config:** uses `Mtim`.
- **Dependencies/integration:** Unix stat abstraction.
- **Risks/study notes:** no `dev` mapping.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_solaris.go`
- **Purpose:** Solaris `Stat_t` conversion.
- **Key symbols/config:** maps `Mtim`.
- **Dependencies/integration:** Unix stat abstraction.
- **Risks/study notes:** no `dev` mapping.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_unix.go`
- **Purpose:** Core Unix `StatT` definition and `Stat/Fstat` accessors.
- **Key symbols/config:** getters (`Mode/UID/GID/...`), `IsDir` via `unix.S_IFDIR`.
- **Dependencies/integration:** relies on per-OS `fromStatT`; embeds `platformStatT`.
- **Risks/study notes:** field coverage varies by OS converter; consumers should avoid assuming all fields meaningful everywhere.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/stat_windows.go`
- **Purpose:** Windows `StatT` model and adapters from `os.FileInfo`.
- **Key symbols/config:** `UID/GID/Dev` hardcoded `0`; `IsDir` from `os.FileMode`.
- **Dependencies/integration:** `Stat`, Windows `Lstat` use `fromStatT`.
- **Risks/study notes:** POSIX identity/device semantics unavailable.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/syncfs_linux.go`
- **Purpose:** Linux filesystem-specific sync helper.
- **Key symbols/config:** open path O_RDONLY|O_CLOEXEC, then `unix.Syncfs(fd)`.
- **Dependencies/integration:** used where durability of specific mount is needed.
- **Risks/study notes:** requires openable path within target filesystem.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/syncfs_unix.go`
- **Purpose:** Non-Linux Unix fallback for sync behavior.
- **Key symbols/config:** ignores `path`; calls global `unix.Sync()`.
- **Dependencies/integration:** API-compatible with Linux variant.
- **Risks/study notes:** broader side effect (all filesystems), potentially expensive.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/syncfs_windows.go`
- **Purpose:** Windows unsupported stub.
- **Key symbols/config:** returns new error `"syncfs is not supported on Windows"`.
- **Dependencies/integration:** explicit failure path for callers.
- **Risks/study notes:** error type/message differs from package sentinel usage elsewhere.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/syscall_unix.go`
- **Purpose:** Unix syscall helpers: unmount, argv parsing fallback, EBUSY check.
- **Key symbols/config:** `Unmount`, `CommandLineToArgv`, `IsEBUSY`.
- **Dependencies/integration:** used by delete/retry flows and command handling abstraction.
- **Risks/study notes:** Unix `CommandLineToArgv` intentionally non-parsing (single argument).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/syscall_windows.go`
- **Purpose:** Windows-specific system helpers and capability checks.
- **Key symbols/config:** `OSVersion`, `GetOSVersion`, `IsWindowsClient`, `IsIoTCore`, `HasWin32KSupport`, Windows `CommandLineToArgv`.
- **Dependencies/integration:** `x/sys/windows`, `kernel32` procs, `logrus`; `modkernel32` shared with meminfo file.
- **Risks/study notes:** `Unmount` is no-op; version APIs can be manifest-sensitive; failures often downgraded to warnings.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/umask.go`
- **Purpose:** Unix `umask` wrapper.
- **Key symbols/config:** `Umask(newmask)` returns old mask + nil error.
- **Dependencies/integration:** `x/sys/unix`.
- **Risks/study notes:** Process-global side effect; caller must restore when needed.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/umask_windows.go`
- **Purpose:** Windows stub for unsupported `umask`.
- **Key symbols/config:** returns `(0, ErrNotSupportedPlatform)`.
- **Dependencies/integration:** keeps API shape cross-platform.
- **Risks/study notes:** callers must branch by platform or handle error.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/utimes_freebsd.go`
- **Purpose:** FreeBSD symlink-aware nanosecond timestamp update via `utimensat`.
- **Key symbols/config:** `LUtimesNano(path, ts)` with `AT_SYMLINK_NOFOLLOW`.
- **Dependencies/integration:** raw `unix.Syscall6`.
- **Risks/study notes:** treats `ENOSYS` as non-fatal (silent no-op on missing syscall support).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/utimes_linux.go`
- **Purpose:** Linux implementation identical in behavior to FreeBSD variant.
- **Key symbols/config:** `LUtimesNano` using `SYS_UTIMENSAT`.
- **Dependencies/integration:** used when preserving symlink timestamps.
- **Risks/study notes:** same `ENOSYS` silent-success behavior.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/utimes_unsupported.go`
- **Purpose:** Unsupported-platform stub for `LUtimesNano`.
- **Key symbols/config:** returns `ErrNotSupportedPlatform`.
- **Dependencies/integration:** build-tag fallback.
- **Risks/study notes:** time-preservation features may degrade on these OSes.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/xattrs_darwin.go`
- **Purpose:** Darwin xattr operations on symlinks.
- **Key symbols/config:** `Lgetxattr/Lsetxattr/Llistxattr`, exported errno aliases `E2BIG/ENOTSUP`.
- **Dependencies/integration:** `x/sys/unix`, `os.PathError`, `bytes.SplitSeq`.
- **Risks/study notes:** dynamic resize loop handles `ERANGE`; absent attr returns `nil,nil` (`ENOATTR`).

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/xattrs_freebsd.go`
- **Purpose:** FreeBSD xattr API implemented through extattr namespace mapping.
- **Key symbols/config:** `namespaceMap`, `xattrToExtattr`, `Lgetxattr/Lsetxattr/Llistxattr`.
- **Dependencies/integration:** bridges Linux-style `user.*`/`system.*` names to extattr calls.
- **Risks/study notes:** `flags` unsupported in `Lsetxattr` (`ENOTSUP`); invalid namespace format rejected.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/xattrs_linux.go`
- **Purpose:** Linux symlink xattr wrappers.
- **Key symbols/config:** same API trio as Darwin; `ENODATA` => missing attr.
- **Dependencies/integration:** `x/sys/unix`, `os.PathError`, `bytes.SplitSeq`.
- **Risks/study notes:** resilient to variable attr sizes via `ERANGE` reallocation.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/system/xattrs_unsupported.go`
- **Purpose:** Unsupported-platform stubs and placeholder errno constants.
- **Key symbols/config:** `E2BIG/ENOTSUP/EOVERFLOW` set to zero-valued `syscall.Errno`.
- **Dependencies/integration:** all xattr funcs return `ErrNotSupportedPlatform`.
- **Risks/study notes:** zero errno constants can mislead code that compares specific errno values on unsupported OSes.

