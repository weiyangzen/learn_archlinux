# Research: sources/virtualization-containers/runc/internal/cmsg/cmsg.go

Source group: `group-037025-1e2051af1c53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/runc/internal/cmsg/cmsg.go`

**Purpose**
- Provides small helpers for passing file descriptors over `AF_UNIX` sockets via `SCM_RIGHTS`.
- Wraps low-level `recvmsg/sendmsg` behavior into `RecvFile`, `SendFile`, and `SendRawFd`.

**Important symbols / configuration**
- `const MaxNameLen = 4096`
  - Upper bound for the filename payload sent alongside the FD.
  - `RecvFile` enforces returned name length is `< MaxNameLen`.
- `var oobSpace = unix.CmsgSpace(4)`
  - Allocates control-message buffer for exactly one `int32` FD (assumption documented in comment).
- `RecvFile(socket *os.File) (*os.File, error)`
  - Calls `unix.Recvmsg(..., MSG_CMSG_CLOEXEC)`, retries on `EINTR`.
  - Validates normal payload length (`n`) and OOB length (`oobn`).
  - Parses *all* SCM rights and defers cleanup of extra/errored FDs to avoid descriptor leaks.
  - Strictly requires exactly one SCM and exactly one FD; otherwise errors.
- `SendFile(socket, file *os.File) error`
  - Sends `file.Name()` plus `file.Fd()`.
  - Uses `runtime.KeepAlive(file)` to ensure descriptor validity through send call.
- `SendRawFd(socket *os.File, msg string, fd uintptr) error`
  - Builds rights payload via `unix.UnixRights(int(fd))`.
  - Uses internal `linux.Sendmsg` wrapper for transmission.

**Dependencies**
- Stdlib: `fmt`, `os`, `runtime`.
- External/system: `golang.org/x/sys/unix` (`Recvmsg`, cmsg parsing, SCM constants, fd close).
- Internal: `github.com/opencontainers/runc/internal/linux` (`Sendmsg` wrapper).

**Integration role**
- Internal utility layer for components that need FD handoff between runc processes (or process boundaries) over Unix sockets.
- Encapsulates tricky ancillary-data handling and lifecycle cleanup, reducing repeated low-level socket code elsewhere.

**Risks / edge cases**
- FD size assumption (`CmsgSpace(4)`) is explicit; tied to `UnixRights` int32 expectation.
- Strict `oobn == oobSpace` and single-SCM/single-FD checks can reject messages with valid-but-extra ancillary data.
- `MaxNameLen` hard cap can fail `SendFile` for very long path names.
- `RecvFile` trusts sender-provided filename bytes as metadata only; no validation/sanitization beyond length.

**Study notes**
- Good example of defensive SCM parsing: parse all rights first, then validate cardinality, with deferred close logic to prevent leaks.
- `MSG_CMSG_CLOEXEC` is important for fd safety across exec boundaries.
- Distinction between `SendFile` (name + fd semantics) and `SendRawFd` (raw primitive) indicates layered API design.

