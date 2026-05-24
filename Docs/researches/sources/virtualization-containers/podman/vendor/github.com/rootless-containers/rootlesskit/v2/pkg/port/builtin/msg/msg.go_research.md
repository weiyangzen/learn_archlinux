# Research: sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/msg/msg.go

Source group: `group-035460-de3b895d6be5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/github.com/rootless-containers/rootlesskit/v2/pkg/port/builtin/msg/msg.go`

**Purpose**
- Defines the control-plane message contract between parent and child processes for RootlessKit builtin port forwarding over a Unix socket.
- Sends JSON-framed requests (`init`, `connect`) and receives either status (`Reply`) or a passed socket FD via Unix OOB/SCM_RIGHTS.

**Important symbols / configuration**
- `RequestTypeInit`, `RequestTypeConnect`: protocol operation types.
- `Request`: fields include transport (`Proto`), child target (`IP`, `Port`), parent binding (`ParentIP`), and detected `HostGatewayIP`.
- `Reply`: currently only `Error` string; data-plane FD is not in JSON, it is passed as OOB.
- `Initiate(*net.UnixConn)`: init handshake; write request, `CloseWrite`, read reply, `CloseRead`.
- `ConnectToChild(*net.UnixConn, port.Spec)`: sends connect request, receives exactly one FD from OOB.
- `ConnectToChildWithSocketPath`: convenience dial wrapper.
- `ConnectToChildWithRetry`: linear-ish retry delay (`i*5ms`), no exponential backoff/jitter.
- `parseFDFromOOB`: strict parser requiring one control message and one FD.

**Dependencies**
- Internal:
  - `lowlevelmsgutil` for length-prefixed JSON marshal/unmarshal.
  - `port.Spec` for forwarding spec input.
- External:
  - `net`, `time`, `errors`, `fmt`.
  - `golang.org/x/sys/unix` for SCM parsing and EINTR handling.

**Integration role**
- Acts as the IPC client-side helper for the builtin port driver: caller requests child-side socket creation/lookup and receives a live socket FD to use for forwarding.
- Bridges high-level port spec into low-level Unix domain socket FD passing.

**Risks / edge cases**
- `hostGatewayIP()` picks first non-loopback IPv4 from `InterfaceAddrs`; ambiguous on multi-NIC hosts, empty on failure/IPv6-only.
- `ConnectToChild` enforces exact OOB length (`oobN == unix.CmsgSpace(4)`), which may be brittle if ancillary layout differs.
- `Reply.Error` from server is not checked in `Initiate`; assumes unmarshal success implies success.
- Retry strategy is basic and potentially too aggressive under startup races (`TODO: backoff`).
- Returned FD ownership/lifecycle is caller-managed; leaks possible if caller forgets close.

**Study notes**
- This file is protocol-client plumbing, not listener/socket creation logic itself.
- Key behavior to trace next: server-side handling of `RequestTypeConnect` and how `port.Spec` fields (`ParentIP`, `HostGatewayIP`) are interpreted.
- For robustness review, compare ancillary-message assumptions with server send path and cross-platform Unix behavior.

