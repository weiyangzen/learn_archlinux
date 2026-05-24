# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go

Source group: `group-037724-8fbc044704a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/internal/resolver/dns/dns_resolver.go`

### Purpose
Implements gRPC’s `dns` resolver backend (registered at init) for translating a target into gRPC `resolver.State` with:
- endpoint addresses from A/AAAA lookups,
- optional grpclb balancer addresses from SRV lookups,
- optional service config from TXT records.

It also handles continuous re-resolution with backoff and `ResolveNow()` triggers.

### Important symbols and configuration
- `NewBuilder()`, `dnsBuilder.Build()`, `Scheme()`: resolver factory/registration path.
- `dnsResolver`:
  - lifecycle: `watcher()`, `ResolveNow()`, `Close()`,
  - lookup pipeline: `lookup()`, `lookupHost()`, `lookupSRV()`, `lookupTXT()`.
- `deadResolver`: returned for literal IP targets (no background watcher needed).
- Globals/tunables:
  - `EnableSRVLookups` (default `false`): toggles SRV grpclb discovery.
  - `MinResolutionInterval` (default `30s`): floor between successful re-resolutions.
  - `ResolvingTimeout` (default `30s`): per-resolution timeout.
- Parsing/normalization:
  - `parseTarget()` handles host:port defaults and edge cases (`:80`, IPv6 forms).
  - `formatIP()` brackets IPv6 for `host:port`.
- Service config canarying:
  - TXT prefix/attr: `_grpc_config.` + `grpc_config=`.
  - `canaryingSC()` filters JSON choices by language (`"GO"`), percentage, hostname.

### Dependencies
- gRPC internals: `resolver`, `serviceconfig`, `grpclb/state`, `backoff`, `envconfig`, internal DNS hooks.
- Go stdlib: `net`, `netip`, `context`, `time`, `sync`, `encoding/json`, `math/rand/v2`, `os`, `strings`, `strconv`.
- `envconfig` flags affecting behavior:
  - `EnableTXTServiceConfig`,
  - `TXTErrIgnore`.

### Integration role
- Acts as the default DNS name-resolution path in the vendored gRPC stack used by this repo.
- Supplies `resolver.State` updates to `resolver.ClientConn`; failures are surfaced via `ReportError`.
- Encodes balancer integration by attaching grpclb addresses into state when SRV is enabled/found.
- Uses internal hook variables (`internal.*`) for testability and indirection over time/dial/resolver creation.

### Risks / edge cases
- Global mutable vars (`EnableSRVLookups`, `MinResolutionInterval`, `ResolvingTimeout`) are process-wide; comments warn about thread-unsafe post-init mutation.
- TXT concatenation assumes DNS TXT fragments compose valid `grpc_config=` payload; malformed JSON silently degrades to empty config with warning.
- SRV path intentionally suppresses many non-temporary DNS errors (`handleDNSError`), which can hide certain misconfigurations.
- Resolver refresh cadence on success depends on external `ResolveNow()` plus minimum interval; may delay reaction if caller does not trigger aggressively.
- Random percentage gating in `canaryingSC()` introduces nondeterminism (expected for canarying).

### Study notes
- Read `watcher()` carefully: success path blocks on `rn` then enforces `MinResolutionInterval`; error path uses exponential backoff.
- `lookup()` acceptance logic: host lookup failure is tolerated if SRV succeeded with non-empty balancers.
- `parseTarget()` behavior intentionally mirrors `net.Dial` conventions (`:port` => localhost), important for debugging odd target strings.
- This file is a vendored upstream component; local changes risk divergence from gRPC upstream behavior.

