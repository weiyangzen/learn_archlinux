# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go

Source group: `group-034452-e5d4b19b27e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go`

**Purpose**
- Implements a gRPC internal resolver that combines target resolution and proxy resolution.
- Decides whether to route each resolved target address through an HTTPS proxy (from environment) or pass through directly.
- Produces a merged `resolver.State` for `ClientConn` with proxy metadata attached to proxied addresses.

**Important symbols / configuration**
- `delegatingResolver`: core coordinator; holds target/proxy resolver state and child resolvers.
- `New(...)`: entrypoint; detects proxy via `proxyURLForTarget`, conditionally builds target/proxy child resolvers.
- `proxyURLForTarget(address)`: uses `HTTPSProxyFromEnvironment` (`http.ProxyFromEnvironment` by default, overridable in tests).
- `parseTarget(...)`: normalizes `host:port`, applies `defaultPort = "443"` for proxy-target handling paths.
- `skipProxy(address)`: bypasses proxy for non-TCP or `NO_PROXY`/proxy lookup exclusion.
- `updateTargetResolverState` / `updateProxyResolverState`: listener callbacks from child resolvers; store state and trigger merged updates.
- `updateClientConnStateLocked`: combines target + proxy addresses, sets `proxyattributes` (`User`, `ConnectAddr`).
- `needsProxyResolver(...)`: lazy gate for building proxy resolver only when needed.
- Config/flags influencing behavior:
  - `envconfig.EnableDefaultPortForProxyTarget`
  - `targetResolutionEnabled` argument to `New`
  - target scheme special-case: `"dns"`

**Dependencies**
- gRPC internals: `resolver`, `serviceconfig`, `proxyattributes`, `transport`, `networktype`, `envconfig`, `grpclog`.
- stdlib: `net`, `net/http`, `net/url`, `sync`, `fmt`.
- Hard dependency on registered `"dns"` resolver for proxy resolution (`resolver.Get("dns")`, panics if missing).

**Integration role**
- Sits between `ClientConn` and child resolvers via `wrappingClientConn`.
- Intercepts `UpdateState` from child resolvers, merges address sets, and forwards final state to parent `ClientConn`.
- Ensures proxy metadata is encoded in resolver addresses so transport/dial path can connect to proxy while targeting original backend.

**Risks / edge cases**
- Concurrency complexity: split locking (`mu`, `childMu`) and async goroutines for `ResolveNow`/child build; sensitive to ordering.
- `proxyResolver` construction retries can occur on repeated target updates when previous proxy build failed.
- Uses `panic` if DNS resolver builder is unavailable.
- `updateClientConnStateLocked` waits for both states unless proxy deemed unnecessary; incorrect readiness assumptions could delay updates.
- Proxy address fan-out behavior differs between `Addresses` and `Endpoints` paths (single unresolved host optimization vs per-endpoint expansion), which can affect LB connection cardinality.

**Study notes**
- Key behavior to trace: `New` -> target update callback -> optional lazy proxy resolver build -> combined `UpdateState`.
- Special-case when scheme is `dns` and target resolution is disabled: target resolver is bypassed; unresolved target address is used directly.
- `NO_PROXY` and non-TCP filtering happen per-address (`skipProxy`), so mixed proxied/non-proxied address sets are possible in one state update.

