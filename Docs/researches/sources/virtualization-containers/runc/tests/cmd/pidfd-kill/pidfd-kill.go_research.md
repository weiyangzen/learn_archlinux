# Research: sources/virtualization-containers/runc/tests/cmd/pidfd-kill/pidfd-kill.go

Source group: `group-037057-e899880bdcf0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/tests/cmd/pidfd-kill/pidfd-kill.go`

**Purpose**
- Test-only helper binary for `runc` integration tests.
- Implements a consumer of `runc --pidfd-socket`: receives a pidfd over a Unix socket, waits for `SIGTERM`, then sends a configured signal to the target process via `pidfd_send_signal`.

**Important symbols / configuration**
- `usage` constant: documents intended test flow and CLI shape.
- `main()`:
  - Defines CLI (`urfave/cli/v3`) with flags:
    - `--signal` (default `SIGKILL`): signal name parsed by `unix.SignalNum`.
    - `--pid-file`: optional file to write this helper’s PID (removed on exit).
  - Validates exactly one positional arg (socket path).
  - Calls `recvPidfd(socketFile)` to receive fd.
  - Subscribes only to `SIGTERM` (`signal.Notify`), blocks until received.
  - Calls `unix.PidfdSendSignal(...)` using received pidfd.
- `recvPidfd(socketFile string)`:
  - `net.Listen("unix", socketFile)` + single `Accept`.
  - Converts accepted `UnixConn` to `*os.File` (`File()`).
  - Receives passed file descriptor via `cmsg.RecvFile(socket)`.

**Dependencies**
- Standard lib: `context`, `errors`, `fmt`, `net`, `os`, `os/signal`.
- External:
  - `github.com/urfave/cli/v3` for CLI plumbing.
  - `golang.org/x/sys/unix` for signal constants and `PidfdSendSignal`.
  - `github.com/opencontainers/runc/internal/cmsg` for SCM_RIGHTS fd transfer receive path.

**Integration role**
- Sits under `runc/tests/cmd`, so it is an auxiliary test executable, not production runtime code.
- Enables deterministic test orchestration: external test driver can trigger this process with `SIGTERM` and assert pidfd-based signaling behavior separately from direct PID signaling.

**Risks / edge cases**
- `unix.SignalNum(sigStr)` behavior on invalid names is not validated here; could map unexpectedly (potentially `0`/no-op semantics depending on platform behavior).
- Waits indefinitely for `SIGTERM` after pidfd receipt; test harness must terminate it correctly.
- Unix socket path lifecycle is minimal; if stale socket file exists, `Listen` may fail.
- Linux/pidfd feature dependency: requires kernel/runtime support for `pidfd_send_signal`.

**Study notes**
- Good minimal example of fd passing over Unix sockets (`SCM_RIGHTS`) consumption in Go.
- Shows a clean test pattern: decouple “receive pidfd” and “trigger signal send” via process signal synchronization.
- Useful reference when validating pidfd APIs in integration tests where target process identity must be race-resistant.

