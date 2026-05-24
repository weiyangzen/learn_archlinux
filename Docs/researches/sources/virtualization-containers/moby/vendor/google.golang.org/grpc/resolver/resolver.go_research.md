# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/resolver/resolver.go

Source group: `group-034469-89a1b02a3796`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/resolver/map.go`

**Purpose**
- Implements two non-concurrent generic lookup helpers used by gRPC resolver/balancer flows:
- `AddressMapV2[T]`: maps `resolver.Address` to values, with custom equality behavior.
- `EndpointMap[T]`: maps `resolver.Endpoint` to values keyed by unordered address strings.

**Important symbols / configuration**
- `AddressMap = AddressMapV2[any]` and `NewAddressMap()` are deprecated shims.
- `AddressMapV2[T].m map[Address]addressMapEntryList[T]`:
- Primary key uses only `Addr` + `ServerName` (`toMapKey`).
- Secondary match in `find()` uses `Attributes.Equal(...)`.
- Ignores `BalancerAttributes`, `Metadata`, and `Type` for identity.
- Iteration APIs:
- Old: `Keys()`, `Values()` (deprecated).
- New: `All() iter.Seq2[...]`.
- `EndpointMap[T]` keying:
- `encodeEndpoint(e)` base64-encodes each `addr.Addr`, sorts, joins with `" "`.
- Key ignores endpoint/address attributes and server name; uses only address strings.

**Dependencies**
- Stdlib: `encoding/base64`, `sort`, `strings`.
- Go iterator API: `iter.Seq2`.
- Resolver-local types: `Address`, `Endpoint`, `Attributes.Equal`.

**Integration role**
- Used as utility containers where resolver/LB code needs stable dedupe/matching semantics that differ from full struct equality.
- Supports migration from legacy list access to iterator-based access (`All()`).

**Risks / edge cases**
- Explicitly not thread-safe; concurrent access can race.
- `AddressMapV2.Delete()` leaves a `nil` slice entry in the map instead of deleting key; functionally OK for `Len()` but may retain stale keys.
- `EndpointMap` identity is lossy by design: endpoints differing only in attributes collapse.
- Documentation says “unordered set”; implementation behaves like unordered **multiset** (duplicates in addresses affect key).
- `Keys()`/`All()` for endpoint map return reduced endpoint info, not full original endpoint semantics.

**Study notes**
- Key design pattern: composite map (`map[coarseKey][]fineEntries`) to handle non-comparable or partially comparable identity fields.
- Iterator migration indicates modern Go style in grpc-go vendored code.

---

## FILE: `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/resolver/resolver.go`

**Purpose**
- Defines core resolver API surface for grpc-go: resolver registration, target parsing, resolver/build interfaces, state payloads, and endpoint validation helpers.

**Important symbols / configuration**
- Global resolver registry:
- `var m map[string]Builder`
- `defaultScheme = "passthrough"`
- `Register`, `Get`, `SetDefaultScheme`, `GetDefaultScheme`.
- `SetDefaultScheme` also sets `internal.UserSetDefaultScheme = true`.
- Data model:
- `Address`: endpoint address + TLS override (`ServerName`) + attributes.
- `Endpoint`: list of `Address` + endpoint-level attributes.
- `State`: `Addresses`, `Endpoints`, `ServiceConfig`, resolver `Attributes`.
- Targeting:
- `Target{URL url.URL}`, `Endpoint()` strips leading `/`, `String()` canonicalizes.
- Contracts:
- `Builder`, `Resolver`, `ClientConn`, `AuthorityOverrider`.
- Validation:
- `ValidateEndpoints([]Endpoint)` ensures list non-empty and at least one address exists overall.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`, `net/url`, `strings`.
- grpc packages: `attributes`, `credentials`, `experimental/stats`, `internal`, `serviceconfig`.

**Integration role**
- Central handshake boundary between grpc client connection logic and pluggable name resolvers.
- Enables resolver plugins (scheme-based) and provides backward-compatibility path from `Addresses` to `Endpoints`.
- Carries resolver outputs to LB policies through `State`.

**Risks / edge cases**
- Registry/default-scheme mutation APIs are init-time only and not thread-safe.
- `Address.Equal` compares `Metadata` with `==`; if metadata holds non-comparable dynamic types, equality checks can panic.
- `Target.Endpoint()` trimming `/` is compatibility-driven and can misparse unix-like targets (documented caveat).
- `ValidateEndpoints` is permissive: it does not require every endpoint to contain addresses, only at least one across all endpoints.
- Significant deprecated fields/methods (`BalancerAttributes`, `Metadata`, `NewAddress`) indicate migration complexity.

**Study notes**
- Resolver API is explicitly marked experimental; vendored consumers should expect behavior/type evolution.
- Endpoint-first design is the direction; `Addresses` is transitional compatibility payload.

