# Research: sources/virtualization-containers/moby/api/types/network/disconnect_request.go

Source group: `group-032334-94fe35a811aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/api/types/network/config_reference.go`
- **Purpose:** Defines `ConfigReference`, used to point a network at a pre-existing config-only network.
- **Important symbols/config:** `Network string` (`json:"Network"`), documented as name-only (not ID).
- **Dependencies:** No imports; pure data model.
- **Integration role:** Embedded in `Network.ConfigFrom` and `CreateRequest.ConfigFrom` to support config inheritance.
- **Risks/study notes:** Name-based reference can break if network names change; file is generated (`go-swagger`), so edits should be made in source spec, not here.

## FILE: `sources/virtualization-containers/moby/api/types/network/connect_request.go`
- **Purpose:** Request payload for connecting a container to a network.
- **Important symbols/config:** `Container` (required), optional `EndpointConfig *EndpointSettings`.
- **Dependencies:** Depends on handwritten `EndpointSettings` type from `endpoint.go`.
- **Integration role:** Client/server contract for `network connect` API.
- **Risks/study notes:** `Container` accepts ID or name, so name ambiguity is possible; optional endpoint config means daemon-side defaults are significant.

## FILE: `sources/virtualization-containers/moby/api/types/network/create_response.go`
- **Purpose:** Response model for network creation.
- **Important symbols/config:** `ID` (`json:"Id"`), `Warning`.
- **Dependencies:** No imports.
- **Integration role:** Returned by network create API call.
- **Risks/study notes:** `Warning` is a single string (not list), so multiple warnings may be flattened by caller/daemon conventions.

## FILE: `sources/virtualization-containers/moby/api/types/network/disconnect_request.go`
- **Purpose:** Request payload for disconnecting a container from a network.
- **Important symbols/config:** `Container` (required), `Force bool`.
- **Dependencies:** No imports.
- **Integration role:** Client/server contract for `network disconnect`.
- **Risks/study notes:** `Force` may hide lifecycle/order issues if used broadly; container identifier ambiguity similar to connect.

## FILE: `sources/virtualization-containers/moby/api/types/network/endpoint.go`
- **Purpose:** Core endpoint configuration/operational structs plus deep-copy helpers.
- **Important symbols/config:** `EndpointSettings`, `EndpointIPAMConfig`, `GwPriority`, `DNSNames`, `DriverOpts`, address fields using `netip`.
- **Dependencies:** `maps`, `slices`, `net/netip`, custom `HardwareAddr`.
- **Integration role:** Shared by connect/create flows and container networking config (`NetworkingConfig.EndpointsConfig`).
- **Risks/study notes:** Mixed “desired config” and “runtime state” in one struct can confuse ownership; JSON tag `omitzero` is nonstandard and serializer-dependent; copy helpers are correct and avoid aliasing on slices/maps.

## FILE: `sources/virtualization-containers/moby/api/types/network/endpoint_resource.go`
- **Purpose:** Describes allocated endpoint resources inside inspect output.
- **Important symbols/config:** `Name`, `EndpointID`, `MacAddress`, `IPv4Address/IPv6Address` as `netip.Prefix`.
- **Dependencies:** `net/netip`, `HardwareAddr`.
- **Integration role:** Value type of `Inspect.Containers`.
- **Risks/study notes:** Generated schema reflects operational snapshot; prefix formatting/parsing behavior depends on JSON handling of `netip.Prefix`.

## FILE: `sources/virtualization-containers/moby/api/types/network/hwaddr.go`
- **Purpose:** Wraps `net.HardwareAddr` with text marshal/unmarshal support.
- **Important symbols/config:** `type HardwareAddr net.HardwareAddr`; methods `UnmarshalText`, `MarshalText`, `String`.
- **Dependencies:** `net`, `encoding`, `fmt`.
- **Integration role:** Used across endpoint/resource models for MAC address JSON/text conversion.
- **Risks/study notes:** Empty input sets value to `nil`; callers must distinguish `nil` vs empty slice semantics where relevant.

## FILE: `sources/virtualization-containers/moby/api/types/network/hwaddr_test.go`
- **Purpose:** Verifies `HardwareAddr` text and JSON round-trip behavior.
- **Important symbols/config:** Coverage for empty, valid, invalid MAC input; confirms marshal result for nil/empty as `""`.
- **Dependencies:** `encoding/json`, `gotest.tools/v3/assert`.
- **Integration role:** Guards API contract for MAC serialization/deserialization.
- **Risks/study notes:** Tests assert exact string forms; any future normalization changes could be breaking.

## FILE: `sources/virtualization-containers/moby/api/types/network/inspect.go`
- **Purpose:** Full inspect response model (`Network` + attached runtime maps).
- **Important symbols/config:** Embedded `Network`; `Containers map[string]EndpointResource`; optional `Services`, `Status`.
- **Dependencies:** Types from same package.
- **Integration role:** Main payload for `GET /networks/{id}`-style inspection.
- **Risks/study notes:** Optional fields are scope-dependent (swarm/local); consumers should handle absent maps/pointers safely.

## FILE: `sources/virtualization-containers/moby/api/types/network/ipam.go`
- **Purpose:** Handwritten IPAM models used by network and endpoint configuration.
- **Important symbols/config:** `IPAM`, `IPAMConfig`, `AuxAddress`, alias `SubnetStatuses`.
- **Dependencies:** `net/netip`.
- **Integration role:** Embedded in `Network`, `CreateRequest`, and status models.
- **Risks/study notes:** Uses `omitzero` tags on netip fields; behavior may vary with serializer/tooling and Go version.

## FILE: `sources/virtualization-containers/moby/api/types/network/ipam_status.go`
- **Purpose:** Generated runtime IPAM status wrapper.
- **Important symbols/config:** `Subnets SubnetStatuses`.
- **Dependencies:** Alias/type definitions from package (`SubnetStatuses`, `SubnetStatus`).
- **Integration role:** Nested under `Status.IPAM`.
- **Risks/study notes:** Omitted when empty; consumers should not assume `Subnets` exists.

## FILE: `sources/virtualization-containers/moby/api/types/network/network.go`
- **Purpose:** Canonical generated network object used in API payloads.
- **Important symbols/config:** Identity (`Name`, `ID`), lifecycle (`Created`), driver/scope flags, `IPAM`, `ConfigFrom`, `ConfigOnly`, `Options`, `Labels`, optional `Peers`.
- **Dependencies:** `time.Time` alias import, many local types.
- **Integration role:** Base model embedded by `Inspect` and `Summary`.
- **Risks/study notes:** Contains both static config and some topology/runtime-related fields; swarm/local feature gating means partial population is normal.

## FILE: `sources/virtualization-containers/moby/api/types/network/network_types.go`
- **Purpose:** Handwritten constants and request-side helper models.
- **Important symbols/config:** Network mode constants (`default`, `host`, `none`, `bridge`, `nat`), `CreateRequest`, `NetworkingConfig`, `PruneReport`.
- **Dependencies:** Local package types (`IPAM`, `ConfigReference`, `EndpointSettings`).
- **Integration role:** Primary client-side request types for create/connect/container networking.
- **Risks/study notes:** `EnableIPv4/EnableIPv6` are pointers to preserve tri-state (unset vs false); misuse of zero values can change API behavior.

## FILE: `sources/virtualization-containers/moby/api/types/network/peer_info.go`
- **Purpose:** Represents a swarm overlay peer node.
- **Important symbols/config:** `Name`, `IP netip.Addr`.
- **Dependencies:** `net/netip`.
- **Integration role:** Elements of `Network.Peers`.
- **Risks/study notes:** Only relevant/present for overlay/swarm contexts; non-swarm consumers must tolerate absence.

## FILE: `sources/virtualization-containers/moby/api/types/network/port.go`
- **Purpose:** Rich typed model for ports and port ranges with parsing, normalization, marshaling, and iteration.
- **Important symbols/config:** `IPProtocol` (`tcp`,`udp`,`sctp`), `Port`, `PortRange`, `Parse*`, `MustParse*`, `PortFrom`, `PortRangeFrom`, `All()`, `PortMap`, `PortBinding`.
- **Dependencies:** `iter`, `unique`, `net/netip`, parsing/string libs.
- **Integration role:** Strongly typed replacement for raw string ports in networking/binding APIs.
- **Risks/study notes:** Accepts arbitrary protocol tokens beyond constants (e.g., suffixes like `tcp:ipv6only`); relies on newer Go stdlib packages (`iter`, `unique`) implying minimum Go version constraints; zero-value semantics are intentionally special (ephemeral host port handling).

## FILE: `sources/virtualization-containers/moby/api/types/network/port_test.go`
- **Purpose:** Comprehensive tests/benchmarks for `Port` and `PortRange`.
- **Important symbols/config:** Valid/invalid parse cases, normalization, JSON/text round-trips, `All()` iteration behavior, benchmark for single/range iteration.
- **Dependencies:** `gotest.tools`, `encoding/json`, `slices`, helpers `portFrom`/`portRangeFrom`.
- **Integration role:** Locks down API and edge-case semantics for all port parsing/manipulation.
- **Risks/study notes:** Includes explicit TODO around `0-0/tcp` semantics; this is a known design edge and worth tracking before behavior changes.

## FILE: `sources/virtualization-containers/moby/api/types/network/service_info.go`
- **Purpose:** Swarm service-level network info plus backend tasks.
- **Important symbols/config:** `VIP`, `Ports []string`, `LocalLBIndex`, `Tasks []Task`.
- **Dependencies:** `net/netip`, local `Task`.
- **Integration role:** Values in `Inspect.Services`.
- **Risks/study notes:** `Ports` are untyped strings here (contrast with typed `Port` elsewhere), so parsing consistency is delegated to consumers.

## FILE: `sources/virtualization-containers/moby/api/types/network/status.go`
- **Purpose:** Top-level runtime status wrapper for network inspect.
- **Important symbols/config:** `IPAM IPAMStatus`.
- **Dependencies:** Local `IPAMStatus`.
- **Integration role:** Optional `Inspect.Status`.
- **Risks/study notes:** Minimal wrapper today; can expand in future without changing inspect shape.

## FILE: `sources/virtualization-containers/moby/api/types/network/subnet_status.go`
- **Purpose:** Per-subnet allocation counters.
- **Important symbols/config:** `IPsInUse`, `DynamicIPsAvailable` (`uint64`, saturating semantics documented).
- **Dependencies:** No imports.
- **Integration role:** Value type in `IPAMStatus.Subnets`.
- **Risks/study notes:** Counters are saturating; capacity math should not assume exact totals beyond `2^64-1`.

## FILE: `sources/virtualization-containers/moby/api/types/network/summary.go`
- **Purpose:** Network list item model.
- **Important symbols/config:** Embeds `Network` directly.
- **Dependencies:** Local `Network`.
- **Integration role:** Response item for list operations.
- **Risks/study notes:** Embedding means summary currently mirrors full network shape; consumers should avoid assuming strict minimality.

## FILE: `sources/virtualization-containers/moby/api/types/network/task.go`
- **Purpose:** Represents one backend task attached to a service/network.
- **Important symbols/config:** `Name`, `EndpointID`, `EndpointIP`, `Info map[string]string`.
- **Dependencies:** `net/netip`.
- **Integration role:** Elements of `ServiceInfo.Tasks`.
- **Risks/study notes:** `Info` is free-form string map, so schema stability depends on daemon conventions rather than type guarantees.

