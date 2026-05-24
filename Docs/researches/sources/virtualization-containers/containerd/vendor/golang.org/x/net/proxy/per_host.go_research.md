# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/per_host.go

Source group: `group-029130-47700af19e39`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/dial.go`

- **Purpose**: Adds context-aware dialing entrypoints for the proxy package, including a fallback wrapper when a dialer only implements blocking `Dial`.
- **Important symbols/configuration**:
  - `ContextDialer` interface: `DialContext(ctx, network, address)`.
  - `Dial(ctx, network, address)`: chooses dialer from `FromEnvironment()`, prefers native `ContextDialer`.
  - `dialContext(...)`: goroutine-based adapter from `Dialer` to context behavior.
- **Dependencies**: `context`, `net`, package-level `FromEnvironment`, `Dialer`.
- **Integration role**: Central bridge so callers can use cancellation/timeouts even with mixed proxy dialer implementations.
- **Risks**:
  - Explicit goroutine leak risk when adapting non-`ContextDialer` dialers (goroutine lives until underlying dial times out/returns).
  - Context cancellation after successful connect closes the returned conn immediately (can surprise callers if racey timing).
- **Study notes**:
  - This file defines cancellation semantics for the whole package.
  - Understand `dialContext` behavior before adding custom dialers.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/direct.go`

- **Purpose**: Implements the no-proxy path (`Direct`) using standard library networking.
- **Important symbols/configuration**:
  - `type direct struct{}` and exported singleton `Direct`.
  - Implements both `Dialer` and `ContextDialer` (compile-time assertions).
  - `Dial` uses `net.Dial`; `DialContext` uses `net.Dialer{}.DialContext`.
- **Dependencies**: `context`, `net`.
- **Integration role**: Default forwarding dialer and bypass target in environment/proxy routing.
- **Risks**:
  - `Dial` path is non-context-aware; callers should prefer context APIs when cancellation matters.
- **Study notes**:
  - `Direct` is foundational for fallback behavior in `FromEnvironmentUsing`.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/per_host.go`

- **Purpose**: Per-destination routing dialer: use default proxy dialer except for configured bypass hosts/zones/IPs/CIDRs.
- **Important symbols/configuration**:
  - `PerHost` fields: `def`, `bypass`, plus bypass rule slices.
  - `NewPerHost(defaultDialer, bypass)`.
  - `Dial` / `DialContext`: split host from `host:port`, choose dialer via `dialerForRequest`.
  - Rule builders: `AddFromString`, `AddIP`, `AddNetwork`, `AddZone`, `AddHost`.
  - Matching behavior:
    - Literal IP requests can match IP/CIDR rules.
    - Hostname requests match zone/host rules.
    - `*.example.com` parsed as zone `.example.com`, also matches apex `example.com`.
- **Dependencies**: `context`, `net`, `net/netip`, `strings`, local `dialContext`.
- **Integration role**: Implements `NO_PROXY` behavior layered on top of proxy dialers from `proxy.go`.
- **Risks**:
  - Best-effort parsing in `AddFromString` silently ignores malformed entries.
  - Host matching is suffix-based; no normalization for case/punycode here.
  - Requires `host:port`; invalid address format fails early.
- **Study notes**:
  - Important nuance: named hosts never match IP/CIDR bypass lists.
  - Zone normalization trims trailing dot and ensures leading dot.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/proxy.go`

- **Purpose**: Core factory/config module for creating dialers from environment variables and proxy URLs.
- **Important symbols/configuration**:
  - `Dialer` interface (`Dial` only) and `Auth` struct.
  - `FromEnvironment()` / `FromEnvironmentUsing(forward Dialer)`.
  - `FromURL(u, forward)`:
    - Built-in support: `socks5`, `socks5h` (default port `1080`).
    - Extensible via `RegisterDialerType(scheme, factory)`.
  - Env handling:
    - `ALL_PROXY`/`all_proxy`.
    - `NO_PROXY`/`no_proxy`.
    - `envOnce` caches lookup with `sync.Once`; `reset` for tests.
- **Dependencies**: `errors`, `net`, `net/url`, `os`, `sync`, local `Direct`, `SOCKS5`, `PerHost`.
- **Integration role**: Entry point used by higher layers to auto-configure proxy behavior without manual dialer wiring.
- **Risks**:
  - Env values are cached once; runtime env changes won’t apply unless process/test resets.
  - Unknown proxy scheme returns error in `FromURL`, but `FromEnvironmentUsing` swallows parse/construction errors and falls back to direct.
  - `proxySchemes` map registration is not synchronized for concurrent writes.
- **Study notes**:
  - Separation of concerns: env parsing + URL parsing + dialer composition (`PerHost(proxy, forward)`).

## `sources/virtualization-containers/containerd/vendor/golang.org/x/net/proxy/socks5.go`

- **Purpose**: Adapts internal SOCKS implementation into package `Dialer` with optional auth and forwarding chain.
- **Important symbols/configuration**:
  - `SOCKS5(network, address, auth, forward) (Dialer, error)`.
  - Uses `socks.NewDialer`.
  - If `forward` exists:
    - Prefer `ContextDialer` forwarding.
    - Else wrap with `dialContext`.
  - If `auth` set:
    - Enables methods `NotRequired` and `UsernamePassword`.
    - Sets authenticator from `socks.UsernamePassword`.
- **Dependencies**: `context`, `net`, `golang.org/x/net/internal/socks`, local `Auth`, `Dialer`, `ContextDialer`, `dialContext`.
- **Integration role**: Concrete implementation behind `FromURL` for SOCKS proxies; supports proxy chaining through `forward`.
- **Risks**:
  - Non-context-aware forwarders inherit goroutine leak/cancellation caveats via `dialContext`.
  - Auth method list includes unauthenticated option; server choice determines whether credentials are actually used.
- **Study notes**:
  - Key integration point between generic proxy API and protocol-specific SOCKS handshake logic.

