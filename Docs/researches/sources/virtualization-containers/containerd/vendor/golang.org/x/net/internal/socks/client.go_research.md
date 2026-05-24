# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/socks/client.go

Source group: `group-029128-a26447d05011`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/socks/client.go`

- Purpose: Implements the SOCKS5 client handshake/command exchange (`Dialer.connect`) and target parsing (`splitHostPort`) over an already-established proxy transport `net.Conn`.
- Important symbols/configuration:
  - `Dialer.connect(ctx, c, address)` drives method negotiation, optional auth callback, request encoding (IPv4/IPv6/FQDN), and reply parsing into `Addr`.
  - `noDeadline` and `aLongTimeAgo` are used to manage deadlines and force-unblock I/O on context cancellation.
  - `splitHostPort` validates `host:port` and enforces port range `1..65535`.
  - Protocol constants/types consumed here: `Version5`, `AuthMethod*`, `Reply`, `AddrType*`, `StatusSucceeded`.
- Dependencies:
  - Standard library: `context`, `net`, `io`, `strconv`, `time`, `errors`.
  - Internal package types from `socks.go`: `Dialer`, `AuthMethod`, `Reply`, `Addr`.
- Integration role:
  - Core wire-level engine called by higher-level APIs (`DialContext`, `DialWithConn`, `Dial`) in `socks.go`.
  - Returns proxy-assigned bound address (`net.Addr`) for wrapping in `Conn.boundAddr` or direct caller use.
- Risks:
  - Context cancellation path uses a goroutine and deadline mutation on shared conn; subtle if callers concurrently use the same conn.
  - For non-`context.Background()` contexts, deferred receive from `errCh` assumes goroutine always sends; current logic does, but coupling is tight.
  - Error text maps non-success replies to `"unknown error " + cmdErr.String()` even when reply code is known; wording is slightly misleading.
  - FQDN and auth method length limits are strict (255), causing hard failures on oversized inputs.
- Study notes:
  - Read alongside RFC 1928 framing (method negotiation + CONNECT/BIND request/reply layout).
  - Trace byte buffer reuse (`b`) carefully; it is resized/reused across phases to reduce allocs.
  - Cancellation behavior is deadline-based, not direct socket close, to break blocking reads/writes.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/internal/socks/socks.go`

- Purpose: Defines SOCKS5 client domain model and public dial APIs (`DialContext`, `DialWithConn`, deprecated `Dial`), plus username/password auth implementation.
- Important symbols/configuration:
  - Types: `Command`, `AuthMethod`, `Reply`, `Addr`, `Conn`, `Dialer`, `UsernamePassword`.
  - Constants: protocol version/address types, command codes (`CmdConnect`, internal `cmdBind`), auth methods, reply success code.
  - `Dialer` config points:
    - `proxyNetwork`, `proxyAddress` (transport to proxy),
    - optional `ProxyDial` override,
    - `AuthMethods` + `Authenticate` callback pair.
  - `validateTarget` currently permits only TCP-family networks and only `CmdConnect/cmdBind`.
  - `pathAddrs` builds `net.OpError` source/destination addresses for richer error reporting.
- Dependencies:
  - Standard library: `context`, `net`, `io`, `strconv`, `errors`.
  - Handshake/auth wire exchange delegated to `connect` in `client.go`.
- Integration role:
  - Serves as package API surface used by callers needing SOCKS5 proxy dialing.
  - Wraps low-level failures in `net.OpError` with SOCKS-specific `Op` string and proxy/target addressing.
  - `Conn.BoundAddr()` exposes proxy-assigned local endpoint metadata after successful command.
- Risks:
  - `Dial` is deprecated but still present; callers using it miss context cancellation/timeouts unless transport defaults cover them.
  - `validateTarget` does not validate `address` format early; malformed address errors appear later from `splitHostPort`.
  - `UsernamePassword.Authenticate` has TODO for deadlines/cancellation; potential blocking behavior if peer stalls during auth.
  - If `AuthMethods` is set without compatible server choice or callback behavior, negotiation/auth failures are immediate.
- Study notes:
  - API layering is clean: public dial methods normalize errors, `connect` handles protocol bytes.
  - `cmdBind` is defined but not publicly exported; code supports it internally via `Dialer.cmd`.
  - `Addr` doubles as `net.Addr` for both proxy and destination path diagnostics.

