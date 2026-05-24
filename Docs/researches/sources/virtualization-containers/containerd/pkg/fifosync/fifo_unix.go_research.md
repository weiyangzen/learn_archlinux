# Research: sources/virtualization-containers/containerd/pkg/fifosync/fifo_unix.go

Source group: `group-028516-abe68dbdc5d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/pkg/fifosync/fifo_unix.go`

### Purpose
Implements a Unix-only FIFO (named pipe) synchronization primitive for cross-process rendezvous in containerd. It wraps one FIFO path in interfaces (`Trigger`, `Waiter`) to provide a simple “proceed” signal between cooperating processes.

### Important Symbols / Configuration
- `Trigger` interface:
  - `Name() string`
  - `Trigger() error`
- `Waiter` interface:
  - `Name() string`
  - `Wait() error`
- `type fifo struct { name string }`: shared concrete implementation.
- Constructors:
  - `NewTrigger(name, mode)` / `NewWaiter(name, mode)` both call internal `new(...)`.
  - `new(name, mode)`:
    - `os.Stat` checks whether path exists.
    - Verifies existing file is a named pipe (`os.ModeNamedPipe`).
    - Creates FIFO via `unix.Mkfifo(name, mode)` when absent.
- Conversion helpers:
  - `AsTrigger() Trigger`
  - `AsWaiter() Waiter`
- Runtime behavior:
  - `Trigger()` opens FIFO read-only (`os.O_RDONLY`) and drains (`io.ReadAll`).
  - `Wait()` opens FIFO write-only (`unix.O_WRONLY`) and writes one byte (`"0"`).

### Dependencies
- Standard library: `errors`, `fmt`, `io`, `os`
- Syscall layer: `golang.org/x/sys/unix` for `Mkfifo`, `Open`, `Write`, `Close`
- Build tag: `//go:build unix` restricts this implementation to Unix-like systems.

### Integration Role
Likely used in process lifecycle coordination (e.g., parent/child or shim/runtime handshake) where blocking FIFO open/read/write provides synchronization without sockets or shared memory. The interface layer allows code to depend on abstract roles (`Trigger`/`Waiter`) rather than raw file operations.

### Risks / Caveats
- Naming can be counterintuitive:
  - `Trigger.Trigger()` performs FIFO **read**.
  - `Waiter.Wait()` performs FIFO **write**.
  This is valid for FIFO synchronization semantics but easy to misuse.
- Potential indefinite blocking:
  - FIFO open/read/write can block until peer endpoint is present.
- No timeout/cancellation/context support.
- File lifecycle is not managed here (no cleanup/unlink).
- `Wait()` writes a fixed byte; payload content is irrelevant and not validated.

### Study Notes
- Core pattern: use FIFO endpoint blocking semantics as a synchronization barrier.
- Constructor safety checks are important: existing non-FIFO paths are rejected.
- `EEXIST` handling in `Mkfifo` supports races between creators.
- To understand full behavior, inspect call sites to see which process is assigned `Trigger` vs `Waiter` and expected ordering.

