# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/resolver/resolver.go

Source group: `group-029255-e931d0a19ab4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/resolver/map.go`

**Purpose**
- Provides non-thread-safe helper maps used by gRPC resolver/balancer flows:
- `AddressMapV2[T]`: maps `resolver.Address` to value `T` using selective address identity.
- `EndpointMap[T]`: maps `resolver.Endpoint` to value `T` keyed by unordered address-string set.

**Important symbols / behavior**
- `AddressMap` is a deprecated alias to `AddressMapV2[any]`.
- `AddressMapV2[T].m map[Address]addressMapEntryList[T]`:
- Key uses only `Addr` + `ServerName` (`toMapKey`), while `Attributes` are matched inside per-key list (`find`).
- Explicitly ignores `BalancerAttributes`, `Metadata`, and `Type` semantics for keying.
- API: `Get`, `Set`, `Delete`, `Len`, deprecated `Keys`/`Values`, and iterator `All() iter.Seq2[Address,T]`.
- `EndpointMap[T]`:
- `encodeEndpoint(e)` base64-encodes each `addr.Addr`, sorts, joins with space => order-insensitive key.
- `Set` stores a reduced `decodedKey` (`Endpoint{Addresses: e.Addresses}`) for key iteration without decode.
- API: `Get`, `Set`, `Delete`, `Len`, deprecated `Keys`/`Values`, and `All()` iterator.

**Dependencies**
- Stdlib: `encoding/base64`, `sort`, `strings`.
- Go iterator package: `iter`.
- Local types from resolver package: `Address`, `Endpoint`, and `attributes.Equal` behavior via `Address.Attributes`.

**Integration role**
- Internal utility for deduplication/caching/grouping where resolver state elements need custom equality beyond plain struct map keys.
- Bridges migration from slice-return APIs (`Keys`/`Values`) toward iterator-based traversal (`All`).

**Risks / caveats**
- Not concurrency-safe; concurrent accesses can race.
- `AddressMapV2.Delete` leaves empty slices in map entries instead of deleting map key; functionally fine but can retain empty buckets.
- `EndpointMap` keying ignores non-address endpoint data and address attributes; also collapses duplicate address strings by key semantics.
- `AddressMapV2` key semantics can surprise callers expecting full `Address.Equal()` behavior.

**Study notes**
- Compare this file’s matching semantics with `resolver.Address.Equal` in `resolver.go`; they intentionally differ.
- Track deprecation path: `AddressMap`/`NewAddressMap`, `Keys`/`Values` likely removed in future grpc-go versions.
- `iter.Seq2` implies Go versions/toolchains where iterator abstractions are available in this vendored snapshot.

---

### `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/resolver/resolver.go`

**Purpose**
- Core resolver API surface for grpc-go: target parsing, resolver registration, resolver/clientconn contracts, and shared state types (`Address`, `Endpoint`, `State`).

**Important symbols / configuration**
- Global registry/config:
- `m map[string]Builder`: resolver builders by scheme.
- `defaultScheme = "passthrough"` (with note that `grpc.NewClient` default differs if not user-set).
- `Register`, `Get`, `SetDefaultScheme`, `GetDefaultScheme`.
- Data model:
- `Address`: network address + `ServerName`, `Attributes`, deprecated `BalancerAttributes`/`Metadata`; `Equal()` compares all fields.
- `Endpoint`: grouped addresses + endpoint attributes.
- `State`: resolver output (`Addresses`, `Endpoints`, `ServiceConfig`, `Attributes`) with migration notes from `Addresses` to `Endpoints`.
- Resolver interfaces:
- `Builder` (`Build`, `Scheme`), `Resolver` (`ResolveNow`, `Close`), `ClientConn` callbacks (`UpdateState`, `ReportError`, deprecated `NewAddress`, `ParseServiceConfig`), optional `AuthorityOverrider`.
- Target handling:
- `Target{URL url.URL}`, `Endpoint()` strips leading `/` for compatibility, `String()` canonicalizes.
- Validation helper:
- `ValidateEndpoints(endpoints []Endpoint)` errors on empty list or no addresses in any endpoint.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`, `net/url`, `strings`.
- grpc packages: `attributes`, `credentials`, `experimental/stats`, `internal`, `serviceconfig`.

**Integration role**
- Defines contracts resolver implementations must satisfy and how they communicate updates to gRPC core.
- Supplies compatibility shims/deprecations during transition from address-centric to endpoint-centric LB pipelines.
- Acts as shared type boundary between resolver plugins, balancers, and client connection management.

**Risks / caveats**
- Registry/default-scheme setters are init-time only and not thread-safe.
- `Address.ServerName` misuse can weaken TLS authority checks (explicit security warning).
- `Target.Endpoint()` leading-slash trim can misparse some URI styles (noted `unix:///...` workaround requirement).
- Mixed use of deprecated and new fields (`Addresses` vs `Endpoints`, `BalancerAttributes`, `Metadata`) can cause policy mismatches.
- `ValidateEndpoints` only checks existence of at least one address overall, not richer structural validity.

**Study notes**
- Review how containerd’s vendored grpc version uses `Endpoints` downstream before relying on endpoint-only resolver outputs.
- Audit custom resolvers for deprecated API usage (`NewAddress`, `AddressMap`, `BalancerAttributes`).
- Follow `internal.UserSetDefaultScheme` side effect when debugging target parsing defaults across dial paths.

