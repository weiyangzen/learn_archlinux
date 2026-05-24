# Research: sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/dialers/already_connected.go

Source group: `group-035218-b22ee5f37a25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/dialers/already_connected.go`

- **Purpose**: Provides an adapter dialer for an already-established `net.Conn`, mainly for backward compatibility with older go-libvirt usage patterns.
- **Important symbols/configuration**:
  - `type AlreadyConnected struct { c net.Conn }`
  - `NewAlreadyConnected(c net.Conn) AlreadyConnected`: constructor storing the pre-opened connection.
  - `(AlreadyConnected) Dial() (net.Conn, error)`: always returns stored connection and `nil` error.
- **Dependencies**: Go stdlib `net` only.
- **Integration role**: Fits the package’s dialer abstraction where callers expect a `Dial()` method, but bypasses actual dialing logic entirely.
- **Risks / caveats**:
  - No reconnection behavior; if `c` is closed, `Dial()` still returns that closed conn.
  - Returns value type (not pointer); copies still reference same underlying `net.Conn` interface value, which can hide lifecycle ownership issues.
- **Study notes**:
  - Useful for migration paths and tests/mocks.
  - Comment explicitly states “re-dial attempts won’t work”; treat as single-connection passthrough, not resilient transport.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/dialers/local.go`

- **Purpose**: Implements local libvirt connectivity over Unix domain socket with configurable timeout and socket path.
- **Important symbols/configuration**:
  - Defaults:
    - `defaultSocket = "/var/run/libvirt/libvirt-sock"`
    - `defaultLocalTimeout = 15 * time.Second`
  - `type Local struct { timeout time.Duration; socket string }`
  - Options pattern:
    - `type LocalOption func(*Local)`
    - `WithLocalTimeout(...)`
    - `WithSocket(...)`
  - `NewLocal(opts ...LocalOption) *Local`: applies defaults then options.
  - `(*Local) Dial()`: `net.DialTimeout("unix", l.socket, l.timeout)`.
- **Dependencies**: Go stdlib `net`, `time`.
- **Integration role**: Default on-host dialer for libvirtd; likely primary path for local hypervisor management operations.
- **Risks / caveats**:
  - Hardcoded default socket path may not match all distros/configs.
  - No validation of socket path/timeout in option setters.
  - Pure connection dial; no TLS/auth layer here (expected for local unix socket, but worth noting).
- **Study notes**:
  - Canonical functional-options construction pattern.
  - Good reference for adding additional local dial options in a backward-compatible way.

### `sources/virtualization-containers/podman/vendor/github.com/digitalocean/go-libvirt/socket/dialers/remote.go`

- **Purpose**: Implements remote libvirt connectivity over TCP with configurable timeout and port.
- **Important symbols/configuration**:
  - Defaults:
    - `defaultRemotePort = "16509"`
    - `defaultRemoteTimeout = 20 * time.Second`
  - `type Remote struct { timeout time.Duration; host, port string }`
  - Options pattern:
    - `type RemoteOption func(*Remote)`
    - `WithRemoteTimeout(...)`
    - `UsePort(port string)`
  - `NewRemote(hostAddr string, opts ...RemoteOption) *Remote`
  - `(*Remote) Dial()`: `net.DialTimeout("tcp", net.JoinHostPort(r.host, r.port), r.timeout)`.
- **Dependencies**: Go stdlib `net`, `time`.
- **Integration role**: Remote-host dialer counterpart to `Local`; used when libvirtd is managed over network rather than local socket.
- **Risks / caveats**:
  - TCP dial here is plain transport setup only; no encryption/authentication in this layer.
  - Port is stringly typed; invalid values fail at dial time.
  - Host correctness (DNS/IP formatting) deferred to `JoinHostPort` and dial runtime errors.
- **Study notes**:
  - Same functional-options pattern as `Local`, enabling consistent extension.
  - Clear separation of transport concerns from higher-level protocol/auth handling.

