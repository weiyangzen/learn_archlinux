# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/resolver/resolver.go

Source group: `group-035987-aac42a335617`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/resolver/map.go`

- **Purpose:** Provides two non-concurrent helper maps for resolver-layer dedup/indexing:
  - `AddressMapV2[T]`: maps `resolver.Address` to arbitrary values while matching on `Addr`, `ServerName`, and `Attributes` (ignoring `BalancerAttributes`, `Metadata`, `Type`-like fields).
  - `EndpointMap[T]`: maps `resolver.Endpoint` by an unordered signature of address **strings** only.
- **Important symbols/configuration:**
  - `type AddressMap = AddressMapV2[any]` and `NewAddressMap()` are deprecated compatibility shims.
  - `toMapKey()` normalizes map keys to `{Addr, ServerName}`; attribute-level distinction is handled via per-key slice search (`addressMapEntryList.find` using `Attributes.Equal`).
  - `All()` methods use `iter.Seq2` iterators; `Keys()`/`Values()` are deprecated.
  - `encodeEndpoint()` base64-encodes each `addr.Addr`, sorts, joins with `" "` to create deterministic key.
- **Dependencies:**
  - Stdlib: `encoding/base64`, `sort`, `strings`.
  - Go iterator package: `iter`.
  - Local types from same package: `Address`, `Endpoint`.
- **Integration role:** Utility container types used by resolvers/LB plumbing to compare and store addresses/endpoints with gRPC-specific equality semantics, avoiding direct struct-key pitfalls with non-comparable fields (`Attributes` pointers/content).
- **Risks/edge cases:**
  - Not thread-safe; concurrent access can race/panic.
  - `AddressMapV2.Delete()` keeps map key with `nil` slice instead of deleting key; can retain empty buckets under high churn.
  - `EndpointMap` keying ignores `ServerName`, attributes, and endpoint-level metadata by design; collisions/overwrites are possible when those differ but address strings match.
  - “unordered set” wording is slightly stronger than implementation; key is effectively an unordered multiset of address strings.
- **Study notes:**
  - Compare callers’ expectations of endpoint identity vs. `encodeEndpoint()` semantics.
  - Check Go/toolchain requirement for `iter.Seq2` usage in this vendored tree.
  - Review where deprecated `Keys()`/`Values()` still used and migration path to `All()`.

## `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/resolver/resolver.go`

- **Purpose:** Defines gRPC resolver public API contracts and core data models (targets, addresses, endpoints, resolver state, registry of resolver builders).
- **Important symbols/configuration:**
  - Global registry: `m map[string]Builder`, `Register()`, `Get()`.
  - Default scheme control: `defaultScheme` (initial `"passthrough"`), `SetDefaultScheme()`, `GetDefaultScheme()`.
  - Core models/interfaces: `Address`, `Endpoint`, `State`, `Target`, `Builder`, `Resolver`, `ClientConn`, `AuthorityOverrider`.
  - `Target.Endpoint()` strips leading `/` for compatibility (notably impacts paths like `unix:///...`; comment documents workaround via `Target.URL`).
  - `ValidateEndpoints()` enforces non-empty endpoint list and at least one address across endpoints.
- **Dependencies:**
  - Stdlib: `context`, `errors`, `fmt`, `net`, `net/url`, `strings`.
  - gRPC packages: `attributes`, `credentials`, `experimental/stats`, `internal`, `serviceconfig`.
- **Integration role:** Central contract layer between `grpc.Dial`/`ClientConn` and concrete resolvers (dns, passthrough, unix, custom). This file defines how resolvers publish address/service-config updates and how dialing targets are interpreted.
- **Risks/edge cases:**
  - Registry/default-scheme mutation is explicitly init-time only and not thread-safe.
  - `Address.ServerName` is security-sensitive; untrusted input can weaken TLS authority checks.
  - Mixed legacy/new fields (`Addresses` vs `Endpoints`, deprecated `Metadata`/`BalancerAttributes`) can cause behavioral mismatch across older LB policies.
  - `Target.Endpoint()` compatibility trimming can be surprising for path-based schemes if callers ignore `Target.URL`.
- **Study notes:**
  - Trace how this vendored version is consumed by Podman’s gRPC clients and which resolver schemes are actually registered.
  - Audit custom resolvers for proper `UpdateState()` usage and `ResolveNow()` concurrency behavior.
  - Check migration readiness from `State.Addresses` toward `State.Endpoints` in downstream balancers.

