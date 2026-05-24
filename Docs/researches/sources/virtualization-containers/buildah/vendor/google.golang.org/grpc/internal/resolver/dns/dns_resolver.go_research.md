# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go

Source group: `group-028190-8dcb97691a92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go`

**Purpose**
Implements gRPC’s built-in `dns` resolver builder and runtime resolver loop: parse target, resolve A/AAAA and optional SRV/TXT records, and push `resolver.State` updates into `resolver.ClientConn` with retry/backoff behavior.

**Important symbols / configuration**
- `EnableSRVLookups` (default `false`): gates gRPCLB SRV discovery.
- `MinResolutionInterval` (`30s`): minimum successful re-resolution interval.
- `ResolvingTimeout` (`30s`): per-resolution timeout.
- `init()`: registers DNS builder and wires time/net hooks in `internal` for testability.
- `dnsBuilder.Build(...)`:
  - IP literal target => immediate static state + `deadResolver`.
  - Non-IP target => starts `dnsResolver.watcher()` goroutine.
- `dnsResolver` fields:
  - `rn` channel for `ResolveNow` triggers.
  - `wg` ensures `Close()` waits for watcher exit (race avoidance).
  - `enableServiceConfig` from env + build option.
- `watcher()`:
  - Calls `lookup()`, `UpdateState`, `ReportError`.
  - Success path waits for `ResolveNow` but enforces `MinResolutionInterval`.
  - Error path uses `backoff.DefaultExponential`.
- Resolution helpers:
  - `lookupHost()` -> endpoint addresses.
  - `lookupSRV()` -> grpclb balancer addresses (`grpclbstate.Set`).
  - `lookupTXT()` -> service config TXT parsing + optional ignore behavior.
- Target/IP helpers:
  - `parseTarget(...)` handles host:port, IPv6 bracket cases, default ports, `:80` => localhost.
  - `formatIP(...)` uses `netip.ParseAddr`; brackets IPv6.
- Service config canarying:
  - `rawChoice`, `canaryingSC()`, `containsString()`, `chosenByPercentage()` choose one service config by language (`GO`), hostname, and percentage.

**Dependencies**
- gRPC internals: `resolver`, `serviceconfig`, `grpclbstate`, `backoff`, `envconfig`, `internal/resolver/dns/internal`.
- Go stdlib: `net`, `netip`, `context`, `time`, `encoding/json`, `os`, `math/rand/v2`, `sync`, `strings`, `strconv`.

**Integration role**
This is the DNS name-resolution backend for gRPC channels using `dns:///...` or default DNS targets. It bridges DNS data to gRPC load-balancing and service-config systems, including legacy grpclb SRV support and TXT-based dynamic service config.

**Risks / edge cases**
- Global mutable vars (`EnableSRVLookups`, `ResolvingTimeout`, etc.) are not safe to mutate at runtime.
- TXT record handling concatenates chunks and expects `grpc_config=` prefix; malformed/partial records silently degrade to no config.
- `canaryingSC()` depends on hostname and random percentage; behavior is intentionally non-deterministic per process/query.
- Non-timeout/non-temporary DNS errors are suppressed in some paths (`handleDNSError`), which may hide hard failures by design.
- SRV lookup intentionally skipped for `metadata.google.internal.` due to resolver compatibility issue.
- `ResolveNow` is coalesced (`rn` buffered size 1), so bursts collapse into single trigger.

**Study notes**
- Pay attention to dual-state population: `Addresses` (legacy) and `Endpoints` (newer API).
- Backoff is used for both DNS errors and `ClientConn.UpdateState` errors.
- Testability seams are explicit (`internal.Time*`, `internal.NewNetResolver`, `internal.AddressDialer`), indicating this file is designed for deterministic unit tests.

