# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go

Source group: `group-037723-3028f412bfa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go`

### Purpose
Implements a gRPC internal `resolver.Resolver` that combines:
1. Normal target resolution (via target scheme resolver), and  
2. Proxy resolution (via env-driven HTTPS proxy + DNS resolver),  
then publishes merged addresses to `ClientConn` so proxied TCP targets and non-proxied targets can coexist.

### Important Symbols / Configuration
- `delegatingResolver`:
  - Core state: `targetResolverState`, `proxyAddrs`, `proxyURL`.
  - Concurrency: `mu` (state), `childMu` (serialize child resolver calls/build/close).
- `New(...)`:
  - Entry point; decides proxy vs no-proxy path.
  - Special handling for `dns` target with `targetResolutionEnabled == false`.
- `proxyURLForTarget(address)`:
  - Uses `HTTPSProxyFromEnvironment` (`http.ProxyFromEnvironment`, overrideable in tests).
- `parseTarget(target)`:
  - Normalizes `host:port`, injects default `443` if port missing, handles `:port` => `localhost:port`.
- `skipProxy(address)`:
  - Skips proxy for non-`tcp` network or when env says no proxy / lookup fails.
- `needsProxyResolver(state)`:
  - Determines if any address requires proxy path.
- `proxyURIResolver(...)`:
  - Builds DNS resolver target from proxy host (`dns:///host` style).
- `updateTargetResolverState(...)` / `updateProxyResolverState(...)`:
  - Listener callbacks from child resolvers; trigger merged state updates and retry (`ResolveNow`) on errors.
- `updateClientConnStateLocked()`:
  - Core merge logic:
    - Addresses: 1:1 target mapping using proxy attrs for TCP.
    - Endpoints: expands endpoint addresses across proxy addresses.
    - Preserves target service config/attributes.

Configuration toggles/inputs:
- `envconfig.EnableDefaultPortForProxyTarget`.
- Proxy env vars consumed through `http.ProxyFromEnvironment` (`HTTPS_PROXY`, `NO_PROXY`, etc. behavior delegated to stdlib).

### Dependencies
- gRPC internals: `resolver`, `serviceconfig`, `proxyattributes`, `transport`, `networktype`, `envconfig`, `grpclog`.
- Stdlib: `net`, `net/http`, `net/url`, `sync`, `fmt`.

### Integration Role
- Sits between gRPC `ClientConn` and child resolvers.
- Wraps child resolver callbacks via `wrappingClientConn`.
- Injects proxy metadata (`proxyattributes`) so transport can connect to proxy while preserving original target connect address.
- Falls back to plain target resolver behavior when no proxy applies.

### Risks / Edge Cases
- Locking complexity: code intentionally avoids holding `mu` and `childMu` together; future edits could introduce deadlock/re-entrancy regressions.
- Async goroutines in update paths (`go` blocks) can race with shutdown; guarded by nil checks but still subtle lifecycle behavior.
- `parseTarget` assumes any `SplitHostPort` error means “missing port” and appends `:443`; malformed inputs may be normalized unexpectedly.
- Proxy selection can differ per address (`skipProxy` rechecks env for each addr), so mixed proxied/non-proxied state is possible and must be handled by callers/LB.
- Multiple proxy DNS results are intentionally collapsed for top-level addresses (unresolved host) to avoid LB connection explosion; endpoint path still expands by proxy addresses.

### Study Notes
- Read this with gRPC resolver contract in mind: state updates may be synchronous during `Build()`, which explains non-blocking design comments.
- Key behavior split:
  - No proxy: return underlying target resolver directly.
  - Proxy + DNS target + target-resolution-disabled: bypass target child resolver, treat target as unresolved connect address.
- Most important function to reason about correctness is `updateClientConnStateLocked()` (how proxy attrs are attached and when updates are emitted).

