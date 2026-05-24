# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go

Source group: `group-034453-62a5c8f0bcdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go`

### Purpose
Implements gRPC’s `dns` resolver builder and runtime resolver loop for name resolution, optional SRV-based grpclb discovery, and optional TXT-based service config retrieval. It is registered at init and can short-circuit to a no-op resolver for literal IP targets.

### Important Symbols / Configuration
- `EnableSRVLookups` (default `false`): gates SRV lookups for grpclb addresses.
- `MinResolutionInterval` (default `30s`): minimum successful re-resolution interval.
- `ResolvingTimeout` (default `30s`): per-resolution timeout via context.
- `NewBuilder()`, `dnsBuilder.Build(...)`, `dnsBuilder.Scheme()`: resolver registration/creation for scheme `dns`.
- `dnsResolver`:
  - Fields: target host/port, `internal.NetResolver`, `resolver.ClientConn`, `rn` trigger channel, lifecycle context/cancel, `wg` for watcher shutdown safety.
  - Methods: `ResolveNow`, `Close`, `watcher`, `lookup`, `lookupHost`, `lookupSRV`, `lookupTXT`.
- `deadResolver`: returned for direct IP target; no background work.
- Parsing/helpers:
  - `parseTarget(...)`: robust target normalization and port defaulting.
  - `formatIP(...)`: bracket IPv6 for `host:port` formatting.
  - `handleDNSError(...)`: suppresses non-timeout/non-temporary DNS errors, logs timeout/temp errors.
- TXT service-config canary logic:
  - `rawChoice`, `canaryingSC(...)`, `containsString(...)`, `chosenByPercentage(...)`.

### Dependencies
- gRPC internals: `resolver`, `serviceconfig`, `grpclb/state`, `internal/resolver/dns/internal`, `envconfig`, `backoff`, `grpclog`.
- Go stdlib: `net`, `netip`, `context`, `sync`, `time`, `encoding/json`, `math/rand/v2`, `os`, `strings`, `strconv`.

### Integration Role
- Registered in `init()` as the DNS resolver implementation.
- Produces `resolver.State` for gRPC channel updates:
  - `Addresses` and per-address `Endpoints`.
  - Optional grpclb balancer addresses via `grpclbstate.Set`.
  - Optional parsed service config from `_grpc_config.<host>` TXT.
- Uses `ClientConn.UpdateState` and `ClientConn.ReportError` to drive gRPC’s connection behavior and retry/backoff flow.

### Risks / Edge Cases
- Global mutable vars (`EnableSRVLookups`, `MinResolutionInterval`, `ResolvingTimeout`) are effectively runtime knobs; comments warn not to mutate post-init due to thread-safety assumptions.
- `handleDNSError` intentionally suppresses many DNS errors; can hide missing-record conditions by design.
- TXT record handling concatenates all TXT fragments; malformed config silently downgrades to empty config (warning logged).
- Canary selection is randomized (`rand.IntN`) and hostname-dependent; behavior differs across hosts/runs.
- SRV lookups skip `metadata.google.internal.` to avoid known resolver timeout issues.
- Correct shutdown relies on `wg.Wait()` in `Close()` to avoid races with test-time function pointer replacement.

### Study Notes
- Resolution loop behavior is bifurcated:
  - Success path waits for `ResolveNow` but enforces at least `MinResolutionInterval`.
  - Failure path uses exponential backoff and retries automatically.
- `parseTarget` mirrors `net.Dial` semantics for `:port` => `localhost`.
- Service config enablement requires both env (`EnableTXTServiceConfig`) and build option (`!DisableServiceConfig`).
- For IP literals, resolver bypasses DNS entirely and returns `deadResolver`, reducing overhead and churn.

