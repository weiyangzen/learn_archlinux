# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/udp/udp.go

Source group: `group-035464-2fbf6514857c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/udp/udp.go`

### Purpose
Implements parent-side startup for UDP port forwarding in RootlessKit’s builtin port driver. It binds a UDP listener on the parent namespace, creates a `udpproxy.UDPProxy`, and wires backend connection setup to obtain a UDP socket from the child process via SCM_RIGHTS over a control socket.

### Important symbols / configuration
- `Run(socketPath string, spec port.Spec, stopCh <-chan struct{}, stoppedCh chan error, logWriter io.Writer) error`
  - Main entrypoint.
  - Uses `spec.Proto`, `spec.ParentIP`, `spec.ParentPort` for listener bind.
- `net.ResolveUDPAddr` + `net.ListenUDP`
  - Parent-facing UDP bind logic.
- `udpproxy.UDPProxy{ ... }`
  - `Listener`: bound UDP socket.
  - `LogWriter`: external log sink.
  - `BackendDial`: lazy connector to child-side UDP backend.
- `BackendDial` flow:
  1. `msg.ConnectToChildWithRetry(socketPath, spec, 10)` retrieves fd from child.
  2. `os.NewFile` wraps fd.
  3. `net.FileConn` converts to `net.Conn`.
  4. Type assertion to `*net.UDPConn`.

### Dependencies
- Internal packages:
  - `pkg/port` (`port.Spec`)
  - `pkg/port/builtin/msg` (SCM_RIGHTS fd transfer)
  - `pkg/port/builtin/parent/udp/udpproxy` (actual UDP proxy loop)
- Stdlib:
  - `net`, `os`, `strconv`, `io`, `fmt`

### Integration role
This is orchestration glue between:
- parent network bind point (`ListenUDP`)
- child namespace backend socket acquisition (`msg.ConnectToChildWithRetry`)
- forwarding engine (`udpproxy.UDPProxy.Run`)
It is likely invoked by higher-level port-driver management that owns lifecycle channels (`stopCh`, `stoppedCh`).

### Risks / edge cases
- `stoppedCh` send+close is unconditional on stop; if caller also closes/sends, panic risk (contract-sensitive).
- Stop goroutine uses a `for { select { ... } }` with single case; functionally fine but redundant loop.
- `BackendDial` retries fixed at `10`; no configurability shown.
- Type assertion failure path (`FileConn` not `*net.UDPConn`) is guarded, but indicates strict fd-type assumptions.
- `udpp.Run()` is launched without wait/join; startup errors inside proxy are not surfaced through `Run` return.

### Study notes
- Trace where `port.Spec` is populated to understand protocol/addr constraints.
- Review `udpproxy.UDPProxy.Run/Close` for packet forwarding behavior, error handling, and concurrency guarantees.
- Review `msg.ConnectToChildWithRetry` to confirm retry interval/backoff and fd ownership semantics.

