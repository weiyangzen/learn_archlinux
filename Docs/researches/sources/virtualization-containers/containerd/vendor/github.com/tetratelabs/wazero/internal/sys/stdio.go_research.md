# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sys/stdio.go

Source group: `group-029011-ada4fae50a39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sys/fs.go`

- **Purpose:** Core WASI-like FD and filesystem context layer for wazero internals. Manages stdio/preopens/sockets, file descriptor table operations, directory read caching, and guest-path normalization.
- **Important symbols/configuration:**
  - `FdStdin`, `FdStdout`, `FdStderr`, `FdPreopen` (preopen starts at fd `3`, matching common WASI/POSIX expectations).
  - `FileEntry` (`Name`, `IsPreopen`, `FS`, `File`, optional `direntCache`).
  - `DirentCache` implements sliding-window caching for `fd_readdir`, injects `"."` and `".."`, tracks `countRead`/`eof`.
  - `FSContext` with `FileTable` (`descriptor.Table[int32,*FileEntry]`) and ops: `OpenFile`, `LookupFile`, `CloseFile`, `Close`, `Renumber`, `SockAccept`.
  - `InitFSContext` wires stdin/stdout/stderr, preopened filesystems (`lazyDir`), and TCP listeners as preopens.
  - `StripPrefixesAndTrailingSlash` strips leading `./` and `/`, trailing `/`, normalizes `"."` to empty.
- **Dependencies:** `experimental/sys` interfaces, `descriptor.Table`, `fsapi` adapters, `sock` TCP abstractions, `sysfs` listener/file wrappers, Go `io/fs/net`.
- **Integration role:** Main runtime bridge from WASI-style syscalls to host-backed files/sockets; this is where per-module FD state is established and mutated.
- **Risks:**
  - `FSContext.openedFiles` explicitly not goroutine-safe.
  - `FileEntry.Name` can drift after rename (commented in code).
  - `DirentCache` intentionally rejects some backward positions (`ENOENT`) to avoid full-directory buffering; compatibility depends on caller behavior.
  - `Renumber` behavior for already-open target FDs is implementation-defined; this code closes target first.
  - `InitFSContext` indexes `guestPaths[i]` directly; caller must keep slices aligned.
  - Path helper strips prefixes but is not full canonicalization (`..` handling must be enforced elsewhere).
- **Study notes:** Read this together with WASI `fd_readdir` semantics and `/RATIONALE.md` references in comments; test cases around rewind, partial reads, and socket preopen behavior are especially important.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sys/lazy.go`

- **Purpose:** Lazy opener for preopened directories; defers actual `OpenFile(".")` until first operation.
- **Important symbols/configuration:**
  - `lazyDir` has `fs` (source FS) and cached `f` (opened file), compile-time asserted to implement `experimental/sys.File`.
  - Most methods (`Dev`, `Ino`, `IsDir`, `Seek`, `Stat`, `Readdir`, `Sync`, etc.) delegate via `file()`.
  - `file()` opens `"."` with `O_RDONLY`; `ENOENT` means “not available” (`false`), any other errno panics.
  - `SetAppend`/`SetNonblock` return `EISDIR`; `Poll` returns `ENOSYS`.
- **Dependencies:** `experimental/sys`, `internal/fsapi` (`Pflag` for `Poll`), `wazero/sys` stat/inode types.
- **Integration role:** Used by `InitFSContext` for preopened FS entries so startup doesn’t eagerly open every preopen.
- **Risks:**
  - Unexpected open errors trigger `panic`, so this path assumes strict errno contract.
  - No locking around lazy initialization.
  - `ENOENT` is surfaced as `EBADF` through callers, which may mask root cause detail.
- **Study notes:** Useful to compare with eager-open alternatives and to confirm behavior after `Close` + reuse attempts.

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sys/stdio.go`

- **Purpose:** Implements stdio file objects and adapters for module FD 0/1/2 with safe fallbacks.
- **Important symbols/configuration:**
  - `StdinFile` wraps arbitrary `io.Reader`; `writerFile` wraps arbitrary `io.Writer`.
  - `noopStdinFile` returns EOF immediately; `noopStdoutFile` discards writes.
  - `noopStdioFile.Stat()` reports device-like mode (`modeDevice`) and `Nlink:1`.
  - `stdinFileEntry`/`stdioWriterFileEntry`: if underlying object is `*os.File`, use `sysfs.NewStdioFile`; if nil, use noop; otherwise wrap generic reader/writer.
- **Dependencies:** `experimental/sys` errno mapping (`UnwrapOSError`), `fsapi` polling flags, `sysfs` stdio wrapper, Go `io/os`.
- **Integration role:** Bootstraps preopen stdio entries inserted by `InitFSContext`, ensuring WASI-visible stdio exists even with nil host streams.
- **Risks:**
  - Nil stdout/stderr silently discard output.
  - `noopStdinFile.Poll(POLLIN)` always ready while always EOF; callers must handle zero-byte reads correctly.
  - Nonblocking controls largely unimplemented (`ENOSYS`) in noop path.
- **Study notes:** Track where host `*os.File` path is required for real FD semantics (poll/nonblock/dup behavior).

## FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/sys/sys.go`

- **Purpose:** Defines module-scoped runtime `Context` (args/env, clocks, sleep/yield, RNG, FS context) and constructor/validation logic.
- **Important symbols/configuration:**
  - `Context` fields for `args/environ` and their precomputed null-terminated sizes.
  - Time APIs: `Walltime`, `WalltimeNanos`, `Nanotime`, plus resolution getters.
  - `RandSource` and `FS()` accessors.
  - `NewContext(...)` validates args/env sizes and NUL-free bytes, applies provided hooks or deterministic fake defaults from `internal/platform`, then initializes FS via `InitFSContext`.
  - `clockResolutionInvalid` bounds resolutions to `[1ns, 1h]`.
  - `nullTerminatedByteCount` enforces max element count and total encoded size.
- **Dependencies:** `internal/platform` fake clock/rand/sleep/yield implementations, `experimental/sys` FS types, `sys` public type aliases.
- **Integration role:** Central object passed to host-function layers; defines the module’s observable “system” behavior.
- **Risks:**
  - Mismatched `fs` and `guestPaths` lengths are not checked here (failure/panic risk delegated to `InitFSContext` indexing).
  - Deterministic fake defaults are great for tests but surprising if used unintentionally in production-like setups.
  - Resolution validation may reject edge custom clocks if caller assumptions differ.
- **Study notes:** This is the constructor choke-point; any sandbox policy, deterministic behavior, or host integration customization should be reviewed here first.

