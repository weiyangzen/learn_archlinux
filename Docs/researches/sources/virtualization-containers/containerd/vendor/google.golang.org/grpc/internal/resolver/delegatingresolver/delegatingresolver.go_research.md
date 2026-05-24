# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go

Source group: `group-029235-1f5bc10186e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go`

### Purpose
Implements a gRPC internal `resolver.Resolver` that composes two resolution paths:
1. Resolve the original gRPC target.
2. Resolve proxy endpoint(s) from environment-driven proxy settings, then attach proxy metadata to target addresses.

It acts as a bridge between child resolvers and the parent `ClientConn`, producing a merged `resolver.State`.

### Important symbols and configuration
- `delegatingResolver`:
  - Core state: `target`, `cc`, `proxyURL`.
  - Sync model:
    - `mu` protects resolution state (`targetResolverState`, `proxyAddrs`).
    - `childMu` serializes calls into child resolvers and protects `targetResolver`/`proxyResolver`.
  - Uses `nopResolver` placeholders until real resolvers are built.
- `New(...)`:
  - Detects proxy via `proxyURLForTarget`.
  - Fast path: no proxy => directly return target resolver.
  - Special DNS behavior:
    - If target scheme is `dns` and client target-resolution is disabled, bypass target resolver and treat unresolved target as address (optionally normalized by `parseTarget` when `envconfig.EnableDefaultPortForProxyTarget` is enabled).
- `proxyURLForTarget(address)`:
  - Uses `HTTPSProxyFromEnvironment` (overridable var for tests).
- `parseTarget(target)`:
  - Ensures `host:port`, default port `443`, `:80` => `localhost:80`.
- `skipProxy(address)`:
  - Skips proxy for non-TCP networks and `NO_PROXY`/proxy lookup miss/error cases.
- `needsProxyResolver(state)`:
  - Triggers proxy resolver only if at least one address/endpoint address should use proxy.
- State-combine path:
  - `updateTargetResolverState`
  - `updateProxyResolverState`
  - `updateClientConnStateLocked`
- Proxy metadata attachment:
  - `proxyattributes.Set(proxyAddr, proxyattributes.Options{User, ConnectAddr})`.

### Dependencies
- gRPC internals:
  - `resolver`, `serviceconfig`, `grpclog`
  - `internal/proxyattributes`, `internal/transport`, `internal/transport/networktype`, `internal/envconfig`
- stdlib:
  - `net`, `net/http`, `net/url`, `sync`, `fmt`
- Requires registered `"dns"` resolver for proxy resolution (`resolver.Get("dns")`); missing resolver causes panic.

### Integration role
- Sits in gRPC dialing/resolution pipeline when proxy env vars are present.
- Converts child resolver outputs into parent `ClientConn.UpdateState`.
- Preserves target service config/attributes while rewriting addresses/endpoints to route TCP traffic through proxy.
- Handles mixed address sets: non-proxyable addresses pass through unchanged.

### Risks / edge cases
- Concurrency complexity:
  - Async goroutines build proxy resolver / call `ResolveNow`; lock ordering discipline is critical.
- `proxyResolver` build is lazy and retried indirectly on subsequent target updates when previous build failed.
- `resolver.Get("dns")==nil` triggers panic (hard failure path).
- Behavior differs by resolver output style (`Addresses` vs `Endpoints`), with assumptions like one proxy address per endpoint.
- Potential address fan-out:
  - Endpoint combination loops proxy×target addresses; mitigated in top-level `Addresses` by collapsing multi-proxy to unresolved host, but endpoint expansion still multiplies entries.
- Proxy decision depends on environment at runtime (`HTTPSProxyFromEnvironment`, `NO_PROXY`), so behavior can vary per process env.

### Study notes
- This file is a good reference for:
  - How gRPC resolver wrappers intercept child `UpdateState`.
  - How proxy-routing metadata is encoded in `resolver.Address` attributes rather than rewriting only dial strings.
  - Lock separation pattern (`mu` for state vs `childMu` for child-calls) to avoid callback re-entrancy deadlocks.
- Key flow to trace:
  1. `New` determines proxy mode.
  2. Target update arrives (`updateTargetResolverState`).
  3. Proxy resolver may be created lazily.
  4. Proxy update arrives (`updateProxyResolverState`).
  5. Combined state emitted via `updateClientConnStateLocked`.

