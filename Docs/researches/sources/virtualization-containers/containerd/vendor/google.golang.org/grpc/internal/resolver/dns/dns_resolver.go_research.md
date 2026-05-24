# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go

Source group: `group-029236-6bf94b4e4cdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go`

### Purpose
Implements gRPC’s built-in `dns` resolver (vendored in containerd), including:
- target parsing (`host[:port]`/IPv6 forms),
- A/AAAA host resolution for backends,
- optional SRV lookup for gRPCLB addresses,
- optional TXT-based service-config retrieval/canary selection,
- retry/backoff and re-resolution orchestration.

### Important symbols and configuration
- `init()`:
  - registers resolver via `resolver.Register(NewBuilder())`;
  - wires internal time/network hooks (`internal.TimeAfterFunc`, `internal.NewNetResolver`, etc.) for runtime behavior/testing.
- Global knobs:
  - `EnableSRVLookups` (default `false`): enable `_grpclb._tcp` SRV flow.
  - `MinResolutionInterval` (default `30s`): minimum successful re-resolution interval.
  - `ResolvingTimeout` (default `30s`): timeout per lookup cycle.
- `dnsBuilder.Build(...)`:
  - parses endpoint with `parseTarget`;
  - if endpoint is literal IP -> immediate state update + `deadResolver` (no watcher);
  - else starts `dnsResolver.watcher()` goroutine.
- `dnsResolver.watcher()`:
  - loop: `lookup()` -> `cc.UpdateState(...)` or `cc.ReportError(...)`;
  - success path waits for `ResolveNow()` trigger but enforces `MinResolutionInterval`;
  - failure path uses `backoff.DefaultExponential`.
- `lookup()` combines:
  - `lookupHost()` for address list,
  - `lookupSRV()` for balancer addresses (if enabled),
  - `lookupTXT()` for service config (if `envconfig.EnableTXTServiceConfig` and build opts allow).
- Service-config canary helpers:
  - `rawChoice`, `canaryingSC`, `chosenByPercentage`, `containsString`;
  - language gate hardcoded as `"GO"`.

### Dependencies
- Go stdlib: `context`, `net`, `netip`, `time`, `os`, `encoding/json`, etc.
- gRPC internals/public APIs:
  - `resolver`, `serviceconfig`, `grpclbstate`,
  - `internal/resolver/dns/internal` hook points/errors,
  - `internal/backoff`, `internal/envconfig`, `grpclog`.

### Integration role in this repo
- Sits under `vendor/google.golang.org/grpc/...`; acts as a low-level name-resolution component used by gRPC clients embedded in containerd’s dependency graph.
- Converts DNS results into `resolver.State` (`Addresses`, `Endpoints`, optional LB addresses/service config) consumed by gRPC connection management/load balancing.

### Risks / edge cases
- Mutable global vars (`EnableSRVLookups`, `MinResolutionInterval`, `ResolvingTimeout`) are not safe for runtime mutation; comments warn to set at startup.
- `handleDNSError` suppresses non-timeout/non-temporary DNS errors; can hide some record-absence/misconfig situations by design.
- TXT records are concatenated then parsed; malformed/partial configs quietly degrade to empty config with warnings.
- Canary selection is randomized (`math/rand/v2`) and hostname-dependent; behavior may vary across hosts/runs.
- Resolver loop/backoff depends on `ClientConn.UpdateState` errors too, so downstream client behavior can trigger re-resolution cadence.

### Study notes
- `parseTarget()` behavior mirrors `net.Dial` conventions (`":80"` -> `localhost:80`), and handles bracketed IPv6 normalization.
- `formatIP()` ensures IPv6 literals are bracketed before `host:port` construction.
- `Endpoints` are built one address per endpoint; `Addresses` is flat list for compatibility.
- `deadResolver` path is important: literal-IP targets bypass ongoing DNS refresh entirely.

