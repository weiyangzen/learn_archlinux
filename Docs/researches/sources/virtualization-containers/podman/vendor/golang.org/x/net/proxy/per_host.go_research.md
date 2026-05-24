# Research: sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/per_host.go

Source group: `group-035835-cfcff79bef4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/dial.go`
- **Purpose:** Provide context-aware dialing entrypoint for this proxy package, including fallback behavior when a dialer only supports blocking `Dial`.
- **Important symbols/configuration:** `ContextDialer` interface; `Dial(ctx, network, address)` (uses `FromEnvironment()`); `dialContext(...)` goroutine wrapper for non-context dialers.
- **Dependencies:** Go `context`, `net`; internal package symbols `FromEnvironment`, `Dialer`.
- **Integration role:** Central adapter that ensures callers can pass `context.Context` regardless of whether underlying proxy dialer supports native context cancellation.
- **Risks:** `dialContext` can leak a goroutine until underlying `Dial` returns; cancellation after successful connect causes immediate `Conn.Close()`, which may surprise callers if they race cancellation.
- **Study notes:** The file explicitly documents cancellation semantics: context controls acquisition, not connection lifetime.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/direct.go`
- **Purpose:** Define the “no proxy” baseline dialer implementation.
- **Important symbols/configuration:** `direct` type; exported singleton `Direct`; compile-time interface assertions for `Dialer` and `ContextDialer`; methods `Dial` and `DialContext`.
- **Dependencies:** Go `net`, `context`; uses `net.Dial` and `net.Dialer.DialContext`.
- **Integration role:** Default forwarding path for `FromEnvironmentUsing`, and bypass target in per-host logic.
- **Risks:** `Dial` path has no context cancellation; only `DialContext` is cancellable. Behavior is otherwise straightforward.
- **Study notes:** Interface assertions are useful to catch accidental regressions if method sets change.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/per_host.go`
- **Purpose:** Route dials to either default proxy dialer or direct/bypass dialer based on host/IP matching rules (NO_PROXY-style behavior).
- **Important symbols/configuration:** `PerHost` struct (`def`, `bypass`, plus match lists); `NewPerHost`; `Dial`/`DialContext`; rule builders `AddFromString`, `AddIP`, `AddNetwork`, `AddZone`, `AddHost`; matcher `dialerForRequest`.
- **Dependencies:** Go `context`, `net`, `net/netip`, `strings`; package `Dialer`, `ContextDialer`, `dialContext`.
- **Integration role:** Used by `FromEnvironmentUsing` when `NO_PROXY`/`no_proxy` is set, wrapping a proxy dialer with selective bypass.
- **Risks:** Matching only applies to literal dial target host, not post-DNS resolved IPs; malformed `addr` fails at `SplitHostPort`; `AddFromString` intentionally ignores parse errors (silent misconfiguration risk).
- **Study notes:** Zone normalization (`example.com` -> `.example.com`) and explicit root-domain matching (`host == zone[1:]`) are important semantics.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/proxy.go`
- **Purpose:** Core package wiring: dialer interfaces, env-based dialer construction, URL-scheme dispatch, and dialer type registration.
- **Important symbols/configuration:** `Dialer`, `Auth`; `FromEnvironment`, `FromEnvironmentUsing`; `FromURL`; global `proxySchemes` registry + `RegisterDialerType`; env cache via `envOnce` (`ALL_PROXY/all_proxy`, `NO_PROXY/no_proxy`).
- **Dependencies:** Go `errors`, `net`, `net/url`, `os`, `sync`; package symbols `Direct`, `SOCKS5`, `NewPerHost`.
- **Integration role:** Entrypoint for consumers that want automatic proxy behavior from process environment; extensibility hook for non-built-in proxy schemes.
- **Risks:** `envOnce` caches env values once per process (runtime env changes won’t apply unless tests call `reset`); unsupported scheme returns error; registry map is unsynchronized (assumes registration setup phase, not concurrent mutation).
- **Study notes:** Built-in handling only covers `socks5`/`socks5h`; unknown schemes can be added by other packages through registration.

### `sources/virtualization-containers/podman/vendor/golang.org/x/net/proxy/socks5.go`
- **Purpose:** Construct a SOCKSv5 dialer with optional auth and optional custom forwarding transport.
- **Important symbols/configuration:** `SOCKS5(network, address, auth, forward)`; sets `d.ProxyDial` using context-aware forward path; auth setup via `socks.UsernamePassword`, `AuthMethods`, `Authenticate`.
- **Dependencies:** Go `context`, `net`; `golang.org/x/net/internal/socks`; package `Dialer`, `ContextDialer`, `dialContext`, `Auth`.
- **Integration role:** Backing implementation for `FromURL` when `socks5` or `socks5h` is selected.
- **Risks:** If `forward` lacks `ContextDialer`, fallback uses `dialContext` with known goroutine-leak caveat; auth method list includes “no auth” and username/password, so server can choose either.
- **Study notes:** `forward == nil` means SOCKS dialer uses its default connect behavior; with `forward`, this supports proxy chaining.

