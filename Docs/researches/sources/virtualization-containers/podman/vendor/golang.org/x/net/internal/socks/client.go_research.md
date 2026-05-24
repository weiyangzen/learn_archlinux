# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/socks/client.go

Source group: `group-035833-5da7cfe164e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/socks/client.go`

- **Purpose**: Implements the SOCKS5 wire handshake/command exchange for a `Dialer` (`connect`) plus strict target parsing (`splitHostPort`).
- **Important symbols/configuration**:
  - `Dialer.connect(ctx, c, address)`: full SOCKS5 flow: method negotiation, optional auth callback, CONNECT/BIND request, reply parsing, returns proxy-assigned bind address (`*Addr`).
  - `noDeadline`, `aLongTimeAgo`: deadline helpers for context cancellation behavior on `net.Conn`.
  - `splitHostPort(address)`: enforces `host:port` and numeric port range `1..65535`.
  - Uses protocol constants/types from sibling file: `Version5`, `AuthMethod*`, `AddrType*`, `Reply`, `StatusSucceeded`, `Addr`.
- **Dependencies**:
  - Standard libs: `context`, `errors`, `io`, `net`, `strconv`, `time`.
  - Relies on `Dialer` fields from `socks.go`: `AuthMethods`, `Authenticate`, `cmd`.
- **Integration role**:
  - Core transport-agnostic protocol engine called by higher-level dial APIs (`DialContext`, `DialWithConn`, `Dial`) in `socks.go`.
  - Handles both IP and FQDN targets and returns SOCKS server’s bound endpoint for caller inspection.
- **Risks / edge cases**:
  - Context cancellation uses deadline-forcing goroutine; correctness depends on conn honoring deadlines.
  - `Authenticate` callback is trusted; misbehavior can stall/fail handshake.
  - Error text `"unknown error " + cmdErr.String()` may hide precise reply code semantics.
  - FQDN limited to 255 bytes (protocol constraint); long hostnames fail early.
- **Study notes**:
  - Flow maps closely to RFC 1928 packet sequence.
  - Reply parsing is length-driven by ATYP and includes reserved-field validation (`b[2] == 0`).
  - Good example of wrapping context cancellation around blocking I/O without changing interface.

## FILE: `sources/virtualization-containers/podman/vendor/golang.org/x/net/internal/socks/socks.go`

- **Purpose**: Defines SOCKS5 client data model, constants, auth helpers, and public dialing APIs around the lower-level `connect` routine.
- **Important symbols/configuration**:
  - Types: `Command`, `AuthMethod`, `Reply`, `Addr`, `Conn`, `Dialer`, `UsernamePassword`.
  - Constants: SOCKS version, ATYP values, command codes, auth methods, reply success code, username/password subprotocol constants.
  - `Dialer` config knobs:
    - `proxyNetwork`, `proxyAddress`, `cmd`
    - optional `ProxyDial` transport hook
    - auth negotiation list `AuthMethods`
    - auth executor `Authenticate`
  - APIs:
    - `DialContext`: main modern API, returns wrapped `*Conn` with `BoundAddr`.
    - `DialWithConn`: run SOCKS handshake over pre-established conn.
    - `Dial` (deprecated): legacy non-context path.
    - `NewDialer`: default `CmdConnect`.
    - `validateTarget`, `pathAddrs`: validation/error-path address shaping.
  - `UsernamePassword.Authenticate`: RFC 1929 implementation with basic size checks.
- **Dependencies**:
  - Standard libs: `context`, `errors`, `io`, `net`, `strconv`.
  - Calls `connect` and `splitHostPort` from `client.go`.
- **Integration role**:
  - Public-facing layer used by callers that need SOCKS proxy dialing.
  - Converts internal failures into `net.OpError` with source/destination metadata for better diagnostics.
  - Supports custom underlying dial strategy (`ProxyDial`) for embedding into larger networking stacks.
- **Risks / edge cases**:
  - `validateTarget` only allows `tcp`, `tcp4`, `tcp6`; no UDP ASSOCIATE support.
  - `Dial` uses `context.Background()` and is deprecated; cancellation semantics are weaker.
  - Username/password auth has TODO for deadline/cancellation handling during rw I/O.
  - `Authenticate` must align with advertised `AuthMethods`; mismatch causes runtime handshake failures.
- **Study notes**:
  - Separation of concerns is clean: API/error wrapping here, protocol bytes in `client.go`.
  - `pathAddrs` is mainly for structured `net.OpError` context, not for actual dialing logic.
  - `Conn.BoundAddr()` exposes proxy-assigned bind endpoint, useful for SOCKS BIND-style workflows even though default is CONNECT.

