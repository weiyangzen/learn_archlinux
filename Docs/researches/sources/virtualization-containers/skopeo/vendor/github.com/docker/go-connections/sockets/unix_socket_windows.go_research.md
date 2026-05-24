# Research: sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/unix_socket_windows.go

Source group: `group-037296-7d989672616b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/inmem_socket.go`
- **Purpose:** Implements an in-memory `net.Listener` (`InmemSocket`) for local/testing-style connection flow without kernel sockets.
- **Important symbols/config:** `dummyAddr` (satisfies `net.Addr`), `InmemSocket{chConn,chClose,addr,mu}`, `NewInmemSocket(addr, bufSize)`, `Accept`, `Close`, `Dial`.
- **Dependencies:** Go stdlib `net` (`net.Pipe`, `net.Conn`, `net.Listener`, `net.ErrClosed`) and `sync.Mutex`.
- **Integration role:** Provides a drop-in listener/dialer pair where components expect network abstractions but need in-process transport.
- **Risks:** `Accept` can still read from `chConn` after `Close` if both cases are ready (select nondeterminism); no draining/closing of queued conns; `Dial` ignores `network`/`addr` arguments by design.
- **Study notes:** Useful to trace test harnesses or local control-plane plumbing that require listener semantics without filesystem/TCP dependencies.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/sockets.go`
- **Purpose:** Central transport configurator for HTTP clients across `unix`, `npipe`, and default TCP-like protocols.
- **Important symbols/config:** `defaultTimeout=10s`, `maxUnixSocketPathSize`, `ErrProtocolNotAvailable`, `ConfigureTransport`, `configureUnixTransport`.
- **Dependencies:** `net/http`, `net.Dialer`, `context`, `syscall.RawSockaddrUnix`.
- **Integration role:** Normalizes client transport setup (timeouts, compression, proxy, dialer) for Docker-style daemon communication endpoints.
- **Risks:** Mutates caller-supplied `*http.Transport` (may override prior settings); only sets idle-conn limits when `MaxIdleConns==0`; unix path-length check is strict and platform-coupled.
- **Study notes:** Key entrypoint to inspect when debugging daemon connectivity/proxy/compression behavior differences by protocol.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/sockets_unix.go`
- **Purpose:** Non-Windows stub for named pipes.
- **Important symbols/config:** Build tag `!windows`; `configureNpipeTransport` returns `ErrProtocolNotAvailable`.
- **Dependencies:** Package-local error variable.
- **Integration role:** Ensures explicit failure for `npipe` on Unix-like builds.
- **Risks:** Callers must handle protocol mismatch cleanly or they will fail at runtime.
- **Study notes:** Confirms protocol matrix is build-target dependent, not runtime autodetected.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/sockets_windows.go`
- **Purpose:** Windows implementation of named-pipe HTTP transport wiring.
- **Important symbols/config:** `configureNpipeTransport`, `tr.DisableCompression=true`, `tr.DialContext -> winio.DialPipeContext`.
- **Dependencies:** `github.com/Microsoft/go-winio`, `net/http`, `context`.
- **Integration role:** Enables Docker-style local IPC over Windows named pipes for HTTP clients.
- **Risks:** Overrides transport dial path; compression forced off; correctness depends on pipe path validity and ACLs outside this function.
- **Study notes:** Pair this with Unix stub to understand cross-platform behavior split for `npipe`.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/tcp_socket.go`
- **Purpose:** Creates TCP listener, optionally wrapped with TLS.
- **Important symbols/config:** `NewTCPSocket(addr, tlsConfig)`, `tls.NewListener`, forced `tlsConfig.NextProtos=[]string{"http/1.1"}`.
- **Dependencies:** `net.Listen("tcp", ...)`, `crypto/tls`.
- **Integration role:** Server-side listener helper for plain or TLS-protected TCP endpoints.
- **Risks:** Mutates caller-provided `tls.Config` (`NextProtos` overwrite); no extra socket options (reuse, keepalive tuning) handled here.
- **Study notes:** Important if ALPN/HTTP2 expectations exist; this helper pins ALPN intent to HTTP/1.1.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/unix_socket.go`
- **Purpose:** Shared Unix-socket creation flow with pluggable post-create options.
- **Important symbols/config:** `SockOption func(string) error`, `NewUnixSocketWithOpts(path, opts...)`, pre-listen `syscall.Unlink(path)`.
- **Dependencies:** `net`, `os`, `syscall`, plus platform-specific `listenUnix`.
- **Integration role:** Common constructor used by Unix and Windows variants to create socket then apply ownership/permission policy.
- **Risks:** Unlinks existing path before bind (destructive if wrong path); option failure closes listener but leaves partial side effects possible.
- **Study notes:** Main extension seam is `SockOption`; platform differences are delegated to companion files.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/unix_socket_unix.go`
- **Purpose:** Unix-specific ownership/permission options and listener creation workaround.
- **Important symbols/config:** Build tag `!windows`; `WithChown`, `WithChmod`, `NewUnixSocket(path,gid)` defaults to `uid=0`, `mode=0660`; `listenUnix` temporary `umask(0777)`.
- **Dependencies:** `os.Chown`, `os.Chmod`, `syscall.Umask`, `net.Listen("unix", ...)`.
- **Integration role:** Hardens socket-creation race by forcing initial mode `000` before applying final mode.
- **Risks:** `umask` is process-global and temporarily affects concurrent file creation in process; assumes root for `WithChown(0, gid)` in default helper.
- **Study notes:** Security-sensitive section; race mitigation is explicit but has process-wide side effects.

## FILE: `sources/virtualization-containers/skopeo/vendor/github.com/docker/go-connections/sockets/unix_socket_windows.go`
- **Purpose:** Windows ACL-focused Unix-socket setup using SDDL and user/group SID resolution.
- **Important symbols/config:** `BasePermissions` SDDL, `WithBasePermissions`, `WithAdditionalUsersAndGroups`, `withSDDL`, `NewUnixSocket`, `getSecurityDescriptor`, `listenUnix`.
- **Dependencies:** `github.com/Microsoft/go-winio` (`LookupSidByName`), `golang.org/x/sys/windows` (security descriptor + DACL APIs), stdlib `net`, `strings`, `fmt`.
- **Integration role:** Applies explicit DACL policy to socket path, defaulting to Administrators + LocalSystem and optionally adding named principals.
- **Risks:** ACL application can fail on SID lookup or malformed SDDL; duplicate principals are not deduplicated; security posture depends on correct input naming.
- **Study notes:** Critical for Windows local IPC hardening; compare with Unix mode/chown strategy for platform security model differences.

