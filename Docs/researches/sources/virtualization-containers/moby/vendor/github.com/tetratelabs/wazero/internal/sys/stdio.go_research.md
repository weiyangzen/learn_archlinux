# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sys/stdio.go

Source group: `group-034016-28b639c12c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sys/fs.go`

**Purpose**
- Core FD and filesystem runtime for wazero’s internal `sys.Context`: stdio FD constants, open-file table, preopen handling, directory entry caching, socket accept, and path normalization.

**Important symbols/config**
- `FdStdin/FdStdout/FdStderr/FdPreopen`: POSIX-like FD layout (`FdPreopen == 3`).
- `FileEntry`: guest-visible file handle metadata (`Name`, `IsPreopen`, `FS`, adapted `File`, optional `direntCache`).
- `DirentCache`: sliding-window cache for `fd_readdir` behavior, with synthetic `"."`/`".."` support.
- `FSContext`: owns `openedFiles` (`descriptor.Table[int32,*FileEntry]`), with `OpenFile`, `CloseFile`, `Renumber`, `SockAccept`, `Close`.
- `InitFSContext`: seeds stdio, preopened FS roots (as `lazyDir`), and TCP listener preopens.
- `StripPrefixesAndTrailingSlash`: sanitizes leading `/` and `./`, strips trailing `/`.

**Dependencies**
- Internal: `descriptor`, `fsapi`, `sysfs`, `sock` API adapter.
- External-ish wazero API: `experimental/sys` interfaces and errno model.
- Go stdlib: `io`, `io/fs`, `net`.

**Integration role**
- This is the bridge between WASI-like guest syscalls and host resources, especially FD lifecycle and directory traversal semantics expected by wasi-libc/tests.

**Risks / edge cases**
- `FSContext.openedFiles` is explicitly not goroutine-safe.
- `DirentCache.Read`: `countToRead := int(n - 2)` can underflow when `n < 2` (except `n==0` handled), potentially requesting a huge `Readdir`.
- `InitFSContext` indexes `guestPaths[i]` assuming exact alignment with `fs`; mismatch can panic.
- `Renumber` ignores close error on replaced `to` FD.
- `Close` returns only the last close errno, losing earlier failures.
- `FileEntry.Name` can drift after rename (documented).

**Study notes**
- Review `/RATIONALE.md` references for dot-entry and re-read semantics.
- Track how callers constrain `fd_readdir` `n`; confirm whether `n==1` is possible.
- Check syscall layer guarantees around `fs` and `guestPaths` length matching.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sys/lazy.go`

**Purpose**
- Implements a lazily-opened directory file (`lazyDir`) used for preopens: defers `OpenFile(".")` until first real operation.

**Important symbols/config**
- `lazyDir` fields: `fs` (source FS), `f` (cached opened file), embeds `DirFile`.
- `file()`: opens once with `O_RDONLY`; maps `ENOENT` to “not present”, panics on unexpected errno.
- Most methods (`Dev`, `Ino`, `IsDir`, `Seek`, `Stat`, `Readdir`, `Sync`, `Datasync`, `Utimens`) forward to underlying file or return `EBADF` if unresolved.
- `SetAppend`/`SetNonblock` return `EISDIR`; `Poll` returns `ENOSYS`.

**Dependencies**
- `experimental/sys` file/fs interfaces and errno.
- `internal/fsapi` for `Poll` signature.
- `wazero/sys` types (`Inode`, `Stat_t`).

**Integration role**
- Used by `InitFSContext` for preopened directories so startup avoids immediate host open operations and failures until needed.

**Risks / edge cases**
- `file()` panics on unexpected FS errors (hard fail path).
- `ENOENT` becomes `EBADF` at method level; may hide underlying cause.
- No synchronization around lazy init (`d.f`), so concurrent first use is unsafe.

**Study notes**
- Verify expected errno mapping in upper syscall handlers.
- Confirm whether panic-on-non-ENOENT is intentional invariant or should be recoverable.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sys/stdio.go`

**Purpose**
- Defines stdio file adapters and no-op fallbacks for stdin/stdout/stderr file descriptors.

**Important symbols/config**
- `StdinFile`: wraps arbitrary `io.Reader` with `Read` -> errno conversion.
- `writerFile`: wraps arbitrary `io.Writer` with `Write` -> errno conversion.
- `noopStdinFile`: always EOF, `POLLIN` ready.
- `noopStdoutFile`: discard-like writer (`len(buf), 0`).
- `noopStdioFile.Stat`: returns device-like mode (`modeDevice` from `fs.go`) and `Nlink:1`.
- Factory funcs:
  - `stdinFileEntry(r)`: nil -> noop, `*os.File` -> `sysfs.NewStdioFile(true, f)`, else `StdinFile`.
  - `stdioWriterFileEntry(name,w)`: nil -> noop, `*os.File` -> `sysfs.NewStdioFile(false, f)`, else `writerFile`.

**Dependencies**
- `sysfs.NewStdioFile` for real OS file-backed stdio handling.
- `experimental/sys` errno unwrapping and file interfaces.
- `fsapi` for poll flags.

**Integration role**
- Called by `InitFSContext` to populate FD 0/1/2 safely and uniformly across nil/custom/file-backed streams.

**Risks / edge cases**
- `noopStdinFile.Poll` always ready for `POLLIN` even though reads EOF; consumers must handle zero-byte read correctly.
- `SetNonblock` is mostly unsupported (`ENOSYS`) for noop stdio.
- Behavior differs between `*os.File` and generic reader/writer wrappers (OS-level semantics vs pure stream wrappers).

**Study notes**
- Compare poll/read interaction with guest runtimes that expect blocking stdin semantics.
- Inspect `sysfs.NewStdioFile` for platform-specific behavior.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/sys/sys.go`

**Purpose**
- Builds and exposes module-scoped system context: argv/env, clocks/sleep/yield, randomness, and FS context initialization.

**Important symbols/config**
- `Context` fields: args/environ byte slices and encoded sizes; wall/nano clocks + resolutions; sleep/yield funcs; rand source; `FSContext`.
- `NewContext(...)`: central constructor with validation and default injection.
- `DefaultContext(fs)`: test helper wrapper around `NewContext`.
- `clockResolutionInvalid`: bounds check `[1ns, 1h]`.
- `nullTerminatedByteCount`: validates max count, max encoded size, and rejects NUL bytes.

**Dependencies**
- `internal/platform`: fake/default implementations (`FakeRandSource`, fake clocks/sleep/yield).
- `experimental/sys` for FS type in constructor.
- `wazero/sys` clock/type APIs.
- Go `time`, `net`, `io`, `errors`, `fmt`.

**Integration role**
- Entry point for host-function runtime wiring; ensures deterministic defaults when user does not provide host resources.

**Risks / edge cases**
- `max` applies to both element count and total encoded byte size; misconfiguration can reject valid large env/args unexpectedly.
- `nullTerminatedByteCount` strictly forbids embedded NUL, which may surprise callers passing raw byte arrays.
- Final FS initialization error path (`InitFSContext`) bubbles up; context may be partially initialized but not returned.

**Study notes**
- Confirm callers choose sensible `max` relative to expected argv/env payload.
- Verify fake platform defaults are acceptable outside tests (determinism/security expectations).

