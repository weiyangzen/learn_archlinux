# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go

Source group: `group-028189-989b7e3853fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/resolver/delegatingresolver/delegatingresolver.go`

### Purpose
Implements a gRPC internal resolver that combines two resolution paths:
- target resolution (normal resolver for the dial target)
- proxy resolution (DNS resolver for proxy host from env, e.g. `HTTPS_PROXY`/`NO_PROXY` semantics)

It emits a merged `resolver.State` to `ClientConn`, attaching proxy metadata so transports can connect through proxy while preserving final target address.

### Important Symbols / Configuration
- `delegatingResolver`: core struct coordinating child resolvers and state merge.
- `New(...)`: entrypoint; decides whether proxy path is used, special-cases `dns` targets, may bypass target resolver when proxy should handle name resolution.
- `proxyURLForTarget(address)`: uses `HTTPSProxyFromEnvironment` (overridable in tests).
- `parseTarget(target)`: normalizes host/port, defaults missing port to `443`, handles `:port` as `localhost:port`.
- `skipProxy(address)`: skips proxy for non-TCP or `NO_PROXY`/proxy lookup miss.
- `needsProxyResolver(state)`: checks whether any resolved target address should use proxy.
- `proxyURIResolver(...)`: builds proxy resolver via `resolver.Get("dns")`, rewriting proxy URL to `dns:///...`.
- `updateTargetResolverState(...)` / `updateProxyResolverState(...)`: state listeners from child resolvers.
- `updateClientConnStateLocked()`: merges states; injects proxy attributes (`proxyattributes.Set`) with `User` and `ConnectAddr`.
- Config/flags affecting behavior:
  - `envconfig.EnableDefaultPortForProxyTarget`
  - target scheme check: `"dns"`
  - `targetResolutionEnabled` dial option behavior switch.
- Concurrency controls:
  - `mu`: protects state fields.
  - `childMu`: serializes calls/build/close on child resolvers, avoiding lock inversion with callbacks.

### Dependencies
- gRPC internals: `resolver`, `serviceconfig`, `transport`, `networktype`, `proxyattributes`, `envconfig`, `grpclog`.
- stdlib: `net`, `net/http`, `net/url`, `sync`, `fmt`.

### Integration Role
This file is a glue layer between gRPC `ClientConn` and child resolvers:
- receives updates from target/proxy resolvers through `wrappingClientConn`
- computes final address/endpoints set for balancer/transport
- decides when to proxy per-address (not only per-target), preserving direct paths for non-proxyable addresses.

In Buildah vendored tree, it is upstream gRPC behavior that influences outbound gRPC dialing through corporate/system proxies.

### Risks / Edge Cases
- Asynchronous goroutines for resolver creation/`ResolveNow` can create timing-sensitive behavior.
- `proxyResolver` build retries depend on future target updates when initial build fails.
- `resolver.Get("dns")` absence triggers panic.
- Address explosion risk is mitigated only partly:
  - top-level `Addresses` may collapse to unresolved proxy host if multiple proxy IPs
  - endpoint path still iterates proxy addresses per target endpoint.
- `skipProxy` depends on runtime env and parsed network type; unexpected address formats may alter proxy decisions.
- Lock discipline is critical; code explicitly avoids holding `mu` and `childMu` together during child callbacks.

### Study Notes
- Key design intent: delay emitting merged state until both resolver updates are ready, except when proxy is unnecessary.
- For `dns` + proxy + target resolution disabled, target is treated as unresolved `host[:port]` and proxied.
- `wrappingClientConn` is central to intercept child resolver events without exposing parent `ClientConn` directly.
- Useful follow-up reading: gRPC `proxyattributes` consumer path in transport dialing to see exactly how `ConnectAddr` is used.

