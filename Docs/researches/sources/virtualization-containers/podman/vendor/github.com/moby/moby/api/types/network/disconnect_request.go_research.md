# Research: sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/disconnect_request.go

Source group: `group-035346-3a7664c8aaac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/config_reference.go`
- **Purpose:** Defines `ConfigReference`, used to point a network at a config-only source network.
- **Important symbols/config:** `ConfigReference.Network` (`json:"Network"`), documented as **name-only** (not ID).
- **Dependencies:** None beyond package-local type system.
- **Integration role:** Embedded in network create/inspect models (`Network.ConfigFrom`) to support config inheritance.
- **Risks:** Validation must reject IDs and non-config-only targets; this file is generated, so manual edits are overwritten.
- **Study notes:** Track server-side validation path for `ConfigFrom` to confirm behavior on missing/mismatched source network.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/connect_request.go`
- **Purpose:** Payload model for connecting a container to a network.
- **Important symbols/config:** `ConnectRequest.Container` (required), `EndpointConfig *EndpointSettings` (optional endpoint-level overrides).
- **Dependencies:** Depends on `EndpointSettings` from `endpoint.go`.
- **Integration role:** API boundary type for network attach operations (`docker/podman network connect` style flow).
- **Risks:** Nil `EndpointConfig` requires defaults; malformed endpoint fields propagate into runtime attach failures.
- **Study notes:** Compare how daemon merges `EndpointConfig` with network defaults.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/create_response.go`
- **Purpose:** Response model for successful network creation.
- **Important symbols/config:** `ID` (`json:"Id"`), `Warning` (`json:"Warning"`).
- **Dependencies:** None.
- **Integration role:** Returned by create endpoint; caller uses `ID` for follow-up inspect/connect.
- **Risks:** `Warning` is singular string (not list), so multiple warnings may be condensed/lost in upstream formatting.
- **Study notes:** Verify if empty warning is common and how clients surface it.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/disconnect_request.go`
- **Purpose:** Payload model for disconnecting a container from a network.
- **Important symbols/config:** `Container` (required), `Force` (`json:"Force"`).
- **Dependencies:** None.
- **Integration role:** API contract for detach operations.
- **Risks:** `Force` semantics can hide graceful teardown failures; behavior may differ for running vs stopped containers.
- **Study notes:** Check daemon behavior when endpoint is absent and `Force=true`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/endpoint.go`
- **Purpose:** Core in-memory endpoint and per-endpoint IPAM configuration types.
- **Important symbols/config:** `EndpointSettings` (IPAM, aliases, driver opts, gateway priority, runtime-assigned addresses/IDs), `EndpointIPAMConfig` (IPv4/IPv6/link-local), `Copy()` methods for deep-copy safety.
- **Dependencies:** `maps`, `slices`, `net/netip`, package `HardwareAddr`.
- **Integration role:** Used in connect requests, container networking config, and endpoint state handling.
- **Risks:** `GwPriority` tie-break relies on network-name ordering outside this file; `omitzero` tags on `netip` fields require compatible JSON handling; shallow copy bugs avoided via `Copy()` but callers must use it consistently.
- **Study notes:** Confirm all mutation paths call `Copy()` before sharing across goroutines/components.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/endpoint_resource.go`
- **Purpose:** API model representing resources assigned to one container endpoint within a network inspect response.
- **Important symbols/config:** `Name`, `EndpointID`, `MacAddress`, `IPv4Address netip.Prefix`, `IPv6Address netip.Prefix`.
- **Dependencies:** `net/netip`, `HardwareAddr`.
- **Integration role:** Value type inside `Inspect.Containers` map.
- **Risks:** Prefix fields require CIDR parsing compatibility; empty IPv6 may serialize as zero prefix semantics that clients misread.
- **Study notes:** Verify client compatibility for zero/invalid `netip.Prefix` in JSON.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/hwaddr.go`
- **Purpose:** Wrapper type `HardwareAddr` around `net.HardwareAddr` adding text marshal/unmarshal support.
- **Important symbols/config:** `UnmarshalText`, `MarshalText`, `String`; interface assertions for `encoding.TextMarshaler`/`TextUnmarshaler`.
- **Dependencies:** `encoding`, `fmt`, `net`.
- **Integration role:** Normalizes MAC handling across API structs.
- **Risks:** Empty text unmarshals to `nil` (distinct from zero-length non-nil slices in some comparisons); parse errors depend on `net.ParseMAC` strictness.
- **Study notes:** Check JSON codec path to ensure text methods are actually used in all serializers.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/inspect.go`
- **Purpose:** Full network inspect response model.
- **Important symbols/config:** Embeds `Network`; `Containers map[string]EndpointResource`; optional `Services`; optional `Status`.
- **Dependencies:** `Network`, `EndpointResource`, `ServiceInfo`, `Status`.
- **Integration role:** Primary read model for detailed network state queries.
- **Risks:** Map keys/values are loosely structured for clients; optional fields vary by scope/driver (local vs swarm), so consumers must handle omissions.
- **Study notes:** Verify which fields are guaranteed by API version and network driver.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/ipam.go`
- **Purpose:** IPAM configuration models for network creation/representation.
- **Important symbols/config:** `IPAM{Driver,Options,Config}`, `IPAMConfig{Subnet,IPRange,Gateway,AuxAddress}`, alias `SubnetStatuses`.
- **Dependencies:** `net/netip`.
- **Integration role:** Embedded in `Network`, create requests, and status reporting.
- **Risks:** `omitzero` on `netip` fields may hide unset vs intentionally-zero ambiguity; IP range validity is external to this model.
- **Study notes:** Trace daemon validation for overlap/conflict checks on `Subnet`/`IPRange`.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/ipam_status.go`
- **Purpose:** Runtime IPAM status model.
- **Important symbols/config:** `IPAMStatus.Subnets SubnetStatuses`.
- **Dependencies:** Alias from `ipam.go`, generated swagger model.
- **Integration role:** Nested under `Status` for inspect/runtime visibility.
- **Risks:** Large subnet counts may be expensive to compute upstream; omitted field behavior (`omitempty`) can mask “no data” vs “feature unsupported”.
- **Study notes:** Check when status is populated (all drivers vs selected ones).

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/network.go`
- **Purpose:** Canonical API model for a network object.
- **Important symbols/config:** Identity (`Name`,`ID`,`Created`), topology (`Scope`,`Driver`,`EnableIPv4/6`,`IPAM`), behavior flags (`Internal`,`Attachable`,`Ingress`,`ConfigOnly`), metadata (`Options`,`Labels`), cluster peers (`Peers`), config inheritance (`ConfigFrom`).
- **Dependencies:** `time.Time` alias import, plus many local types (`IPAM`, `ConfigReference`, `PeerInfo`).
- **Integration role:** Embedded in list/summary/inspect responses and informs orchestration decisions.
- **Risks:** Mixed generated/manual ecosystem can drift if non-generated request structs evolve separately; boolean defaults may differ by API version/daemon.
- **Study notes:** Compare with `CreateRequest` to identify fields accepted on create vs read-only/runtime-derived.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/network_types.go`
- **Purpose:** Hand-written companion types/constants for network operations.
- **Important symbols/config:** Network mode constants (`default`,`host`,`none`,`bridge`,`nat`); `CreateRequest`; `NetworkingConfig.EndpointsConfig`; `PruneReport`.
- **Dependencies:** `IPAM`, `ConfigReference`, `EndpointSettings`.
- **Integration role:** Request-side and CLI/runtime glue types not fully represented in generated swagger outputs.
- **Risks:** `CreateRequest` fields mostly lack explicit JSON tags (except omitempty bool pointers), so encoding relies on Go default field names; potential mismatch with generated response types.
- **Study notes:** Confirm marshaling contract used by client path (custom encoder vs stdlib) to avoid casing/tag regressions.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/peer_info.go`
- **Purpose:** Model for overlay network peer nodes (swarm).
- **Important symbols/config:** `PeerInfo{Name, IP}`.
- **Dependencies:** `net/netip`.
- **Integration role:** `Network.Peers` population for overlay/swarm visibility.
- **Risks:** Optional presence depends on driver/scope; consumers must not assume peers on non-overlay networks.
- **Study notes:** Investigate whether peer `Name` is stable node ID or human-readable alias across versions.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/port.go`
- **Purpose:** Strongly-typed port and port-range parsing/serialization utilities plus binding maps.
- **Important symbols/config:** `IPProtocol` constants (`tcp`,`udp`,`sctp`), `Port`, `PortRange`, parsers (`ParsePort`, `ParsePortRange`), constructors (`PortFrom`, `PortRangeFrom`), text marshal/unmarshal, iteration via `PortRange.All`, aliases `PortSet`, `PortMap`, `PortBinding`.
- **Dependencies:** `errors`, `fmt`, `iter`, `net/netip`, `strconv`, `strings`, `unique`.
- **Integration role:** Shared normalization/validation layer for published ports, bindings, and API serialization.
- **Risks:** Protocol normalization lowercases but does not whitelist beyond constants (unknown protocol strings can still be represented); zero-value semantics are nuanced (`invalid` vs ephemeral host-port logic in range iteration); reliance on `unique.Handle` means equality semantics depend on canonicalization.
- **Study notes:** Audit call sites for `IsZero`/`IsValid` checks before `String()` and for acceptance/rejection of nonstandard protocol tokens.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/service_info.go`
- **Purpose:** Swarm service-level networking info with backend task list.
- **Important symbols/config:** `VIP`, `Ports []string`, `LocalLBIndex`, `Tasks []Task`.
- **Dependencies:** `net/netip`, local `Task`.
- **Integration role:** Values in `Inspect.Services` for swarm-scope network introspection.
- **Risks:** `Ports` typed as raw strings (not structured port objects), so parsing burden moves to clients.
- **Study notes:** Map `Ports` string format to `port.go` conventions and verify consistency.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/status.go`
- **Purpose:** Wrapper for runtime network status.
- **Important symbols/config:** `Status.IPAM IPAMStatus`.
- **Dependencies:** `IPAMStatus`.
- **Integration role:** Optional component of network inspect response.
- **Risks:** Narrow scope (currently only IPAM); future expansion may require version-aware decoding in clients.
- **Study notes:** Check API version gates for `Status` availability.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/subnet_status.go`
- **Purpose:** Per-subnet allocation counters.
- **Important symbols/config:** `IPsInUse`, `DynamicIPsAvailable` as `uint64` with saturation semantics in docs.
- **Dependencies:** None.
- **Integration role:** Value entries under `IPAMStatus.Subnets`.
- **Risks:** Saturation-at-max can hide true counts above limit; semantics include reserved addresses, not just active container leases.
- **Study notes:** Verify producer logic for what counts as “reserved” across drivers.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/summary.go`
- **Purpose:** Network list item model.
- **Important symbols/config:** `Summary` embeds `Network` directly (no extra fields).
- **Dependencies:** `Network`.
- **Integration role:** API list responses can reuse full network schema via wrapper type.
- **Risks:** Embedding full model may expose more fields than some clients expect from “summary”.
- **Study notes:** Compare actual list endpoint payload shape vs inspect payload for field sparsity.

### `sources/virtualization-containers/podman/vendor/github.com/moby/moby/api/types/network/task.go`
- **Purpose:** Describes one service backend task in network context.
- **Important symbols/config:** `Name`, `EndpointID`, `EndpointIP netip.Addr`, `Info map[string]string`.
- **Dependencies:** `net/netip`.
- **Integration role:** Nested in `ServiceInfo.Tasks` for swarm networking introspection.
- **Risks:** `Info` is unstructured key/value data; schema drift is possible without compile-time guarantees.
- **Study notes:** Identify stable keys used in `Info` by daemon/CLI to document contract.

