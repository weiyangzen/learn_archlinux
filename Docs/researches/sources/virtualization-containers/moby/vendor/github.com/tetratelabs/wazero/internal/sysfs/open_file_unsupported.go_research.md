# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unsupported.go

Source group: `group-034017-2eb241f2f819`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/adapter.go`
- **Purpose:** Adapts generic Go `fs.FS` into wazero `experimental/sys.FS`.
- **Important symbols/config:** `AdaptFS`, `OpenFile` -> `OpenFSFile`, `cleanPath` (strips leading `/`, `path.Clean`), `Lstat` currently aliases `Stat`; mutating ops return `ENOSYS`.
- **Dependencies/integration:** Uses Go `io/fs` plus wazero `experimental/sys` and `sys.Stat_t`; used when host provides only `fs.FS`.
- **Risks/study notes:** Symlink behavior is intentionally incomplete; `cleanPath` normalizes but does not enforce sandbox semantics alone.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/datasync_linux.go`
- **Purpose:** Linux `fdatasync` implementation.
- **Important symbols/config:** `datasync(*os.File) -> sys.Errno` via `syscall.Fdatasync`.
- **Dependencies/integration:** Linux-only fast data sync path used by `osFile.Datasync`.
- **Risks/study notes:** Metadata-only sync differences vs `fsync` are platform-dependent.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/datasync_unsupported.go`
- **Purpose:** Fallback `datasync` for non-Linux.
- **Important symbols/config:** Build tag `!linux`; delegates to `fsync`.
- **Dependencies/integration:** Preserves API where `fdatasync` is unavailable.
- **Risks/study notes:** Stronger-than-needed sync may cost performance.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/dir.go`
- **Purpose:** Normalizes `Readdir` errors to WASI-facing errno behavior.
- **Important symbols/config:** `adjustReaddirErr`, special-cases `io.EOF` => success, remaps `EINVAL/ENOTDIR` to `EBADF`.
- **Dependencies/integration:** Uses `dirError` validation logic from `file.go`.
- **Risks/study notes:** Error coercion trades precision for cross-platform consistency.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/dirfs.go`
- **Purpose:** Concrete FS rooted at an OS directory with read/write ops.
- **Important symbols/config:** `DirFS`, `dirFS.join`, `ensureTrailingPathSeparator`, syscall wrappers (`rename`, `rmdir`, `unlink`, `utimens`), symlink policy (`abs oldName` => `EPERM`).
- **Dependencies/integration:** Bridges WASI-like ops to `os.*` and platform helpers; `Readlink` normalizes output via `platform.ToPosixPath`.
- **Risks/study notes:** `join` is string concatenation with TODO on path enforcement; caller must ensure traversal safety.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/file.go`
- **Purpose:** Core wrappers for non-`osFile` file handles (`fsFile`, stdio wrapper) and shared file-operation helpers.
- **Important symbols/config:** `NewStdioFile`, `OpenFSFile`, `fsFile` methods (`Read/Pread/Seek/Readdir/Write/...`), `validate/fileError/dirError`, helpers (`read/pread/seek/write/pwrite`), `rewindDir`, fallback `chtimes`.
- **Dependencies/integration:** Central adapter for `fs.File` capability-based environments and preopens; used by `AdaptFS` and read-only wrappers.
- **Risks/study notes:** `Pread` seek fallback is stateful and can race with concurrent use; directory rewind relies on reopening by stored `name`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_unix.go`
- **Purpose:** Unix low-level file syscall helpers.
- **Important symbols/config:** `nonBlockingFileReadSupported=true`, `nonBlockingFileWriteSupported=true`, `rmdir`, `readFd`, `writeFd`.
- **Dependencies/integration:** Used by `osFile` for non-blocking fd I/O.
- **Risks/study notes:** Raw syscall path bypasses some Go runtime abstractions.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_unsupported.go`
- **Purpose:** Fallback for non-unix/non-windows platforms.
- **Important symbols/config:** Nonblocking support constants false; `readFd/writeFd` return `ENOSYS`.
- **Dependencies/integration:** Keeps buildability on niche OS targets.
- **Risks/study notes:** Feature gap is explicit; callers must handle `ENOSYS`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_windows.go`
- **Purpose:** Windows-specific fd/file/socket I/O helpers for non-blocking behavior.
- **Important symbols/config:** `readFd` uses `GetFileType` + `PeekNamedPipe`; `readSocket`/`writeSocket` use overlapped I/O; `nonBlockingFileWriteSupported=false`.
- **Dependencies/integration:** Supports `osFile.Read/Write` and TCP paths on Windows.
- **Risks/study notes:** Complex overlapped/cancel flow is easy to regress; semantics differ by handle type.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens.go`
- **Purpose:** Shared conversion of WASI timestamps to syscall timespec array.
- **Important symbols/config:** `timesToTimespecs` with `UTIME_OMIT` handling and `_UTIME_OMIT` marker.
- **Dependencies/integration:** Used by Linux/Darwin `utimens`/`futimens`.
- **Risks/study notes:** Correct omit semantics are critical for conformance tests.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_darwin.go`
- **Purpose:** Darwin implementations of path and fd timestamp updates.
- **Important symbols/config:** `_UTIME_OMIT=-2`, `utimens` via `syscall.UtimesNano`, `futimens` via libc trampoline call.
- **Dependencies/integration:** Depends on `syscall_syscall6` and assembly trampoline to call `libc futimens`.
- **Risks/study notes:** Relies on dynamic libc symbol and OS-version availability.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_darwin.s`
- **Purpose:** Assembly trampoline exporting `libc_futimens_trampoline_addr`.
- **Important symbols/config:** `libc_futimens_trampoline`, global addr data symbol.
- **Dependencies/integration:** Paired with Darwin Go wrapper for indirect syscall call.
- **Risks/study notes:** Low-level ABI glue; sensitive to symbol/link conventions.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_linux.go`
- **Purpose:** Linux timestamp ops including fd-based `futimens` via `utimensat`.
- **Important symbols/config:** `_UTIME_OMIT=unix.UTIME_OMIT`, custom `utimensat` allowing NUL path pointer.
- **Dependencies/integration:** Used by `osFile.Utimens`.
- **Risks/study notes:** Syscall pointer arguments are delicate; test around omit cases.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_unsupported.go`
- **Purpose:** Fallback timestamp support on unsupported OSes.
- **Important symbols/config:** `utimens` uses `chtimes`; `futimens` returns `ENOSYS`.
- **Dependencies/integration:** Keeps API surface while acknowledging precision/portability limits.
- **Risks/study notes:** No nanosecond-precise fd timestamp updates.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_windows.go`
- **Purpose:** Windows timestamp handling for path and handle.
- **Important symbols/config:** `futimens` maps omit to `nil` `Filetime` and calls `SetFileTime`; helper converters.
- **Dependencies/integration:** Used by `osFile.Utimens`.
- **Risks/study notes:** Directory handles may return access errors; omit semantics rely on `nil` filetimes.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_unix.go`
- **Purpose:** Extract inode from Unix file metadata.
- **Important symbols/config:** `inoFromFileInfo` accepts `*sys.Stat_t` or `*syscall.Stat_t`.
- **Dependencies/integration:** Used by directory listing paths to populate `Dirent.Ino`.
- **Risks/study notes:** Falls back to zero inode when type assertion fails.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_unsupported.go`
- **Purpose:** Minimal inode extraction fallback.
- **Important symbols/config:** Only checks `*sys.Stat_t`.
- **Dependencies/integration:** Non-unix/non-windows compatibility.
- **Risks/study notes:** Likely sparse inode availability.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_windows.go`
- **Purpose:** Windows inode resolution for directory entries.
- **Important symbols/config:** Uses `info.Sys()` when possible, else `lstat(path.Join(dirPath, name))`.
- **Dependencies/integration:** Complements `readdir` on Windows where inode often missing.
- **Risks/study notes:** Needs `dirPath`; FS-backed files without real path cannot provide inode reliably.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_unix.go`
- **Purpose:** Unix non-blocking flag helpers.
- **Important symbols/config:** `setNonblock` via `syscall.SetNonblock`; `isNonblock` checks `O_NONBLOCK` flag.
- **Dependencies/integration:** Used by `osFile.SetNonblock/IsNonblock`.
- **Risks/study notes:** Flag state in struct must stay consistent with fd state.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_unsupported.go`
- **Purpose:** Stub non-blocking support.
- **Important symbols/config:** `setNonblock` returns `ENOSYS`; `isNonblock=false`.
- **Dependencies/integration:** Unsupported platforms.
- **Risks/study notes:** Callers must degrade gracefully.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_windows.go`
- **Purpose:** Windows non-blocking helpers for file wrappers.
- **Important symbols/config:** `setNonblock` syscall is effectively no-op; `isNonblock` valid only for named pipes plus flag bit.
- **Dependencies/integration:** Gates non-blocking read path in `osFile`.
- **Risks/study notes:** Semantics differ from Unix; misleading success possible.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/oflag.go`
- **Purpose:** Convert wazero `Oflag` to `os.OpenFile` flags.
- **Important symbols/config:** `toOsOpenFlag`, handles access mode and common bits, then `withSyscallOflag`.
- **Dependencies/integration:** Shared by all `openFile` implementations.
- **Risks/study notes:** Correct bit mapping is central to WASI conformance.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_bsd.go`
- **Purpose:** BSD-specific syscall flag extension.
- **Important symbols/config:** `supportedSyscallOflag = O_DIRECTORY|O_NOFOLLOW|O_NONBLOCK`, `withSyscallOflag`.
- **Dependencies/integration:** Complements `toOsOpenFlag`.
- **Risks/study notes:** Missing `O_DSYNC/O_RSYNC` by platform limitations.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_darwin.go`
- **Purpose:** Darwin syscall open-flag extension.
- **Important symbols/config:** Supports `O_DIRECTORY|O_DSYNC|O_NOFOLLOW|O_NONBLOCK`.
- **Dependencies/integration:** Used through `toOsOpenFlag`.
- **Risks/study notes:** `O_RSYNC` unavailable on Darwin.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_supported.go`
- **Purpose:** Open-flag extension for Linux/NetBSD/OpenBSD/Solaris.
- **Important symbols/config:** Adds `O_DIRECTORY|O_DSYNC|O_NOFOLLOW|O_NONBLOCK|O_RSYNC`.
- **Dependencies/integration:** Main Unix-like path.
- **Risks/study notes:** OS flag availability determines behavioral parity.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unix.go`
- **Purpose:** Unix `openFile` wrapper using `os.OpenFile`.
- **Important symbols/config:** Returns `(*os.File, sys.Errno)` and preserves real-path hiding for higher layers.
- **Dependencies/integration:** Base open path for non-Windows.
- **Risks/study notes:** Depends on prior flag translation correctness.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unsupported.go`
- **Purpose:** No-op syscall-flag extension for unsupported OSes.
- **Important symbols/config:** `supportedSyscallOflag=0`, `withSyscallOflag` passthrough.
- **Dependencies/integration:** Build compatibility shim.
- **Risks/study notes:** Advanced open semantics unavailable.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_windows.go`
- **Purpose:** Windows open path with WASI-compatible errno normalization and custom `CreateFile` flow.
- **Important symbols/config:** `openFile`, `supportedSyscallOflag=O_NONBLOCK`, `isSymlink`, custom `open` (share-delete, access/creation mapping).
- **Dependencies/integration:** Critical for Windows behavior parity with Unix/WASI tests.
- **Risks/study notes:** Dual-open strategy and errno rewrites are subtle; dangling symlink handling is specialized.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/osfile.go`
- **Purpose:** Full-featured wrapper around `*os.File` implementing wazero `fsapi.File`.
- **Important symbols/config:** `osFile` struct, reopen logic for append/dir refresh, non-blocking read/write branches, `Poll`, `Sync/Datasync/Utimens`, cached stat fields.
- **Dependencies/integration:** Main concrete file implementation returned by `OpenOSFile`.
- **Risks/study notes:** Reopen+`checkSameFile` handles races but can fail under file replacement; closed-state and error coercion are central correctness points.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll.go`
- **Purpose:** Shared poll entrypoint for supported OSes.
- **Important symbols/config:** Accepts only `fsapi.POLLIN`; others return `ENOTSUP`.
- **Dependencies/integration:** Used by `osFile.Poll` and socket polling.
- **Risks/study notes:** Narrow feature surface (readability only).

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_darwin.go`
- **Purpose:** Darwin poll implementation via libc `poll`.
- **Important symbols/config:** `pollFd`, `_POLLIN`, `_poll` using `syscall_syscall6` and trampoline address.
- **Dependencies/integration:** Backend for generic `poll`.
- **Risks/study notes:** Depends on private syscall-link mechanism on Darwin.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_darwin.s`
- **Purpose:** Assembly trampoline exporting `libc_poll_trampoline_addr`.
- **Important symbols/config:** `libc_poll_trampoline` jump + global address symbol.
- **Dependencies/integration:** Required by Darwin `_poll`.
- **Risks/study notes:** ABI-sensitive assembly glue.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_linux.go`
- **Purpose:** Linux poll backend using `ppoll` syscall.
- **Important symbols/config:** `pollFd`, `_POLLIN`, `_poll`, `ppoll` with optional timeout timespec.
- **Dependencies/integration:** Poll backend for files/sockets on Linux.
- **Risks/study notes:** Direct syscall usage requires care around timeout conversion and errno handling.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_unsupported.go`
- **Purpose:** Poll stub for unsupported OSes.
- **Important symbols/config:** Always returns `ENOSYS`.
- **Dependencies/integration:** Keeps interface compile-safe.
- **Risks/study notes:** Callers must feature-detect.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_windows.go`
- **Purpose:** Windows `_poll` emulation for regular files, pipes, sockets.
- **Important symbols/config:** Partitions fd types (`partionByFtype`), `peekNamedPipe` loop every 100ms, `WSAPoll` for sockets, timeout via ticker/timer.
- **Dependencies/integration:** Backend for file/socket readiness checks and non-blocking accept/read semantics.
- **Risks/study notes:** Coarse polling interval impacts latency; handle classification heuristics are nontrivial.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/readfs.go`
- **Purpose:** Read-only FS decorator enforcing `EROFS`/read-only file behavior.
- **Important symbols/config:** `ReadFS`, `readFile`, write-path guards (`writeErr`), FS mutators return `EROFS`.
- **Dependencies/integration:** Wraps any `experimental/sys.FS` for capability restriction.
- **Risks/study notes:** Write errors intentionally vary (`EISDIR` vs `EBADF`) based on target type.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_unix.go`
- **Purpose:** Unix rename wrapper.
- **Important symbols/config:** No-op when `from==to`, else `syscall.Rename`.
- **Dependencies/integration:** Used by `dirFS.Rename`.
- **Risks/study notes:** Straight syscall semantics.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_unsupported.go`
- **Purpose:** Rename fallback using `os.Rename`.
- **Important symbols/config:** Same short-circuit on identical paths.
- **Dependencies/integration:** Unsupported platform path.
- **Risks/study notes:** Behavior depends on Go runtime mapping for that OS.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_windows.go`
- **Purpose:** Windows rename with explicit file/dir case handling and WASI-like errno mapping.
- **Important symbols/config:** Stats both paths, dispatches by dir/file combination, uses `os.Rename` for file overwrite and `rmdir` probe for dir replace.
- **Dependencies/integration:** Prevents mismatched Windows default semantics from leaking to WASI layer.
- **Risks/study notes:** Directory replacement succeeds only when target is removable/empty.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock.go`
- **Purpose:** Base TCP listener/connection file abstractions implementing syscall-like file API.
- **Important symbols/config:** `baseSockFile`, `tcpListenerFile`, `tcpConnFile`, non-blocking flags, `Recvfrom(MSG_PEEK)`, close/shutdown pathways.
- **Dependencies/integration:** Bridges `net.TCP*` to internal `socketapi` and file-style interfaces.
- **Risks/study notes:** `Poll` is unimplemented (`ENOSYS`) here; non-blocking correctness relies on platform socket helpers.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_supported.go`
- **Purpose:** Supported-platform socket behavior (linux/darwin/windows).
- **Important symbols/config:** `Accept` with non-block pre-poll, listener `SetNonblock`, connection `Shutdown`, `syscallConnControl`.
- **Dependencies/integration:** Core runtime path for TCP host sockets.
- **Risks/study notes:** Non-blocking accept returns `EAGAIN` on poll-not-ready path; careful error attribution via `syscallConnControl`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_unix.go`
- **Purpose:** Unix socket syscall helpers and constants.
- **Important symbols/config:** `MSG_PEEK`, `setNonblockSocket`, `readSocket/writeSocket/recvfrom`, `_pollSock`.
- **Dependencies/integration:** Unix backend for `tcpConnFile` and listener accept readiness.
- **Risks/study notes:** Raw syscall behavior must align with higher-level `fileError` translation.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_unsupported.go`
- **Purpose:** Socket stubs on unsupported platforms.
- **Important symbols/config:** `unsupportedSockFile`, most ops return `ENOSYS`/`ENOTSUP`; fallback `Shutdown` closes TCPConn.
- **Dependencies/integration:** Keeps interfaces available without full socket support.
- **Risks/study notes:** Functional socket features largely unavailable.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_windows.go`
- **Purpose:** Windows socket helpers (`recvfrom`, non-block via `ioctlsocket`, polling via `_poll`).
- **Important symbols/config:** `MSG_PEEK`, `_FIONBIO`, winsock proc bindings.
- **Dependencies/integration:** Windows backend for TCP listener/conn wrapper behavior.
- **Risks/study notes:** Uses direct WinSock calls; argument marshaling and errno translation are critical.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat.go`
- **Purpose:** Shared default `statFile` conversion.
- **Important symbols/config:** `defaultStatFile` uses `f.Stat()` then `sys.NewStat_t`.
- **Dependencies/integration:** Fallback path for per-OS stat implementations.
- **Risks/study notes:** Limited to metadata exposed by `fs.FileInfo`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_supported.go`
- **Purpose:** `stat/lstat/statFile` for major Unix-like platforms.
- **Important symbols/config:** `dirNlinkIncludesDot=true`, wrappers around `os.Stat/os.Lstat`.
- **Dependencies/integration:** Main metadata backend for most non-Windows targets.
- **Risks/study notes:** Mirrors Go stat behavior; symlink handling split by `stat` vs `lstat`.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_unsupported.go`
- **Purpose:** Generic stat fallback for unsupported non-Windows OSes.
- **Important symbols/config:** Similar wrappers; `dirNlinkIncludesDot=false`.
- **Dependencies/integration:** Maintains compatibility where no specialized impl exists.
- **Risks/study notes:** Link-count assumptions differ from Unix specialized path.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_windows.go`
- **Purpose:** Windows stat implementation with handle-based inode/dev/time extraction.
- **Important symbols/config:** `statPath`, `statHandle`, `lstat` uses `FILE_FLAG_OPEN_REPARSE_POINT`; `statFile` tries handle path first.
- **Dependencies/integration:** Provides richer metadata (inode-like file index) needed by WASI expectations.
- **Risks/study notes:** Windows errno remapping (`ENOTDIR` -> `ENOENT`) is intentional for test compatibility.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sync.go`
- **Purpose:** Non-Windows `fsync`.
- **Important symbols/config:** `fsync(*os.File)` -> `f.Sync()`.
- **Dependencies/integration:** Used by `osFile.Sync` and fallback `datasync`.
- **Risks/study notes:** Straight mapping.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sync_windows.go`
- **Purpose:** Windows `fsync` with directory-error coercion.
- **Important symbols/config:** Treats `EACCES/EBADF` from `Sync` on directories as success after `Stat().IsDir()`.
- **Dependencies/integration:** Keeps directory sync semantics closer to non-Windows behavior.
- **Risks/study notes:** Intentional special-case may mask certain directory-handle issues.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/syscall6_darwin.go`
- **Purpose:** Exposes private `syscall.syscall6` via `go:linkname`.
- **Important symbols/config:** `syscall_syscall6` symbol link.
- **Dependencies/integration:** Required by Darwin trampoline-based libc calls (`poll`, `futimens`).
- **Risks/study notes:** Fragile across Go runtime/internal symbol changes.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/sysfs.go`
- **Purpose:** Package-level documentation for `sysfs`.
- **Important symbols/config:** States role as low-level FS utilities for WASI host ABI.
- **Dependencies/integration:** Orientation file; no runtime logic.
- **Risks/study notes:** Good entry point for package intent before per-file deep dive.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_unix.go`
- **Purpose:** Unix unlink wrapper with errno normalization.
- **Important symbols/config:** `syscall.Unlink`, maps `EPERM` to `EISDIR`.
- **Dependencies/integration:** Used by `dirFS.Unlink`.
- **Risks/study notes:** Directory-unlink behavior normalized for WASI-style expectations.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_unsupported.go`
- **Purpose:** Unlink fallback using `os.Remove`.
- **Important symbols/config:** Direct error unwrap.
- **Dependencies/integration:** Unsupported OS compatibility.
- **Risks/study notes:** Error semantics depend on host runtime.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_windows.go`
- **Purpose:** Windows unlink with symlink-vs-directory disambiguation.
- **Important symbols/config:** Calls `syscall.Unlink`; if `EBADF`, uses `os.Lstat` then `os.Remove` for symlink else `EISDIR`.
- **Dependencies/integration:** Aligns Windows behavior with expected unlink semantics.
- **Risks/study notes:** `EBADF` branch is heuristic workaround for Windows-specific unlink quirks.

