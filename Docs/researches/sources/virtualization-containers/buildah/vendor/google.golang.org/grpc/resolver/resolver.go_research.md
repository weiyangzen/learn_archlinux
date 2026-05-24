# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/resolver/resolver.go

Source group: `group-028209-a44e3207ae2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/resolver/map.go`

**Purpose**
- Provides two non-thread-safe generic map helpers for resolver data structures:
- `AddressMapV2[T]`: keys by `Address` identity focused on `Addr + ServerName + Attributes` (ignores balancer-only fields/metadata/type).
- `EndpointMap[T]`: keys by unordered set of endpoint address strings (`Addr` only), for deduplicating endpoint-equivalent entries.

**Important symbols / behavior**
- `AddressMap` is a deprecated alias to `AddressMapV2[any]`; `NewAddressMap()` is deprecated in favor of `NewAddressMapV2[T]()`.
- `toMapKey()` strips `Address` to `{Addr, ServerName}` for primary map key; attribute distinction handled in per-key slice via `addressMapEntryList.find()`.
- `AddressMapV2` APIs: `Get/Set/Delete/Len/Keys/Values/All`.
- `All()` returns `iter.Seq2[Address, T]` (iterator-style traversal).
- `EndpointMap` keying uses `encodeEndpoint()`:
- base64-encodes each `addr.Addr`
- sorts encoded addresses
- joins with `" "` delimiter
- makes endpoint key insensitive to address order.
- `EndpointMap.Set()` stores `decodedKey` as `Endpoint{Addresses: e.Addresses}` and value.
- `EndpointMap` APIs: `Get/Set/Delete/Len/Keys/Values/All`.

**Dependencies**
- Stdlib: `encoding/base64`, `sort`, `strings`.
- Go iterator package: `iter`.
- Local resolver types: `Address`, `Endpoint`, and `Attributes.Equal()` usage from resolver model.

**Integration role**
- Internal utility layer for resolver/LB components needing stable logical equality semantics that differ from full struct equality.
- Bridges old collection APIs (`Keys/Values`) to iterator-based traversal (`All`), indicating migration direction in grpc-go internals.

**Risks / caveats**
- Explicitly not safe for concurrent access.
- `AddressMapV2.Delete()` leaves empty slice entries in `m` (sets key to `nil` slice, not `delete`); semantics are fine but map cardinality may not reflect logical entry count.
- `EndpointMap` uniqueness ignores endpoint-level attributes and address attributes, and collapses duplicates/order; this is intentional but lossy.
- `EndpointMap.Set()` stores address slice reference directly (no deep copy), so external mutation of `e.Addresses` after `Set` can affect returned keys.
- `iter` dependency implies modern Go toolchain expectations.

**Study notes**
- Equality policy is domain-specific: full `Address.Equal()` is not used for `AddressMapV2`; only `Addr/ServerName/Attributes` matter.
- `EndpointMap` is best understood as a canonicalization map over backend address sets, not full endpoint identity.


## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/resolver/resolver.go`

**Purpose**
- Defines core gRPC resolver API surface: target parsing model, resolver/builder contracts, resolver-to-client update interfaces, and shared state structures.
- Maintains global resolver registry and default scheme behavior.

**Important symbols / configuration**
- Global registry/config:
- `var m map[string]Builder` (scheme -> builder)
- `defaultScheme = "passthrough"`
- `Register()`, `Get()`, `SetDefaultScheme()`, `GetDefaultScheme()`.
- `Address`:
- Connection address model with `Addr`, `ServerName`, `Attributes`, deprecated `BalancerAttributes`, deprecated `Metadata`.
- `Equal()` compares all fields (including deprecated fields).
- Security warning: `ServerName` must be trusted.
- `BuildOptions` carries resolver construction context: creds, dialer, authority, metrics recorder, and service-config toggle.
- `Endpoint`: group of addresses plus endpoint attributes.
- `State`: resolver output to client conn (`Addresses`, `Endpoints`, `ServiceConfig`, resolver-level `Attributes`), with transition notes from addresses to endpoints.
- `ClientConn` callback interface for resolver updates (`UpdateState`, `ReportError`, deprecated `NewAddress`, `ParseServiceConfig`).
- `Target` wrapper around parsed `url.URL`:
- `Endpoint()` strips leading `/` for compatibility.
- `String()` canonicalizes as `scheme://host/endpoint`.
- `Builder` and `Resolver` interfaces define creation and lifecycle (`Build`, `Scheme`, `ResolveNow`, `Close`).
- Optional `AuthorityOverrider` extension for custom `:authority`.
- `ValidateEndpoints()` enforces non-empty endpoints and at least one address total.

**Dependencies**
- Stdlib: `context`, `errors`, `fmt`, `net`, `net/url`, `strings`.
- gRPC modules: `attributes`, `credentials`, `experimental/stats`, `internal`, `serviceconfig`.

**Integration role**
- Central contract file that all resolver implementations and gRPC dialing flow depend on.
- Establishes backward-compatibility bridge (deprecated address APIs) while moving ecosystem toward endpoint-based model.
- Registry/default-scheme functions influence resolver selection during dial target parsing/reparse.

**Risks / caveats**
- Registry/default scheme mutation is init-time only and not thread-safe.
- `Target.Endpoint()` slash trimming is compatibility-driven and can be incorrect for some URI forms (noted `unix:///...` caveat); resolvers may need to use raw `URL`.
- `Address.Metadata` direct `==` comparison in `Equal()` can be fragile/non-recursive and depends on comparable dynamic types.
- Mixed usage of `Addresses` vs `Endpoints` can cause behavior differences across LB policies.
- `AuthorityOverrider` must return valid RFC3986-compatible authority and avoid blocking.

**Study notes**
- Read this as the authoritative resolver contract layer; concrete resolvers should be interpreted against these invariants.
- Watch deprecation trajectory: `Addresses`/`BalancerAttributes`/`Metadata` are legacy paths; endpoint-centric flows are the intended future.

