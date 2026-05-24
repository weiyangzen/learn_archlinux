# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_unsupported.go

Source group: `group-033992-bbb6ca0a29e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/dir.go`
- **Purpose**: Defines directory-entry abstractions (`Dirent`) and a helper `DirFile` implementation for directory-only file handles.
- **Important symbols/config**: `FileType` alias (`fs.FileMode` masked by `fs.ModeType`), `Dirent{Ino,Name,Type}`, `Dirent.IsDir()`, `DirFile` methods returning `EISDIR` for file-like ops (`Read`, `Write`, `Truncate`, etc.).
- **Dependencies**: Go `fmt`, `io/fs`; wazero `sys.Inode` from `github.com/tetratelabs/wazero/sys`.
- **Integration role**: Supports `File.Readdir` contracts from `file.go`; `DirFile` is an embeddable default behavior for directory-backed `File` implementations.
- **Risks**: `Dirent.Type` reliability is platform/filesystem dependent; `Ino==0` is allowed and may weaken identity checks.
- **Study notes**: Linux-oriented semantics are explicit (non-POSIX extensions); this file is mostly policy/default behavior, not syscall wiring.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/errno.go`
- **Purpose**: Defines portable `Errno` enum subset and stringification.
- **Important symbols/config**: `type Errno uint16`; constants (`EACCES`…`EROFS`) in POSIX-like order; `Error()` message mapping; unknown values formatted as `Errno(<n>)`.
- **Dependencies**: Go `strconv`.
- **Integration role**: Core error currency for all `FS`/`File` interfaces and conversion helpers (`error.go`, `syscall_errno*`).
- **Risks**: Subset model can collapse unhandled OS errors into coarse codes elsewhere (often `EIO`), potentially hiding detail.
- **Study notes**: Comments explain deliberate exclusion of some WASI-only values (e.g., `ENOTCAPABLE`) for compatibility simplicity.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/error.go`
- **Purpose**: Normalizes Go/OS errors into `Errno`.
- **Important symbols/config**: `UnwrapOSError(err error) Errno`, `underlyingError` unwrapping `*os.PathError`, `*os.LinkError`, `*os.SyscallError`.
- **Dependencies**: Go `io`, `io/fs`, `os`; package-local `errorToErrno`.
- **Integration role**: Front door for adapters that receive standard Go errors and need ABI-stable errno outputs.
- **Risks**: Only unwraps a few wrapper types; non-mapped errors fall through to platform conversion and may degrade to `EIO`.
- **Study notes**: Treats `io.EOF` as success (`0`), matching package convention that EOF is not an errno condition.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/file.go`
- **Purpose**: Defines the main writable file interface used by wazero host filesystem bindings.
- **Important symbols/config**: `File` interface methods spanning metadata (`Dev`, `Ino`, `Stat`), I/O (`Read/Pread/Write/Pwrite`), directory ops (`Readdir`), sync/timestamps (`Sync`, `Datasync`, `Utimens`), lifecycle (`Close`), and mode (`SetAppend`).
- **Dependencies**: wazero `sys` types (`sys.Inode`, `sys.Stat_t`).
- **Integration role**: Per-open-handle contract returned by `FS.OpenFile`; shape mirrors POSIX/WASI behavior with explicit errno semantics.
- **Risks**: Semantics differ intentionally from Go interfaces (`no io.EOF`, directory seek constraints), so adapter bugs are likely if implementers assume stdlib behavior.
- **Study notes**: Comments are the spec; many methods require returning partial counts on error and documenting platform exceptions (notably Windows).

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/fs.go`
- **Purpose**: Defines writable filesystem interface (`FS`) above `File`.
- **Important symbols/config**: `OpenFile`, metadata (`Stat/Lstat`), mutation (`Mkdir`, `Chmod`, `Rename`, `Rmdir`, `Unlink`, `Link`, `Symlink`), link read (`Readlink`), timestamp update (`Utimens`).
- **Dependencies**: Go `io/fs`; wazero `sys.Stat_t`; `Oflag` and `File` from this package.
- **Integration role**: Filesystem root abstraction consumed by runtime adapters; maps host filesystem behavior to WASI-friendly errno API.
- **Risks**: Cross-platform edge cases are numerous (Windows symlink privilege, unlink behavior, permission normalization). Comment typo says unsupported methods return `ENO` (likely intended `ENOSYS`).
- **Study notes**: Clear distinction between link-following (`Stat`) and non-following (`Lstat`); path handling is relative to FS root unless explicitly noted.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/oflag.go`
- **Purpose**: Defines open flags (`Oflag`) for `FS.OpenFile`.
- **Important symbols/config**: Access modes (`O_RDONLY`, `O_RDWR`, `O_WRONLY`) plus bitflags (`O_APPEND`, `O_CREAT`, `O_DIRECTORY`, `O_DSYNC`, `O_EXCL`, `O_NOFOLLOW`, `O_NONBLOCK`, `O_RSYNC`, `O_SYNC`, `O_TRUNC`).
- **Dependencies**: None beyond package scope.
- **Integration role**: Normalized flag vocabulary independent of host `os` package completeness; aligns with POSIX/WASI concepts.
- **Risks**: Mixed enum/bitflag pattern requires careful handling (first three are mutually exclusive, not bitmask-composable like the rest).
- **Study notes**: Important for adapter correctness where host platforms lack some native flag constants.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno.go`
- **Purpose**: Non-Plan9/AIX syscall errno bridge.
- **Important symbols/config**: Build tag `!(plan9 || aix)`; `syscallToErrno(error) (Errno,bool)` mapping host syscall values; `Errno.Unwrap() error` reverse mapping to `syscall.Errno`.
- **Dependencies**: Go `syscall`.
- **Integration role**: Core platform conversion path used by `errorToErrno` on supported non-Windows builds.
- **Risks**: Unknown syscall errnos collapse to `EIO`; `Unwrap` reverse map omits `ERANGE` while forward map includes it (asymmetry to note).
- **Study notes**: `Unwrap` enables interoperability with code expecting native `syscall.Errno`.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_notwindows.go`
- **Purpose**: Default non-Windows error normalization.
- **Important symbols/config**: Build tag `!windows`; `errorToErrno` priority: already-`Errno` -> `syscallToErrno` -> fallback `EIO`.
- **Dependencies**: Package-local `syscallToErrno`.
- **Integration role**: Backend for `UnwrapOSError` on Unix-like targets.
- **Risks**: Final fallback to `EIO` can mask specific errors if upstream wrappers are unusual.
- **Study notes**: Very small but central; behavior is intentionally conservative.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_unsupported.go`
- **Purpose**: Stub for unsupported syscall-mapping platforms.
- **Important symbols/config**: Build tag `plan9 || aix`; `syscallToErrno` always returns `(0,false)`.
- **Dependencies**: None.
- **Integration role**: Forces non-Windows fallback path to emit `EIO` unless error already typed as package `Errno`.
- **Risks**: Reduced fidelity on Plan9/AIX; most OS errors lose specificity.
- **Study notes**: Minimal compatibility shim, not feature-complete mapping.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_windows.go`
- **Purpose**: Windows-specific error normalization into package `Errno`.
- **Important symbols/config**: `errorToErrno` handles `Errno`, `windows.Errno`, and special-case mappings (`ERROR_*`, `WSAENOTSOCK`, privilege/seek/reparse/name cases), then falls through `syscallToErrno`.
- **Dependencies**: `golang.org/x/sys/windows`; package-local `syscallToErrno`.
- **Integration role**: Preserves POSIX-like behavior over Windows idiosyncratic errors for ABI consumers.
- **Risks**: Mapping policy choices (e.g., `ERROR_ACCESS_DENIED` -> `EBADF`) may surprise callers expecting permission errors; correctness depends on comprehensive case coverage.
- **Study notes**: Contains critical platform translation decisions and rationale comments; high-value file for debugging Windows behavior.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/time.go`
- **Purpose**: Defines timestamp sentinel for `Utimens`.
- **Important symbols/config**: `UTIME_OMIT int64 = math.MinInt64`.
- **Dependencies**: Go `math`.
- **Integration role**: Shared contract for both `FS.Utimens` and `File.Utimens` to retain existing atime/mtime selectively.
- **Risks**: Implementations must treat sentinel specially; accidental pass-through as real timestamp would be a bug.
- **Study notes**: Comment hints some backends may emulate via stat-read/patch/write when native omit support is absent.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/sys/unimplemented.go`
- **Purpose**: Provides forward-compatible default implementations for `FS` and `File`.
- **Important symbols/config**: `UnimplementedFS` returns `ENOSYS` for all FS methods; `UnimplementedFile` returns `ENOSYS` for most methods but no-op success for `Dev/Ino/IsDir` defaults and for `Sync/Datasync/Close` per interface notes.
- **Dependencies**: Go `io/fs`; wazero `sys` types.
- **Integration role**: Embedding baseline to reduce breakage when interfaces evolve; implementers override only supported operations.
- **Risks**: Silent success defaults (`Sync`, `Datasync`, `Close`, and zero-valued metadata) can hide missing implementation if tests are weak.
- **Study notes**: This file encodes package policy on “unimplemented vs harmless no-op”; useful checklist when creating custom FS/File adapters.

