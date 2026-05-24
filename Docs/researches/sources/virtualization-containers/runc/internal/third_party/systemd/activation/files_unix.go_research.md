# Research: sources/virtualization-containers/runc/internal/third_party/systemd/activation/files_unix.go

Source group: `group-037029-86053fee505e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/internal/third_party/systemd/activation/files_unix.go`

**Purpose**
- Implements Unix-side systemd socket activation FD discovery for `runc`’s vendored `activation` package.
- Reads systemd-provided env vars and converts inherited file descriptors into `[]*os.File` in preserved order.

**Important symbols / configuration**
- `listenFdsStart = 3`: matches systemd’s `SD_LISTEN_FDS_START` convention.
- `Files() []*os.File`:
  - Validates `LISTEN_PID` equals current process PID.
  - Parses `LISTEN_FDS` to determine descriptor count.
  - Optionally maps `LISTEN_FDNAMES` (`:`-separated) to file names.
  - Marks each fd `FD_CLOEXEC` via `syscall.CloseOnExec(fd)`.
  - Wraps fds with `os.NewFile(uintptr(fd), name)`.

**Dependencies**
- Standard library only: `os`, `strconv`, `strings`, `syscall`.
- Build tag `//go:build !windows` restricts to non-Windows targets.
- Partial copy from `coreos/go-systemd` to avoid pulling broader dependency surface (notably `crypto/tls` via upstream module graph).

**Integration role**
- Acts as low-level bridge between systemd socket activation protocol and higher-level runtime networking/socket setup in the `runc` tree.
- Likely consumed by callers that need pre-opened sockets from PID 1/service manager without explicit bind/listen in-process.

**Risks / edge cases**
- Returns `nil` on any parse/validation failure; callers must distinguish “no activation fds” vs malformed environment only by behavior, not error detail.
- Uses process-global environment; concurrent env mutation elsewhere in process could cause inconsistent reads.
- `CloseOnExec` is set eagerly; correct for most daemon behavior, but could surprise code expecting inherited fds across future `exec`.
- No explicit clearing/unsetting of `LISTEN_*` env vars after read (some implementations sanitize to prevent accidental reuse by child logic).

**Study notes**
- Compare behavior with current upstream `go-systemd/activation` for drift (error handling, env sanitization, naming behavior).
- Trace call sites in this repo to confirm nil-handling contract and whether socket type validation (stream/datagram) happens later.
- If debugging activation issues, verify runtime env values (`LISTEN_PID`, `LISTEN_FDS`, `LISTEN_FDNAMES`) and fd table starting at 3.

