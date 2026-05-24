# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/resolver/resolver.go

Source group: `group-037738-42c9cd067eef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/resolver/map.go`

**Purpose**
- Provides non-thread-safe generic map utilities for gRPC resolver data structures:
- `AddressMapV2[T]`: keying `resolver.Address` while treating only `Addr`, `ServerName`, and `Attributes` as identity.
- `EndpointMap[T]`: keying `resolver.Endpoint` by unordered address-string set.

**Important symbols / configuration**
- `type AddressMap = AddressMapV2[any]` and `NewAddressMap()` are deprecated compatibility aliases.
- `toMapKey(addr)` strips fields except `Addr` and `ServerName`; `Attributes` matching is done separately in `addressMapEntryList.find()`.
- `AddressMapV2` methods: `Get`, `Set`, `Delete`, `Len`, deprecated `Keys`/`Values`, and iterator `All() iter.Seq2[Address,T]`.
- `EndpointMap` canonicalizes keys via `encodeEndpoint()`:
- Base64-encodes each `addr.Addr`, sorts, then joins with `" "` delimiter.
- Ignores endpoint/address attributes and non-`Addr` address fields for identity.
- `EndpointMap` methods: `Get`, `Set`, `Delete`, `Len`, deprecated `Keys`/`Values`, `All()`.

**Dependencies**
- Stdlib: `encoding/base64`, `sort`, `strings`.
- Go `iter` package for iterator-returning APIs.
- Internal types from same package: `Address`, `Endpoint`, and `Attributes.Equal()` behavior via `Address.Attributes`.

**Integration role**
- Utility layer for resolver/balancer internals needing stable dedupe/lookup semantics different from full struct equality.
- Supports transition from slice-returning enumeration (`Keys`/`Values`) to iterator-based traversal (`All()`).

**Risks / edge cases**
- Not concurrency-safe; caller must serialize access.
- `AddressMapV2.Delete()` keeps key with `nil` slice instead of deleting map key; functionally okay but can retain empty keys.
- `EndpointMap` identity drops duplicates, attributes, and address metadata; by design but can surprise consumers expecting full endpoint fidelity.
- `encodeEndpoint()` allocates and sorts on each call; potential hotspot for large/high-frequency updates.

**Study notes**
- Compare with `resolver.Address.Equal()` in `resolver.go`: `AddressMapV2` intentionally uses narrower equality semantics.
- Iterator migration (`All`) suggests newer grpc-go API style; deprecated methods indicate cleanup direction.

---

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/resolver/resolver.go`

**Purpose**
- Defines core experimental resolver API surface for grpc-go:
- resolver registry, target parsing abstractions, address/endpoint/state models, resolver/client interfaces, and endpoint validation helper.

**Important symbols / configuration**
- Global registry:
- `var m map[string]Builder`, `Register()`, `Get()`.
- `defaultScheme` initially `"passthrough"`; mutable via `SetDefaultScheme()` (init-time only).
- Data model:
- `Address` (includes `Addr`, `ServerName`, `Attributes`, deprecated `BalancerAttributes` and `Metadata`), `Equal()`, `String()`.
- `Endpoint` (`[]Address` + endpoint `Attributes`).
- `State` carries `Addresses`, `Endpoints`, `ServiceConfig`, resolver-level `Attributes`.
- Target and naming:
- `Target{URL url.URL}`, `Endpoint()` strips leading `/`, `String()` canonicalizes as `scheme://host/endpoint`.
- Interfaces:
- `Builder`, `Resolver`, `ClientConn`, optional `AuthorityOverrider`.
- Helper:
- `ValidateEndpoints(endpoints []Endpoint) error` enforces non-empty list and at least one address overall.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`, `net/url`, `strings`.
- grpc packages: `attributes`, `credentials`, `experimental/stats`, `internal`, `serviceconfig`.

**Integration role**
- Contract boundary between grpc client core and pluggable name resolvers.
- Registry (`Register`/`Get`) enables scheme-based resolver selection during dial.
- `State` is the payload resolvers push into client connection / load balancer pipeline.
- `ValidateEndpoints` supports “petiole” dual-stack policy flow (A61 reference).

**Risks / edge cases**
- Registry and default-scheme mutators are explicitly not thread-safe and intended only during initialization.
- `Target.Endpoint()` path trimming can misparse absolute-path-style targets (noted `unix:///...` caveat); resolvers may need to read raw `URL`.
- `Address.ServerName` is security-sensitive; untrusted values can weaken TLS authority checks.
- Ongoing deprecation transition (`Addresses` vs `Endpoints`, `BalancerAttributes`, `Metadata`, `ClientConn.NewAddress`) can create mixed-mode behavior across resolver/LB implementations.
- API marked experimental; compatibility risk for downstream vendored consumers.

**Study notes**
- This file is the semantic reference for how map helpers in `map.go` should interpret address/endpoint identity.
- Watch for grpc-go evolution around full endpoint-based balancing and removal of deprecated fields/methods.

