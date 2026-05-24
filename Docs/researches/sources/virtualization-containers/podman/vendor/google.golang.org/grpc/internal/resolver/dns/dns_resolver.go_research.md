# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go

Source group: `group-035968-3be2aa4e8374`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go`

**Purpose**
- Implements gRPC’s `dns` resolver builder/resolver and registers it at init time.
- Resolves targets into `resolver.State` (addresses, endpoints, optional grpclb balancer addresses, optional DNS TXT-based service config).
- Handles continuous re-resolution with `ResolveNow`, minimum interval gating, and backoff-on-error.

**Important symbols / configuration**
- `EnableSRVLookups`: global switch for SRV (`grpclb`) lookups; must be set only at startup.
- `MinResolutionInterval`: success-path minimum wait before another resolve cycle.
- `ResolvingTimeout`: per-lookup timeout; comment notes concurrent mutation is unsafe.
- `envconfig.EnableTXTServiceConfig` + `opts.DisableServiceConfig`: gate TXT service-config lookup.
- `envconfig.TXTErrIgnore`: suppresses TXT lookup errors when enabled.
- `txtPrefix` (`_grpc_config.`) and `txtAttribute` (`grpc_config=`): TXT record parsing contract.
- `parseTarget()`: normalizes host/port and handles IP literals/IPv6 brackets.
- `canaryingSC()`: selects JSON service config choice by language (`GO`), hostname, and percentage.

**Dependencies**
- Go net stack: `net`, `netip`, `net.Resolver`, `LookupHost/SRV/TXT`, `context.WithTimeout`.
- gRPC internals/APIs: `resolver`, `serviceconfig`, `grpclbstate`, `backoff`, `envconfig`, `internal/resolver/dns/internal`.
- Timing and dialing are abstracted via `internal.*` function vars for testability/injection.

**Integration role**
- `init()` calls `resolver.Register(NewBuilder())`, so this becomes the DNS scheme handler in gRPC resolution.
- `Build()` returns:
  - `deadResolver` for literal IP targets (single immediate state update, no watcher), or
  - `dnsResolver` with background `watcher()` for hostname targets.
- `watcher()` drives `ClientConn.UpdateState()` / `ClientConn.ReportError()` and schedules retries.

**Risks / edge cases**
- Global mutable knobs (`EnableSRVLookups`, `ResolvingTimeout`, etc.) are process-wide; runtime changes can cause race/behavior drift.
- Non-temporary/non-timeout DNS errors are suppressed in `handleDNSError()` (intentional for absent records, but can mask misconfigurations).
- SRV lookup skipped for `metadata.google.internal.` explicitly (compat workaround).
- TXT records are concatenated then parsed; malformed JSON yields empty config with warning.
- `canaryingSC()` uses random percentage gating; service config selection is non-deterministic per resolve.
- Successful resolve still throttled by `MinResolutionInterval`, which may delay reacting to rapid DNS changes.

**Study notes**
- Resolution success path: wait for `ResolveNow()` signal, but enforce minimum interval.
- Error path: exponential backoff (`backoff.DefaultExponential`).
- `lookup()` accepts host A/AAAA failure only if SRV produced usable balancer addresses; otherwise returns host error.
- Endpoints are built one address per endpoint (`[]resolver.Endpoint{{Addresses:[addr]}}`), while `Addresses` keeps the flat list.


