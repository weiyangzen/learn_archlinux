# Research: sources/virtualization-containers/moby/daemon/libnetwork/driverapi/driverapi_test.go

Source group: `group-032525-44c99d09e87d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/driverapi/driverapi.go`

**Purpose**
Defines the core driver contract between libnetwork and network/IPAM plugins: lifecycle (`CreateNetwork`, `CreateEndpoint`, `Join`, `Leave`, etc.), optional capabilities, and shared data types.

**Important symbols / configuration**
- `Driver` interface: primary plugin API.
- Optional extension interfaces:
  - `TableWatcher` (gossip/networkDB CRUD notifications)
  - `ExtConner` (external connectivity programming around gateway endpoint changes)
  - `IPv6Releaser` (signal IPv6 address loss after endpoint creation)
  - `GwAllocChecker` (skip gateway allocation decision)
- `NetworkAllocator`: swarm/cnm allocator-specific resource allocation API.
- `NetworkInfo`, `InterfaceInfo`, `InterfaceNameInfo`, `JoinInfo`: callback/setter surfaces used during create/join flows.
- `Capability{DataScope, ConnectivityScope}`: driver capability metadata used at registration.
- `IPAMData`: network pool/gateway/aux-address payload passed to drivers.
- `ObjectType` constants and `IsValidType`: table/object typing for networkDB-related entries.

**Dependencies**
- `context`, `net`
- internal libnetwork packages: `options`, `types`.

**Integration role**
This is the package boundary all drivers integrate against; daemon/libnetwork uses these interfaces for polymorphic driver execution and optional behavior detection via interface assertions.

**Risks / caveats**
- Interface evolution is high-impact: signature changes ripple to all drivers.
- `ExtConner` name is non-obvious (historical typo-like naming), can confuse implementers.
- Comments imply ordering/semantics (e.g., `ProgramExternalConnectivity`) that plugins must strictly follow; violations can cause routing regressions.

**Study notes**
- Read call sites for `Join`/`Leave` and gateway transitions to understand exact invocation patterns.
- Map where optional interfaces are type-asserted to see when each capability is actually used.

---

## `sources/virtualization-containers/moby/daemon/libnetwork/driverapi/driverapi_test.go`

**Purpose**
Validates `IPAMData` serialization and validation behavior.

**Important symbols / checks**
- `TestIPDataMarshalling`: round-trip JSON marshal/unmarshal on `IPAMData`.
- `TestValidateAndIsV6`: checks `IsV6()` and `Validate()` error paths.
- `compareAddresses`: map equality helper using `types.CompareIPNet`.

**Dependencies**
- `encoding/json`, `net`, `testing`
- `daemon/libnetwork/types` (`CompareIPNet`, `ParseCIDR`).

**Integration role**
Acts as regression guard for wire-format compatibility and basic IPAM consistency logic used by driver inputs.

**Risks / caveats**
- Several negative-path assertions only check “error exists,” not specific error reason.
- In this snippet, some scenarios set `Gateway=nil` before tests intended for aux/gateway-range issues, so failures may come from the generic “invalid gateway address” branch instead of the targeted branch.

**Study notes**
- Strengthen tests by asserting error substrings/types per scenario.
- Add explicit nil/empty AuxAddresses and malformed JSON cases.

---

## `sources/virtualization-containers/moby/daemon/libnetwork/driverapi/errors.go`

**Purpose**
Defines typed driver API errors with semantic marker methods (`NotFound`, `Forbidden`, `NotImplemented`).

**Important symbols**
- `ErrNoNetwork`, `ErrNoEndpoint` (`NotFound`)
- `ErrEndpointExists`, `ErrActiveRegistration` (`Forbidden`)
- `ErrNotImplemented` (`NotImplemented`)

**Dependencies**
- `fmt`

**Integration role**
Enables higher layers to classify errors by capability/interface checks (marker methods) instead of string matching.

**Risks / caveats**
- Marker methods are empty and rely on out-of-band type assertions; if wrapped incorrectly, classification may be lost.
- Message strings are user-visible and may be relied upon indirectly by tests/log parsing.

**Study notes**
- Trace how libnetwork normalizes these errors for API responses/status codes.
- Check whether modern `errors.Is/As` wrappers preserve expected behavior.

---

## `sources/virtualization-containers/moby/daemon/libnetwork/driverapi/ipamdata.go`

**Purpose**
Implements `IPAMData` behavior: JSON codec, semantic validation, string formatting, and conversion to API-level `network.IPAMConfig`.

**Important symbols / behavior**
- `MarshalJSON` / `UnmarshalJSON`: custom string-based CIDR encoding for `Pool`, `Gateway`, `AuxAddresses`.
- `Validate`:
  - requires non-nil `Pool` and `Gateway`
  - enforces IPv4/IPv6 family consistency
  - ensures gateway and aux addresses are inside pool.
- `IsV6`: family check by `Pool.IP.To4()==nil`.
- `IPAMConfig`: converts to `network.IPAMConfig` using `netip`/`netiputil`, unmapping IPv4-mapped addresses.

**Dependencies**
- stdlib: `encoding/json`, `fmt`, `maps`, `net`, `net/netip`
- moby internals: `api/types/network`, `daemon/internal/netiputil`, `daemon/libnetwork/types`, `internal/iterutil`.

**Integration role**
Bridges driver-facing IPAM payloads with daemon API/network config structures; central validation gate before driver operations.

**Risks / caveats**
- `UnmarshalJSON` uses unchecked type assertions (`m["AddressSpace"].(string)`, `v.(string)`), so malformed JSON can panic instead of returning structured errors.
- `Validate` enforces gateway presence; callers expecting optional gateway must handle this contract explicitly.
- Error text in one aux-range branch references `i.Gateway` in message for secondary IP context (potentially confusing diagnostics).

**Study notes**
- Harden `UnmarshalJSON` with safe assertions and typed decoding structs.
- Add tests for malformed/missing fields and panic prevention.


