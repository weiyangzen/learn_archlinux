# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go

Source group: `group-035967-5d6e5da5c00c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go`

**Purpose**
- Implements a gRPC internal resolver that can combine two resolution flows: target endpoint resolution and proxy resolution from environment (`HTTPS_PROXY`/`NO_PROXY` via `http.ProxyFromEnvironment`).
- Emits merged resolver state to parent `ClientConn`, attaching proxy metadata when proxying is needed.

**Important symbols / configuration**
- `delegatingResolver`: main type; owns target/proxy resolver lifecycle and merged state.
- `New(...)`: entry point; decides whether to:
  - return plain target resolver (no proxy), or
  - run delegating flow (proxy + target).
- `proxyURLForTarget(address)`: resolves proxy URL for a target address.
- `parseTarget(target)`: normalizes target for proxy lookup; uses `defaultPort = "443"` when needed.
- `skipProxy(address)`: skips proxy for non-TCP or `NO_PROXY`/proxy lookup miss.
- `updateTargetResolverState` / `updateProxyResolverState`: listener callbacks from child resolvers.
- `updateClientConnStateLocked`: merges target + proxy addresses/endpoints and calls `cc.UpdateState`.
- Config/flags:
  - `envconfig.EnableDefaultPortForProxyTarget`
  - `targetResolutionEnabled` (dial-time behavior switch)
  - target scheme special-case: `"dns"`.

**Dependencies**
- gRPC resolver stack: `resolver`, `serviceconfig`, `grpclog`.
- gRPC internals: `proxyattributes`, `transport`, `networktype`, `envconfig`.
- stdlib: `net`, `net/http`, `net/url`, `sync`, `fmt`.

**Integration role**
- Acts as an internal adapter between child resolvers and `ClientConn`.
- Wraps child resolver callbacks through `wrappingClientConn` to intercept `UpdateState` and `ReportError`.
- Preserves target service config/attributes while rewriting addresses/endpoints with proxy connection metadata.
- Lazily constructs proxy DNS resolver only when target updates indicate proxy-eligible TCP addresses.

**Risks / edge cases**
- Concurrency complexity: dual locks (`mu`, `childMu`) plus async goroutines; deadlock avoidance is intentional but fragile.
- Proxy resolver rebuild attempts can repeat when proxy build fails (`len(r.proxyAddrs)==0` path).
- `parseTarget` behavior may not fully match its comment for malformed host:port strings (depends on `net.SplitHostPort` error paths).
- Endpoint expansion can multiply address count (`target endpoints x proxy addresses`), affecting LB connection fan-out.
- Per-address `ProxyFromEnvironment` checks in `skipProxy` add repeated env/proxy-eval overhead.

**Study notes**
- Key behavior split is “no proxy configured” fast-path vs merged proxy path.
- For multiple resolved proxy IPs, top-level `Addresses` intentionally use unresolved proxy host to avoid LB over-expansion; `Endpoints` still enumerate proxy addresses.
- Non-TCP target addresses bypass proxy entirely and are forwarded as-is.
- Error feedback loops are asymmetric and deliberate:
  - proxy update error triggers `targetResolver.ResolveNow()`
  - target-side merge error triggers `proxyResolver.ResolveNow()`.

