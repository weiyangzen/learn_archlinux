# Research: sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/unix_socket_windows.go

Source group: `group-033303-d336e45bbdf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/inmem_socket.go`

**Purpose**
Implements an in-memory `net.Listener` (`InmemSocket`) for process-local connection simulation/testing without OS sockets.

**Important symbols / configuration**
- `type dummyAddr string`: minimal `net.Addr` implementation.
- `type InmemSocket`: fields `chConn`, `chClose`, `addr`, `mu`.
- `NewInmemSocket(addr, bufSize)`: channel-backed listener with configurable buffer.
- `Accept()`: returns next queued conn or `net.ErrClosed`.
- `Close()`: idempotent via mutex + guarded channel close.
- `Dial(network, addr)`: uses `net.Pipe()`, enqueues server side, returns client side.

**Dependencies**
- Standard library only: `net`, `sync`.

**Integration role**
Provides a lightweight listener abstraction compatible with code expecting `net.Listener`; useful where real TCP/Unix sockets are unnecessary or impossible.

**Risks**
- `Dial` ignores `network`/`addr` arguments, which may hide misuse.
- If `bufSize` is too small and no acceptor runs, `Dial` blocks.
- Closing while many goroutines dial/accept can create timing-sensitive behavior (expected but test-relevant).

**Study notes**
- Good example of channel-based listener semantics.
- `net.Pipe` gives full-duplex in-memory `net.Conn` pair with no transport stack.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/sockets.go`

**Purpose**
Central transport configuration entrypoint for HTTP clients across `unix`, `npipe`, and standard network protocols.

**Important symbols / configuration**
- `defaultTimeout = 10s`.
- `maxUnixSocketPathSize` from `syscall.RawSockaddrUnix{}.Path`.
- `ErrProtocolNotAvailable`.
- `ConfigureTransport(tr, proto, addr)`:
  - Initializes idle-conn defaults if unset (`MaxIdleConns=6`, `IdleConnTimeout=30s`).
  - Routes to `configureUnixTransport` or `configureNpipeTransport`.
  - Default branch enables env proxy + compression + TCP dial timeout.
- `configureUnixTransport`:
  - Path length validation.
  - Disables compression.
  - Forces dial target to `"unix", addr` regardless of request URL host.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`, `net/http`, `syscall`, `time`.
- OS-specific helper implemented in platform files.

**Integration role**
Shared low-level wiring used by higher Docker/Moby client code so one API can speak local sockets or remote TCP consistently.

**Risks**
- Mutates provided `*http.Transport`; shared transport reuse can cause unintended cross-client effects.
- Unix path length check is platform-struct based; portability depends on Go/syscall behavior.
- Compression policy is protocol-driven; callers must override after configuration if needed.

**Study notes**
- Clear separation between protocol selection and per-protocol dialer behavior.
- The comment about connection leaks explains why idle defaults are proactively set.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/sockets_unix.go`

**Purpose**
Non-Windows stub for named-pipe transport setup.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `configureNpipeTransport(any, string) error` returns `ErrProtocolNotAvailable`.

**Dependencies**
- Same package error symbol from `sockets.go`.

**Integration role**
Ensures cross-platform API parity: callers can request `npipe`, but Unix builds fail explicitly and predictably.

**Risks**
- Misconfigured client selecting `npipe` on Unix gets runtime error rather than compile-time failure.

**Study notes**
- Simple platform gating pattern via file-level build constraints.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/sockets_windows.go`

**Purpose**
Windows implementation of named-pipe transport for HTTP clients.

**Important symbols / configuration**
- `configureNpipeTransport(tr, addr)`:
  - `DisableCompression = true` (local IPC optimization).
  - `DialContext` uses `winio.DialPipeContext(ctx, addr)`.

**Dependencies**
- Stdlib: `context`, `net`, `net/http`.
- External: `github.com/Microsoft/go-winio`.

**Integration role**
Completes `ConfigureTransport`’s `npipe` branch on Windows, enabling Docker-style local daemon communication over named pipes.

**Risks**
- Requires valid pipe path format and Windows-only runtime.
- Behavior/security depends partly on `go-winio` implementation.

**Study notes**
- Mirrors Unix transport pattern: override dialer, bypass URL host/port resolution.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/tcp_socket.go`

**Purpose**
Creates TCP listeners with optional TLS wrapping.

**Important symbols / configuration**
- `NewTCPSocket(addr string, tlsConfig *tls.Config) (net.Listener, error)`:
  - `net.Listen("tcp", addr)`.
  - If TLS enabled, sets `tlsConfig.NextProtos = []string{"http/1.1"}` then wraps listener with `tls.NewListener`.

**Dependencies**
- Stdlib: `crypto/tls`, `net`.

**Integration role**
Server-side socket creation utility paired with client-side transport config utilities in the same package.

**Risks**
- Mutates caller-provided `tls.Config` (`NextProtos` overwrite).
- Forces HTTP/1.1 ALPN, which may conflict with non-HTTP protocols or HTTP/2 expectations.

**Study notes**
- Minimal helper; most security posture is delegated to external TLS config construction.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/unix_socket.go`

**Purpose**
Cross-platform base for creating Unix-domain listeners with pluggable post-create socket options.

**Important symbols / configuration**
- `type SockOption func(string) error`: file-path-based option hook.
- `NewUnixSocketWithOpts(path, opts...)`:
  - Removes existing path via `syscall.Unlink` (ignoring not-exist).
  - Calls platform `listenUnix(path)`.
  - Applies each `SockOption`; closes listener on option failure.

**Dependencies**
- Stdlib: `net`, `os`, `syscall`.
- Platform-specific `listenUnix` and option helpers from sibling files.

**Integration role**
Core constructor used by Unix and Windows variants to unify lifecycle and error handling around socket file setup.

**Risks**
- Unlink-before-listen may remove an existing file unexpectedly if path is misconfigured.
- Option failure after listen can create brief windows where socket exists but is not fully configured.

**Study notes**
- Designed for extensibility; permission/ACL logic intentionally delegated to OS-specific files.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/unix_socket_unix.go`

**Purpose**
Unix-specific ownership/permission options and listener creation details.

**Important symbols / configuration**
- Build tag: `//go:build !windows`.
- `WithChown(uid, gid)`, `WithChmod(mask)` produce `SockOption`s.
- `NewUnixSocket(path, gid)` defaults to root owner, provided group, mode `0660`.
- `listenUnix(path)`:
  - Temporarily sets `umask(0777)` before `net.Listen("unix", path)`.
  - Restores original umask immediately after listen.

**Dependencies**
- Stdlib: `net`, `os`, `syscall`.

**Integration role**
Implements secure-by-default creation flow for Unix sockets where permissions must be tightly controlled.

**Risks**
- Temporary process-wide umask change is globally visible and can affect concurrent file creation in other goroutines/process interactions.
- Requires follow-up `WithChmod` to grant usable permissions after forced `000` creation mode.

**Study notes**
- Explicit race-mitigation tradeoff: tighter initial permissions vs global side effects during a short critical section.

---

## `sources/virtualization-containers/moby/vendor/github.com/docker/go-connections/sockets/unix_socket_windows.go`

**Purpose**
Windows implementation of Unix-socket-like listener setup with ACL-based access control.

**Important symbols / configuration**
- `BasePermissions` SDDL: full access for Administrators (`BA`) and LocalSystem (`SY`).
- `WithBasePermissions()`: applies baseline DACL.
- `WithAdditionalUsersAndGroups([]string)`: validates non-empty list, resolves SIDs, appends GR/GW ACEs.
- `withSDDL(sddl)`: parses SD, validates DACL not defaulted, applies with `SetNamedSecurityInfo`.
- `NewUnixSocket(path, additionalUsersAndGroups)`: chooses base-only vs extended ACL.
- `getSecurityDescriptor(...)`: builds SDDL string from names.
- `listenUnix(path)`: `net.Listen("unix", path)`.

**Dependencies**
- Stdlib: `errors`, `fmt`, `net`, `strings`.
- External: `github.com/Microsoft/go-winio`, `golang.org/x/sys/windows`.

**Integration role**
Provides Windows-specific permission model compatible with package’s generic socket option flow, mapping Unix-style “who can connect” intent onto Windows DACLs.

**Risks**
- Name-to-SID resolution failures break startup.
- ACL composition is string-based; malformed/duplicate entries are only partially guarded.
- Security correctness depends on SDDL parsing and Windows API semantics.

**Study notes**
- Strong focus on explicit DACLs (`PROTECTED_DACL_SECURITY_INFORMATION`) to avoid inherited permissions.
- Windows path keeps API shape similar to Unix while switching permission primitives completely.

