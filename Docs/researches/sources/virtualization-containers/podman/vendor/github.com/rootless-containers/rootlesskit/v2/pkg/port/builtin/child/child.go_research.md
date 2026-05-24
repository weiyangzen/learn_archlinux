# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/child/child.go

Source group: `group-035459-2171ee9338b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/child/child.go`

**Purpose**
- Implements the RootlessKit builtin **child-side port driver** that accepts Unix-socket RPC requests and returns connected socket FDs to the caller (parent side).
- Supports init handshake and connect requests, optionally executing connect logic inside a detached network namespace.

**Important symbols / configuration**
- `NewDriver(logWriter io.Writer) port.ChildDriver`: constructor.
- `childDriver.RunChildDriver(opaque, quit, detachedNetNSPath)`:
  - Reads required opaque keys:
    - `opaquepkg.SocketPath`
    - `opaquepkg.ChildReadyPipePath`
  - Opens ready FIFO, starts `net.ListenUnix`, closes FIFO to signal readiness.
  - Accept loop exits cleanly on `quit` by closing listener.
- `routine(...)`:
  - Decodes `msg.Request` via `lowlevelmsgutil.UnmarshalFromReader`.
  - Dispatches by `req.Type`:
    - `msg.RequestTypeInit` -> `handleConnectInit`
    - `msg.RequestTypeConnect` -> `handleConnectRequest` (wrapped in `ns.WithNetNSPath` if `detachedNetNSPath` set).
- `handleConnectRequest(...)`:
  - Validates `req.Proto` (`tcp/tcp4/tcp6/udp/udp4/udp6`).
  - Normalizes dial network to `tcp`/`udp`.
  - Resolves target IP with fallback logic:
    - default `127.0.0.1`
    - may use `req.ParentIP` if not host-gateway and not `0.0.0.0`
    - validates explicit `req.IP` via `net.ParseIP`.
  - Dials target and passes duplicated FD over Unix socket using `unix.Sendmsg` + `unix.UnixRights`.
- `filer` interface: expects `File()` support (`*net.TCPConn`, `*net.UDPConn`).

**Dependencies**
- RootlessKit internals: `port`, `msg`, `opaque`, `lowlevelmsgutil`.
- CNI namespace helper: `github.com/containernetworking/plugins/pkg/ns`.
- Syscalls: `golang.org/x/sys/unix` (`Sendmsg`, `UnixRights`, `EINTR` retry).
- Standard net/os/strconv/strings/io.

**Integration role**
- Child process endpoint for RootlessKit port forwarding flow in Podman vendored code.
- Bridges RPC control plane (`msg.Request/Reply`) with actual data-plane socket creation.
- Key behavior: connection is created in child (possibly in target netns), then FD is transferred back for parent-side forwarding orchestration.

**Risks / edge cases**
- No explicit socket-path cleanup/unlink shown here (depends on caller lifecycle).
- One goroutine per accepted connection; no explicit concurrency limit.
- Security depends on Unix socket path permissions/trust boundary; code itself has no auth layer.
- IP fallback rules are non-trivial and could surprise when `ParentIP`/gateway values are set.
- `logWriter` field is currently unused in this file.

**Study notes**
- Read alongside sibling `parent` side to understand full FD-passing handshake (`Sendmsg`/`Recvmsg` contract).
- Trace `msg.Request` fields (`IP`, `ParentIP`, `HostGatewayIP`, `Port`, `Proto`) in caller path for routing decisions.
- NetNS behavior is concentrated in `routine`: only `connect` requests are namespace-switched.

