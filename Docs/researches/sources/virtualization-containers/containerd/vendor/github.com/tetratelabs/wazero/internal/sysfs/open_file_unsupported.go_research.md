# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unsupported.go

Source group: `group-029012-2462bcee70c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/adapter.go`
- **Purpose:** Adapts a generic `io/fs.FS` into wazero’s `experimental/sys.FS`.
- **Key symbols/config:** `AdaptFS`, `OpenFile` via `OpenFSFile`, `cleanPath`, `Lstat` currently aliases `Stat`, mutators return `ENOSYS`.
- **Dependencies:** `io/fs`, `path`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Bridge for read-oriented Go `fs.FS` backends into WASI-style FS APIs.
- **Risks/study notes:** `Lstat==Stat` ignores symlink semantics by design; `cleanPath` strips leading `/` and uses `path.Clean`, so caller path expectations matter.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/datasync_linux.go`
- **Purpose:** Linux-specific data-only sync.
- **Key symbols/config:** `datasync` calls `syscall.Fdatasync`.
- **Dependencies:** `syscall`, `os.File`, `experimental/sys`.
- **Integration role:** Used by file wrappers for `File.Datasync`.
- **Risks/study notes:** Correctly narrower than full `fsync`; Linux-only behavior differs from fallback platforms.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/datasync_unsupported.go`
- **Purpose:** Non-Linux fallback for `datasync`.
- **Key symbols/config:** `//go:build !linux`, `datasync` delegates to `fsync`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Preserves functionality where `Fdatasync` isn’t available.
- **Risks/study notes:** Stronger flush than requested; may hurt performance but safe.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/dir.go`
- **Purpose:** Normalizes directory read errors across OS/runtime differences.
- **Key symbols/config:** `adjustReaddirErr`, maps `io.EOF->0`, coerces `EINVAL/ENOTDIR->EBADF`.
- **Dependencies:** `io`, `experimental/sys`.
- **Integration role:** Shared by `osFile.Readdir` and `fsFile.Readdir`.
- **Risks/study notes:** Error coercion intentionally hides platform variance; check compatibility with WASI expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/dirfs.go`
- **Purpose:** Implements rooted directory-backed FS (`DirFS`) with full-ish mutating ops.
- **Key symbols/config:** `dirFS`, `join`, `ensureTrailingPathSeparator`, symlink restrictions (`EPERM` on absolute target), `Readlink` path normalization.
- **Dependencies:** `os`, `io/fs`, `path`, `internal/platform`, `experimental/sys`.
- **Integration role:** Main host FS implementation for preopens/sandboxed roots.
- **Risks/study notes:** `join` currently concatenates without path traversal enforcement (`TODO`); security-sensitive if untrusted paths are passed.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/file.go`
- **Purpose:** Core generic file wrappers for `fs.File`-backed handles plus helpers.
- **Key symbols/config:** `NewStdioFile`, `Open(OS|FS)File`, `fsFile`, cached stat (`cachedStat`), fallback `Pread` via `ReadSeeker`, directory rewind/reopen logic, `validate/fileError/dirError`, IO helpers, `chtimes`.
- **Dependencies:** `io`, `os`, `io/fs`, `time`, `experimental/sys`, `internal/fsapi`, `wazero/sys`.
- **Integration role:** Shared implementation path when backing file isn’t an absolute OS file, including stdio and embedded FS.
- **Risks/study notes:** `Pread` fallback mutates seek position temporarily; directory rewind depends on reopening via original `fs.FS`; some operations return `ENOSYS` by capability.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_unix.go`
- **Purpose:** Unix syscalls for low-level file IO and `rmdir`.
- **Key symbols/config:** `nonBlockingFileReadSupported=true`, `nonBlockingFileWriteSupported=true`, `readFd`, `writeFd`, `rmdir`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Used by `osFile` non-blocking paths.
- **Risks/study notes:** Direct syscall semantics can differ from buffered `os.File` behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_unsupported.go`
- **Purpose:** Fallback for non-unix/non-windows targets.
- **Key symbols/config:** non-blocking flags false; `readFd/writeFd -> ENOSYS`; `rmdir` via `os.Remove`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Keeps API compileable on niche platforms.
- **Risks/study notes:** Major capability reduction; callers must handle `ENOSYS`.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/file_windows.go`
- **Purpose:** Windows-specific low-level fd/socket read-write and `rmdir`.
- **Key symbols/config:** named-pipe probing via `PeekNamedPipe`, `readFd` char-handle gating, `readSocket` overlapped I/O/cancel path, `writeSocket`.
- **Dependencies:** `syscall`, `unsafe`, `golang.org/x/sys/windows`, `experimental/sys`.
- **Integration role:** Enables non-blocking-compatible behavior on Windows for files/sockets where possible.
- **Risks/study notes:** Complex overlapped/cancel behavior; subtle race/error handling risk; write non-blocking file path unsupported.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens.go`
- **Purpose:** Shared timestamp conversion for utimens/futimens on linux/darwin.
- **Key symbols/config:** `timesToTimespecs`, `_UTIME_OMIT` handling.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Common utility for platform timestamp syscalls.
- **Risks/study notes:** Correct omission semantics are critical for WASI timestamp behavior.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_darwin.go`
- **Purpose:** Darwin `utimens`/`futimens` implementation.
- **Key symbols/config:** `_UTIME_OMIT=-2`, `syscall.UtimesNano` for path, libc trampoline call for `futimens`, `go:cgo_import_dynamic`.
- **Dependencies:** `syscall`, `unsafe`, `experimental/sys`, assembly trampoline, linkname syscall helper.
- **Integration role:** Provides fd-level nanosecond timestamp updates on macOS.
- **Risks/study notes:** Depends on macOS version (`futimens` since 10.13) and private-style syscall bridging.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_darwin.s`
- **Purpose:** Assembly trampoline exposing `libc_futimens` address.
- **Key symbols/config:** `libc_futimens_trampoline`, exported address global.
- **Dependencies:** Go assembler, linked Darwin Go file.
- **Integration role:** Required glue for calling libc symbol via `syscall_syscall6`.
- **Risks/study notes:** Low-level ABI glue; breakage risk across toolchain/ABI changes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_linux.go`
- **Purpose:** Linux `utimens`/`futimens` using `utimensat`.
- **Key symbols/config:** `_UTIME_OMIT=unix.UTIME_OMIT`, `futimens` via `utimensat(fd, NUL-path, ...)`, custom syscall wrapper.
- **Dependencies:** `syscall`, `unsafe`, `golang.org/x/sys/unix`, `experimental/sys`.
- **Integration role:** fd and path timestamp updates with nanosecond precision.
- **Risks/study notes:** NUL-path `utimensat` trick is intentional and Linux-specific.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_unsupported.go`
- **Purpose:** Unsupported-platform fallback for utimens/futimens.
- **Key symbols/config:** `utimens->chtimes`, `futimens->ENOSYS`.
- **Dependencies:** `experimental/sys`.
- **Integration role:** Preserves basic path timestamp support where possible.
- **Risks/study notes:** fd-based timestamp updates unavailable; precision/semantic mismatch.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/futimens_windows.go`
- **Purpose:** Windows timestamp setters.
- **Key symbols/config:** `utimens->chtimes`; `futimens` via `SetFileTime`; `UTIME_OMIT` becomes `nil` filetime pointer.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Implements fd timestamp updates through Win32 handle API.
- **Risks/study notes:** Directory handles may return `ERROR_ACCESS_DENIED`; omission semantics differ from POSIX internals.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_unix.go`
- **Purpose:** Unix inode extraction from `FileInfo.Sys()`.
- **Key symbols/config:** `inoFromFileInfo` supports `*sys.Stat_t` and `*syscall.Stat_t`.
- **Dependencies:** `io/fs`, `syscall`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Supplies directory entry inode numbers for readdir.
- **Risks/study notes:** Returns zero inode if metadata type not recognized.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_unsupported.go`
- **Purpose:** Minimal inode extraction fallback.
- **Key symbols/config:** `inoFromFileInfo` only checks `*sys.Stat_t`.
- **Dependencies:** `io/fs`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Keeps readdir metadata usable where possible.
- **Risks/study notes:** Often inode unavailable (`0`), reducing fidelity.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/ino_windows.go`
- **Purpose:** Windows inode extraction with path-based fallback.
- **Key symbols/config:** if no `*sys.Stat_t`, optionally `lstat(dir/name)` to fetch inode.
- **Dependencies:** `io/fs`, `path`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Improves inode reporting for Windows directory reads.
- **Risks/study notes:** Requires `dirPath`; FS-backed files without real path can’t provide inode.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_unix.go`
- **Purpose:** Unix non-blocking flag control.
- **Key symbols/config:** `setNonblock` via `syscall.SetNonblock`; `isNonblock` checks `O_NONBLOCK` in open flags.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Used by `osFile` and socket paths.
- **Risks/study notes:** Flag tracking in struct and kernel state must remain consistent.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_unsupported.go`
- **Purpose:** Non-blocking stubs on unsupported platforms.
- **Key symbols/config:** `setNonblock->ENOSYS`, `isNonblock=false`.
- **Dependencies:** `experimental/sys`.
- **Integration role:** Compile-time compatibility.
- **Risks/study notes:** Callers should expect unavailable non-blocking semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/nonblock_windows.go`
- **Purpose:** Windows non-blocking control/reporting.
- **Key symbols/config:** `setNonblock` via `syscall.SetNonblock` (currently effectively no-op per comment), `isNonblock` only true for named pipes + flag.
- **Dependencies:** `io/fs`, `syscall`, `experimental/sys`.
- **Integration role:** Guards which file kinds can be treated non-blocking.
- **Risks/study notes:** Behavior is limited and potentially confusing vs POSIX expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/oflag.go`
- **Purpose:** Convert wazero `Oflag` to `os.OpenFile` flags.
- **Key symbols/config:** `toOsOpenFlag`, maps read/write mode + append/create/excl/sync/trunc, then `withSyscallOflag`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Central flag translation for open paths.
- **Risks/study notes:** Correctness depends on per-platform `withSyscallOflag` implementations.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_bsd.go`
- **Purpose:** BSD/DragonFly support for syscall-level open flags.
- **Key symbols/config:** `supportedSyscallOflag = O_DIRECTORY|O_NOFOLLOW|O_NONBLOCK`; `withSyscallOflag`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Extends cross-platform open flag fidelity.
- **Risks/study notes:** `O_DSYNC`/`O_RSYNC` unavailable on these targets.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_darwin.go`
- **Purpose:** Darwin mapping of extra open flags.
- **Key symbols/config:** supports `O_DIRECTORY|O_DSYNC|O_NOFOLLOW|O_NONBLOCK`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Darwin-specific flag enrichment.
- **Risks/study notes:** No `O_RSYNC`; behavior differs from Linux supported set.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_supported.go`
- **Purpose:** Linux/NetBSD/OpenBSD/Solaris mapping of extra open flags.
- **Key symbols/config:** supports `O_DIRECTORY|O_DSYNC|O_NOFOLLOW|O_NONBLOCK|O_RSYNC`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Broad Unix flag support path.
- **Risks/study notes:** Platform assumptions tied to build tags.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unix.go`
- **Purpose:** Non-Windows open wrapper.
- **Key symbols/config:** `openFile` uses `os.OpenFile(toOsOpenFlag(...))` and returns `Errno`.
- **Dependencies:** `os`, `io/fs`, `experimental/sys`.
- **Integration role:** Core open primitive for Unix-like builds.
- **Risks/study notes:** Uses host OS path directly; path containment handled at FS layer, not here.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_unsupported.go`
- **Purpose:** Unsupported-platform open-flag extension stub.
- **Key symbols/config:** `supportedSyscallOflag=0`, `withSyscallOflag` no-op.
- **Dependencies:** `experimental/sys`.
- **Integration role:** Build fallback.
- **Risks/study notes:** Extra flags silently unsupported.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/open_file_windows.go`
- **Purpose:** Windows open implementation with WASI-oriented error normalization.
- **Key symbols/config:** two-step open (`open` custom then `os.OpenFile` fallback), `supportedSyscallOflag=O_NONBLOCK`, custom `open` using `CreateFile` semantics and share flags, symlink-sensitive errno remaps.
- **Dependencies:** `os`, `syscall`, `strings`, `unsafe`, `experimental/sys`.
- **Integration role:** Critical for compatibility across Windows quirks and WASI tests.
- **Risks/study notes:** Complex errno coercion and dual-open logic can drift; symlink handling is subtle.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/osfile.go`
- **Purpose:** Primary `os.File`-backed implementation of `fsapi.File`.
- **Key symbols/config:** `osFile` state (`flag`, `fd`, `reopenDir`, `closed`, `cachedSt`), reopen for append toggling and directory freshness, non-blocking read/write paths, poll, truncate/sync/datasync/utimens.
- **Dependencies:** `os`, `io`, `io/fs`, `experimental/sys`, `internal/fsapi`, `wazero/sys`.
- **Integration role:** Main high-fidelity file backend used by `DirFS` and OS opens.
- **Risks/study notes:** Reopen must preserve identity (`checkSameFile`) and offsets; directory behavior intentionally reopens to reflect runtime changes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll.go`
- **Purpose:** Common `poll` wrapper for supported OSes.
- **Key symbols/config:** only supports `POLLIN`; others return `ENOTSUP`; delegates to `_poll`.
- **Dependencies:** `experimental/sys`, `internal/fsapi`.
- **Integration role:** Used by file/socket readiness checks.
- **Risks/study notes:** Narrow event support by design.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_darwin.go`
- **Purpose:** Darwin `_poll` syscall bridge.
- **Key symbols/config:** `pollFd`, `_POLLIN`, libc poll trampoline call via `syscall_syscall6`.
- **Dependencies:** `unsafe`, `experimental/sys`, assembly/linkname glue.
- **Integration role:** Backend for `poll`/socket readiness on macOS.
- **Risks/study notes:** Depends on low-level dynamic symbol linkage.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_darwin.s`
- **Purpose:** Assembly trampoline for libc `poll`.
- **Key symbols/config:** `libc_poll_trampoline`, exported addr global.
- **Dependencies:** Go assembler, paired Darwin Go file.
- **Integration role:** Required syscall bridge infrastructure.
- **Risks/study notes:** ABI-sensitive glue code.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_linux.go`
- **Purpose:** Linux poll backend via `ppoll`.
- **Key symbols/config:** `pollFd`, `_POLLIN`, `_poll` timeout conversion to `Timespec`, raw `SYS_PPOLL`.
- **Dependencies:** `syscall`, `time`, `unsafe`, `experimental/sys`.
- **Integration role:** Readiness primitive for files/sockets on Linux.
- **Risks/study notes:** Handles timeout but ignores signal mask intentionally.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_unsupported.go`
- **Purpose:** Poll stub for unsupported OSes.
- **Key symbols/config:** `poll(...)->ENOSYS`.
- **Dependencies:** `experimental/sys`, `internal/fsapi`.
- **Integration role:** Compile fallback.
- **Risks/study notes:** No readiness support.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/poll_windows.go`
- **Purpose:** Windows poll emulation over regular files, pipes, sockets.
- **Key symbols/config:** `_poll` partitions by file type, loops with `pollInterval` ticker, `PeekNamedPipe` for pipes, `WSAPoll` for sockets, regular files treated ready.
- **Dependencies:** `syscall`, `time`, `unsafe`, `experimental/sys`.
- **Integration role:** Enables non-blocking-like readiness checks on Windows.
- **Risks/study notes:** Approximate behavior (100ms granularity, regular files always ready); partition logic uses handle-type heuristics.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/readfs.go`
- **Purpose:** Read-only FS wrapper over another `experimental/sys.FS`.
- **Key symbols/config:** `ReadFS`, `OpenFile` rejects write modes (`ENOSYS`/`EISDIR`), mutating FS ops return `EROFS`, `readFile` wraps file writes as `EBADF/EISDIR`.
- **Dependencies:** `io/fs`, `experimental/sys`.
- **Integration role:** Capability-reduction layer for sandboxing read-only mounts.
- **Risks/study notes:** Distinguishes directory write attempts from generic write denial for compatibility.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_unix.go`
- **Purpose:** Unix rename wrapper.
- **Key symbols/config:** short-circuit same path; otherwise `syscall.Rename`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Used by `dirFS.Rename`.
- **Risks/study notes:** Minimal mapping; relies on kernel semantics.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_unsupported.go`
- **Purpose:** Non-unix/non-windows rename fallback.
- **Key symbols/config:** uses `os.Rename`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Keeps API working outside primary targets.
- **Risks/study notes:** Semantics follow Go runtime/OS defaults.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/rename_windows.go`
- **Purpose:** Windows rename with WASI-consistent type/error behavior.
- **Key symbols/config:** pre-stats source/target, handles file↔dir cases (`EISDIR`/`ENOTDIR`), file overwrite via `os.Rename`, dir-to-dir uses speculative `rmdir` then `syscall.Rename`.
- **Dependencies:** `os`, `syscall`, `experimental/sys`.
- **Integration role:** Critical normalization layer for Windows rename corner cases.
- **Risks/study notes:** Extra syscalls and race windows between stat/remove/rename; behavior intentionally differs from plain syscall.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock.go`
- **Purpose:** Socket-backed file abstractions (`TCPSock`, `TCPConn`) with shared behaviors.
- **Key symbols/config:** `baseSockFile`, `tcpListenerFile`, `tcpConnFile`, non-block state, `Read/Write/Recvfrom/Close/SetNonblock`.
- **Dependencies:** `net`, `os`, `experimental/sys`, `internal/fsapi`, `internal/sock`, `wazero/sys`.
- **Integration role:** Exposes network sockets through file-like interfaces used by WASI host calls.
- **Risks/study notes:** `Poll` currently `ENOSYS` at this layer; correctness relies on platform-specific socket helpers.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_supported.go`
- **Purpose:** Socket ops for linux/darwin/windows.
- **Key symbols/config:** non-blocking `Accept` readiness gate via `_pollSock`, `SetNonblock`, `Shutdown`, `syscallConnControl`.
- **Dependencies:** `net`, `syscall`, `experimental/sys`, `internal/fsapi`, `internal/sock`.
- **Integration role:** Implements actual listener/connection lifecycle and fd control.
- **Risks/study notes:** Non-block accept returns `EAGAIN` on any readiness/control failure path.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_unix.go`
- **Purpose:** Unix socket syscall implementations.
- **Key symbols/config:** `MSG_PEEK=syscall.MSG_PEEK`, `_pollSock` via generic `poll`, `setNonblockSocket`, `readSocket`, `writeSocket`, `recvfrom`.
- **Dependencies:** `net`, `syscall`, `experimental/sys`, `internal/fsapi`, `internal/sock`.
- **Integration role:** Concrete Unix backend for socket file methods.
- **Risks/study notes:** `_pollSock` currently ignores passed timeout in inner `poll` call (uses `0`), affecting behavior expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_unsupported.go`
- **Purpose:** Unsupported-platform socket stubs.
- **Key symbols/config:** filler `MSG_PEEK`, operations mostly `ENOSYS/ENOTSUP`, `unsupportedSockFile`.
- **Dependencies:** `net`, `syscall`, `experimental/sys`, `internal/fsapi`, `internal/sock`.
- **Integration role:** Compile safety where real socket syscall integration is missing.
- **Risks/study notes:** Practically no socket capability.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sock_windows.go`
- **Purpose:** Windows socket syscall glue.
- **Key symbols/config:** `MSG_PEEK=windows.MSG_PEEK`, `recvfrom` via WinSock proc, `_FIONBIO` + `ioctlsocket` for non-blocking, `_pollSock` via `_poll`.
- **Dependencies:** `net`, `syscall`, `unsafe`, `golang.org/x/sys/windows`, `experimental/sys`, `internal/fsapi`, `internal/sock`.
- **Integration role:** Enables Windows TCP sockets to match file/socket API contract.
- **Risks/study notes:** Manual WinSock syscall marshaling; handle type and errno translation are subtle.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat.go`
- **Purpose:** Shared fallback stat conversion.
- **Key symbols/config:** `defaultStatFile` uses `f.Stat` then `sys.NewStat_t`.
- **Dependencies:** `io/fs`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Used where platform-specific handle stat isn’t available.
- **Risks/study notes:** Fidelity limited to what `fs.FileInfo` exposes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_supported.go`
- **Purpose:** Stat/lstat implementations for major Unix-like OSes.
- **Key symbols/config:** build-tagged support set; `dirNlinkIncludesDot=true`; `lstat`, `stat`, `statFile`.
- **Dependencies:** `os`, `io/fs`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Baseline metadata retrieval for most non-Windows platforms.
- **Risks/study notes:** Assumes host `os.Stat/Lstat` mapping sufficient for WASI.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_unsupported.go`
- **Purpose:** Generic stat path for less common non-Windows targets.
- **Key symbols/config:** same APIs as supported version; `dirNlinkIncludesDot=false`.
- **Dependencies:** `os`, `io/fs`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Fallback metadata provider.
- **Risks/study notes:** Test assumptions differ (`dirNlinkIncludesDot`).

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/stat_windows.go`
- **Purpose:** Windows-specific stat/lstat using `CreateFile` + `GetFileInformationByHandle`.
- **Key symbols/config:** `statPath`, `statHandle`, mode synthesis (symlink/pipe/device/dir), inode from `FileIndexHigh/Low`, `statFile` handle-first fallback.
- **Dependencies:** `syscall`, `io/fs`, `experimental/sys`, `wazero/sys`.
- **Integration role:** Provides richer Windows metadata (inode/device/time/link count) and WASI-oriented errno coercion.
- **Risks/study notes:** Windows handle opening flags are critical; some errors remapped (`ENOTDIR->ENOENT`) for WASI compatibility.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sync.go`
- **Purpose:** Non-Windows full sync.
- **Key symbols/config:** `fsync` wraps `f.Sync()`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Used by `osFile.Sync` and fallback datasync.
- **Risks/study notes:** Straight mapping.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sync_windows.go`
- **Purpose:** Windows fsync with directory-error normalization.
- **Key symbols/config:** converts `EACCES/EBADF` to success when target is directory.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Avoids false failures for dir sync semantics on Windows.
- **Risks/study notes:** Intentionally diverges from raw OS errors for portability.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/syscall6_darwin.go`
- **Purpose:** Links private `syscall.syscall6` symbol.
- **Key symbols/config:** `//go:linkname syscall_syscall6 syscall.syscall6`.
- **Dependencies:** `syscall`, `unsafe` import side effect.
- **Integration role:** Enables calling libc function pointers (poll/futimens trampolines) on Darwin.
- **Risks/study notes:** Relies on internal runtime symbol stability.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/sysfs.go`
- **Purpose:** Package-level intent documentation.
- **Key symbols/config:** describes low-level FS utilities for WebAssembly/WASI host ABI.
- **Dependencies:** none.
- **Integration role:** Defines package scope.
- **Risks/study notes:** No runtime logic.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_unix.go`
- **Purpose:** Unix unlink wrapper with directory error remap.
- **Key symbols/config:** `unlink`, maps `EPERM -> EISDIR`.
- **Dependencies:** `syscall`, `experimental/sys`.
- **Integration role:** Implements `FS.Unlink` behavior matching WASI error expectations.
- **Risks/study notes:** Error coercion is compatibility-driven.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_unsupported.go`
- **Purpose:** Unsupported-platform unlink fallback.
- **Key symbols/config:** `unlink` via `os.Remove`.
- **Dependencies:** `os`, `experimental/sys`.
- **Integration role:** Basic delete behavior outside unix/windows.
- **Risks/study notes:** Semantics may differ from POSIX unlink.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sysfs/unlink_windows.go`
- **Purpose:** Windows unlink with symlink-vs-directory disambiguation.
- **Key symbols/config:** `syscall.Unlink` first; on `EBADF`, uses `Lstat` to detect symlink and fallback `os.Remove`, else `EISDIR`.
- **Dependencies:** `os`, `syscall`, `experimental/sys`.
- **Integration role:** Aligns Windows delete behavior with expected WASI/POSIX-style errors.
- **Risks/study notes:** Special-case path depends on Windows-specific `EBADF` behavior from `Unlink`.

