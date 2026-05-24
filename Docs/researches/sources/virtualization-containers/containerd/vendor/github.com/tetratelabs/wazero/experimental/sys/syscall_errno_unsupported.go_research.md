# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_unsupported.go

Source group: `group-028987-627810be982a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/dir.go`
- **Purpose:** Defines directory-entry data (`Dirent`) and a reusable directory file behavior stub (`DirFile`) for `File` implementations.
- **Important symbols/configuration:** `FileType` (`fs.FileMode` masked to `fs.ModeType`), `Dirent{Ino, Name, Type}`, `Dirent.String`, `Dirent.IsDir`, `DirFile` methods returning `EISDIR` for read/write/append/truncate.
- **Dependencies:** `fmt`, `io/fs`, `github.com/tetratelabs/wazero/sys` (`Inode`), package-local `Errno` constants.
- **Integration role:** Used by `File.Readdir` contract and by directory-backed `File` implementations embedding `DirFile` to get correct “directory is not writable/readable as file bytes” semantics.
- **Risks:** `IsDir` checks exact `d.Type == fs.ModeDir`; callers must ensure mode is pre-masked to type bits. `Ino` may be zero (unknown), so identity checks must combine with `Dev` and handle unknowns.
- **Study notes:** Verify how concrete adapters populate `Dirent.Type` and whether they normalize mode bits consistently across OSes.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/errno.go`
- **Purpose:** Defines the package’s portable `Errno` type and canonical string rendering.
- **Important symbols/configuration:** `type Errno uint16`; ordered `const` set (`EACCES` … `EROFS`); `Error()` method mapping codes to POSIX-like messages.
- **Dependencies:** `strconv` only.
- **Integration role:** Core error currency for all `FS`/`File` APIs; decouples host syscall error shapes from wasm-facing ABI.
- **Risks:** Numeric stability depends on append-only constant evolution due to `iota`. It is intentionally a subset, so unmapped OS errors collapse elsewhere (often `EIO`).
- **Study notes:** Cross-check with WASI error enums and callers that rely on specific codes (especially `ENOTSUP`, sockets, symlink ops).

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/error.go`
- **Purpose:** Normalizes Go/OS errors into `Errno`.
- **Important symbols/configuration:** `UnwrapOSError(err)` (maps common `fs` sentinels + delegates to `errorToErrno`), `underlyingError` (unwraps `*os.PathError`, `*os.LinkError`, `*os.SyscallError`).
- **Dependencies:** `io`, `io/fs`, `os`, plus platform `errorToErrno`.
- **Integration role:** Entry point used by adapters to consistently translate host errors.
- **Risks:** Treats `io.EOF` as success by design (read semantics), which can surprise code expecting EOF as explicit signal. Only unwraps specific wrapper types.
- **Study notes:** Inspect call sites to ensure EOF/short-read handling follows this API’s “repeat until n==0” convention.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/file.go`
- **Purpose:** Defines the write-capable file abstraction used by wazero/WASI-facing filesystem logic.
- **Important symbols/configuration:** `File` interface with metadata (`Dev`, `Ino`, `Stat`), read/write (`Read/Pread/Write/Pwrite`), position (`Seek`), directory iteration (`Readdir`), mutating ops (`Truncate/Utimens`), durability (`Sync/Datasync`), lifecycle (`Close`), append-mode controls.
- **Dependencies:** `github.com/tetratelabs/wazero/sys` for `Inode`/`Stat_t`; package-local `Dirent`, `Errno`.
- **Integration role:** ABI bridge between host file handles and wasm syscalls; comments define required POSIX-like behavior and cross-platform caveats.
- **Risks:** Contract-heavy interface: incorrect EOF/offset/flag behavior causes subtle WASI incompatibility. `ENOSYS`/no-op exceptions (`Sync`, `Datasync`, `Close`) must be implemented exactly.
- **Study notes:** Validate concrete implementations against documented per-method errno expectations, especially directory seek/readdir and negative offset handling.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/fs.go`
- **Purpose:** Defines write-capable filesystem abstraction (`FS`) wrapping path-based operations needed for WASI-like hosts.
- **Important symbols/configuration:** `OpenFile`, `Stat/Lstat`, mkdir/chmod/rename/rmdir/unlink/link/symlink/readlink, path-based `Utimens`; strict Errno-based contracts and path-relative semantics.
- **Dependencies:** `io/fs`, `github.com/tetratelabs/wazero/sys`.
- **Integration role:** Top-level filesystem capability surface consumed by runtime/adapters before per-file operations.
- **Risks:** Strong OS-difference handling required (Windows symlink/remove semantics, permission behavior). Comment typo says “return ENO” (likely means `ENOSYS`), which could confuse implementers.
- **Study notes:** Compare actual adapter behavior vs documented error matrix, especially link/symlink and directory/file mismatch cases.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/oflag.go`
- **Purpose:** Defines portable open flags used by `FS.OpenFile`.
- **Important symbols/configuration:** `type Oflag uint32`; access modes `O_RDONLY`, `O_RDWR`, `O_WRONLY` (mutually exclusive), then bitflags (`O_APPEND` … `O_TRUNC`) via `1 << iota`.
- **Dependencies:** None.
- **Integration role:** Shared flag language across adapters and callers independent of host `os` package gaps.
- **Risks:** Mixed enum style: first three are not bitflags, later values are. Numeric assumptions are unsafe; code must treat access mode and bitmask flags separately.
- **Study notes:** Check parsers/helpers that decode `Oflag` for correct separation of access mode from additive flags.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno.go`
- **Purpose:** Non-Plan9/AIX mapping between `syscall.Errno` and package `Errno`, plus reverse unwrap.
- **Important symbols/configuration:** Build tag `!(plan9 || aix)`; `syscallToErrno(err)` switch map; `(Errno).Unwrap() error` returning `syscall.Errno`.
- **Dependencies:** `syscall`.
- **Integration role:** Platform conversion backbone used by `errorToErrno` implementations.
- **Risks:** Unknown syscall errno collapses to `EIO`, potentially losing specificity. Mapping completeness affects observable wasm error behavior.
- **Study notes:** Audit for missing errno values relevant to newer filesystem/socket operations.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_notwindows.go`
- **Purpose:** Default non-Windows error translation entry point.
- **Important symbols/configuration:** Build tag `!windows`; `errorToErrno(err)` prioritizes already-typed `Errno`, then `syscallToErrno`, else `EIO`.
- **Dependencies:** package-local `syscallToErrno`.
- **Integration role:** Central fallback for Unix-like platforms.
- **Risks:** Non-`syscall.Errno` custom errors degrade to `EIO` unless wrapped/unwrapped earlier.
- **Study notes:** Confirm adapters wrap host errors with known types so this path preserves meaningful errno.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_unsupported.go`
- **Purpose:** Stub for unsupported syscall-errno mapping platforms.
- **Important symbols/configuration:** Build tag `plan9 || aix`; `syscallToErrno` always `(0, false)`.
- **Dependencies:** None.
- **Integration role:** Forces higher-level conversion paths to use generic fallbacks on these OSes.
- **Risks:** Reduced fidelity on Plan9/AIX; many errors may become `EIO` through callers.
- **Study notes:** If portability to these OSes matters, this file marks a deliberate capability gap.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/syscall_errno_windows.go`
- **Purpose:** Windows-specific error translation logic.
- **Important symbols/configuration:** `errorToErrno(err)` handles `Errno` and `windows.Errno`, with explicit mappings (`ERROR_ALREADY_EXISTS`→`EEXIST`, `ERROR_DIR_NOT_EMPTY`→`ENOTEMPTY`, several access/handle/socket errors→`EBADF`, etc.), then fallback through `syscallToErrno`.
- **Dependencies:** `golang.org/x/sys/windows` and package-local `syscallToErrno`.
- **Integration role:** Normalizes Windows-native errors to POSIX-like wasm-facing errors.
- **Risks:** Intentional remaps (e.g., `ERROR_ACCESS_DENIED`→`EBADF`) may hide permission-vs-descriptor distinctions; correctness depends on call-context assumptions.
- **Study notes:** Review Windows adapter call sites to ensure these remaps align with expected WASI semantics per operation type.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/time.go`
- **Purpose:** Defines timestamp sentinel used by utimens APIs.
- **Important symbols/configuration:** `UTIME_OMIT = math.MinInt64`.
- **Dependencies:** `math`.
- **Integration role:** Shared convention for “keep existing atim/mtim” in `FS.Utimens` and `File.Utimens`.
- **Risks:** Implementations lacking native omit support must emulate via stat+set, which can introduce race windows.
- **Study notes:** Check concrete utimens implementations for correct `UTIME_OMIT` handling and precision retention.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/sys/unimplemented.go`
- **Purpose:** Provides forward-compatible base structs (`UnimplementedFS`, `UnimplementedFile`) with default method behavior.
- **Important symbols/configuration:** `UnimplementedFS` methods return `ENOSYS`; `UnimplementedFile` mostly returns `ENOSYS`, but `Dev/Ino/IsDir` return zero-values with success, and `Sync/Datasync/Close` are success no-ops.
- **Dependencies:** `io/fs`, `github.com/tetratelabs/wazero/sys`.
- **Integration role:** Intended embedding target so implementations remain source-compatible as interfaces evolve.
- **Risks:** Silent success defaults (`Sync`, `Datasync`, `Close`, metadata zero-values) can mask incomplete implementations if tests only check for non-errors.
- **Study notes:** In downstream adapters, override every operation required by the runtime path; treat embedded defaults as scaffolding, not production behavior.

