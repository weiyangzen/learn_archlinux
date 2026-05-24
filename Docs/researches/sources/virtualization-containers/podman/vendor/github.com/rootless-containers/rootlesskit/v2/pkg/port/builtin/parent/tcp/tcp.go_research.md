# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/tcp/tcp.go

Source group: `group-035463-a7f009fa7636`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/parent/tcp/tcp.go`

### Purpose
Implements the parent-side TCP port-forwarding loop for RootlessKit’s builtin port driver.  
It listens on the parent namespace (`spec.ParentIP:spec.ParentPort`), accepts inbound TCP connections, requests a corresponding child-side socket FD via Unix socket/SCM_RIGHTS, and then bidirectionally proxies traffic.

### Important symbols / configuration
- `Run(...) error`
  - Entry point for this TCP forwarder.
  - Binds listener using `net.Listen(spec.Proto, net.JoinHostPort(...))`.
  - Spawns:
    - accept loop goroutine writing accepted conns to `newConns`
    - dispatcher goroutine consuming `newConns`, launching `copyConnToChild(...)` per conn, and handling `stopCh`
  - On shutdown path, sends `ln.Close()` result to `stoppedCh` and closes `stoppedCh`.
- `copyConnToChild(...) error`
  - Calls `msg.ConnectToChildWithRetry(socketPath, spec, 10)` to receive child FD (SCM_RIGHTS).
  - Wraps FD with `os.NewFile` + `net.FileConn`.
  - Calls `bicopy(parentConn, childConn, stopCh)`.
- `bicopy(x, y net.Conn, quit <-chan struct{})`
  - Full-duplex proxy with two `io.Copy` brokers.
  - Uses TCP half-close semantics (`CloseRead`/`CloseWrite`) when possible.
  - Waits for either quit signal or both copy directions to finish, then closes both conns and waits for completion.

### Dependencies
- Stdlib: `net`, `io`, `os`, `strconv`, `sync`, `fmt`.
- Internal packages:
  - `port.Spec` (protocol/IP/port metadata)
  - `msg.ConnectToChildWithRetry` (parent-child FD handoff over control socket)

### Integration role
This file is one transport-specific backend (`tcp`) under RootlessKit builtin parent port forwarding. It is invoked by higher-level port management code when a TCP mapping is configured, bridging host-side listener traffic into child/rootless network namespace endpoints.

### Risks / edge cases
- `newConns` is unbuffered: accept loop can block if dispatcher is stalled.
- On listener close, accept loop logs `accept: <err>`; benign shutdown may still appear as error-like log noise.
- Per-connection goroutine has no concurrency limit; heavy inbound load can increase goroutine/memory pressure.
- `io.Copy` has no deadlines; stuck peers may hold resources until external close/stop.
- Shutdown signaling relies on `stopCh`; individual connection teardown waits on `bicopy` behavior and socket close propagation.

### Study notes
- Key mechanism to understand: SCM_RIGHTS FD passing from child allocator (`msg` package) to parent proxy.
- `bicopy` half-close handling is important for protocols expecting FIN semantics.
- Compare with UDP implementation in sibling package to understand transport-specific lifecycle differences.


