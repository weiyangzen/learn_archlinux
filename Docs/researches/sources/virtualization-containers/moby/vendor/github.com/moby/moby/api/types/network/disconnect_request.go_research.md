# Research: sources/virtualization-containers/moby/vendor/github.com/moby/moby/api/types/network/disconnect_request.go

Source group: `group-033739-826285f10a6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config_reference.go`
- **Purpose**: Defines `ConfigReference`, used to point a network at a config-only source network.
- **Important symbols/config**: `ConfigReference.Network` (string, JSON key `Network`), name-only reference (not ID).
- **Dependencies**: None beyond package-local types.
- **Integration role**: Embedded in `Network` and referenced by `CreateRequest.ConfigFrom` for config inheritance.
- **Risks**: Validation is external; wrong/nonexistent names fail later in API flow.
- **Study notes**: Swagger-generated model; treat as API contract, not behavior code.

### `connect_request.go`
- **Purpose**: Request payload for connecting a container to an existing network.
- **Important symbols/config**: `ConnectRequest.Container` (required), `EndpointConfig *EndpointSettings` (optional overrides).
- **Dependencies**: Depends on `EndpointSettings` from `endpoint.go`.
- **Integration role**: Used by Engine API network connect endpoint.
- **Risks**: Nil `EndpointConfig` means defaults; caller must ensure container ID/name validity.
- **Study notes**: Generated type, minimal logic.

### `create_response.go`
- **Purpose**: Response payload for network create operations.
- **Important symbols/config**: `CreateResponse.ID`, `CreateResponse.Warning`.
- **Dependencies**: None.
- **Integration role**: Returned by network create API; consumed by CLI/clients.
- **Risks**: `Warning` is singular string, not array; consumers should not assume structured warnings.
- **Study notes**: Generated, contract-only.

### `disconnect_request.go`
- **Purpose**: Request payload for disconnecting a container from a network.
- **Important symbols/config**: `Container` (required), `Force` (disconnect behavior).
- **Dependencies**: None.
- **Integration role**: Used by Engine API network disconnect endpoint.
- **Risks**: `Force=true` can hide state coordination issues if used broadly.
- **Study notes**: Generated request schema.

### `endpoint.go`
- **Purpose**: Core endpoint/network-attachment data structures and deep-copy helpers.
- **Important symbols/config**:
  - `EndpointSettings`: IPAM config, aliases, links, `DriverOpts`, gateway priority, runtime addresses/MAC, `DNSNames`.
  - `EndpointIPAMConfig`: `IPv4Address`, `IPv6Address`, `LinkLocalIPs`.
  - `Copy()` methods perform deep copies of slices/maps and nested config.
- **Dependencies**: `net/netip`, `maps`, `slices`, package `HardwareAddr`.
- **Integration role**: Central type for container network endpoint configuration in create/connect flows and inspect-style data handling.
- **Risks**:
  - Mixed “config vs operational” fields in one struct can cause accidental round-tripping of runtime values.
  - JSON tags use `omitzero` for `netip` fields; behavior depends on modern encoding support.
- **Study notes**: One of few non-generated files; key behavior is copy semantics.

### `endpoint_resource.go`
- **Purpose**: Inspect-time container endpoint resource view within a network.
- **Important symbols/config**: `Name`, `EndpointID`, `MacAddress`, `IPv4Address`/`IPv6Address` as `netip.Prefix`.
- **Dependencies**: `net/netip`, `HardwareAddr`.
- **Integration role**: Value type in `Inspect.Containers`.
- **Risks**: Prefix format expected (`ip/prefix`), not plain IP.
- **Study notes**: Generated, read-model type.

### `hwaddr.go`
- **Purpose**: Wrapper around `net.HardwareAddr` adding text marshal/unmarshal support.
- **Important symbols/config**:
  - `type HardwareAddr net.HardwareAddr`
  - Implements `encoding.TextMarshaler`, `encoding.TextUnmarshaler`, `fmt.Stringer`.
  - Empty input unmarshals to `nil`.
- **Dependencies**: `encoding`, `fmt`, `net`.
- **Integration role**: Used across network API structs for MAC address JSON/text compatibility.
- **Risks**: Empty string and nil are conflated at unmarshal boundary; caller should distinguish if needed upstream.
- **Study notes**: Compatibility shim (references Go issue in comment).

### `inspect.go`
- **Purpose**: Full response body for network inspect.
- **Important symbols/config**: Embeds `Network`; adds `Containers`, optional `Services`, optional `Status`.
- **Dependencies**: `EndpointResource`, `ServiceInfo`, `Status`.
- **Integration role**: Primary detailed network read endpoint model.
- **Risks**: `Services` only for swarm-scope; clients must handle omitted fields.
- **Study notes**: Generated composite model.

### `ipam.go`
- **Purpose**: Defines network IP address management config models.
- **Important symbols/config**:
  - `IPAM{Driver, Options, Config}`
  - `IPAMConfig{Subnet, IPRange, Gateway, AuxAddress}`
  - `SubnetStatuses` type alias map from subnet prefix to status.
- **Dependencies**: `net/netip`.
- **Integration role**: Embedded in `Network` and `CreateRequest`.
- **Risks**: Zero-value `netip` fields plus `omitzero` tags can affect serialization expectations.
- **Study notes**: Foundational type used widely by status and config structs.

### `ipam_status.go`
- **Purpose**: Runtime IPAM status model.
- **Important symbols/config**: `IPAMStatus.Subnets SubnetStatuses`.
- **Dependencies**: `SubnetStatuses` alias and `SubnetStatus`.
- **Integration role**: Nested inside `Status` for inspect/runtime reporting.
- **Risks**: Optional map (`omitempty`) may be absent vs empty; consumers should treat both.
- **Study notes**: Generated status wrapper.

### `network.go`
- **Purpose**: Canonical network object model exposed by API.
- **Important symbols/config**: Identity (`Name`, `ID`, `Created`), scope/driver flags (`Scope`, `Driver`, `EnableIPv4/6`, `Internal`, `Attachable`, `Ingress`, `ConfigOnly`), config (`IPAM`, `ConfigFrom`, `Options`, `Labels`), swarm peers (`Peers`).
- **Dependencies**: `time.Time` alias, local types (`IPAM`, `ConfigReference`, `PeerInfo`).
- **Integration role**: Base type embedded in list/inspect responses and used as general API DTO.
- **Risks**: Large mixed-purpose struct; optional fields vary by driver/scope, so robust nil/empty handling is required.
- **Study notes**: Generated API surface; central schema for network metadata.

### `network_types.go`
- **Purpose**: Hand-written convenience constants and request/report wrappers for network operations.
- **Important symbols/config**:
  - Constants: `NetworkDefault`, `NetworkHost`, `NetworkNone`, `NetworkBridge`, `NetworkNat`.
  - `CreateRequest`: network creation inputs, including pointer booleans for tri-state omission.
  - `NetworkingConfig.EndpointsConfig` map for per-network endpoint settings.
  - `PruneReport.NetworksDeleted`.
- **Dependencies**: `IPAM`, `ConfigReference`, `EndpointSettings`.
- **Integration role**: Client/server request wiring and common network-mode identifiers.
- **Risks**:
  - Pointer booleans (`EnableIPv4/6`) require care to distinguish unset vs false.
  - Comments note semantics not enforced in struct itself (e.g., `ConfigFrom` requires config-only source).
- **Study notes**: Practical API request models; not swagger-generated.

### `peer_info.go`
- **Purpose**: Represents a swarm overlay peer node.
- **Important symbols/config**: `PeerInfo{Name, IP}`.
- **Dependencies**: `net/netip`.
- **Integration role**: `Network.Peers` population for overlay networks.
- **Risks**: Field presence is network-type dependent; avoid assuming peers on local/bridge networks.
- **Study notes**: Generated swarm-specific submodel.

### `port.go`
- **Purpose**: Strongly typed parsing/formatting and range handling for ports/protocols.
- **Important symbols/config**:
  - `IPProtocol` constants: `TCP`, `UDP`, `SCTP`.
  - `Port` and `PortRange` opaque structs with validation via constructors/parsers.
  - Parsers: `ParsePort`, `ParsePortRange`, panic helpers (`Must*`), builders (`PortFrom`, `PortRangeFrom`).
  - Encoding support: `MarshalText`/`UnmarshalText`, append helpers.
  - Iteration: `PortRange.All()` yields per-port sequence.
  - Uses `unique.Handle[IPProtocol]` and `protoZero` sentinel for zero/invalid distinction.
- **Dependencies**: `errors`, `fmt`, `iter`, `net/netip`, `strconv`, `strings`, `unique`.
- **Integration role**: Core utility types for port mapping structures (`PortSet`, `PortMap`, `PortBinding`) in container/network config surfaces.
- **Risks**:
  - Protocol normalization accepts any lowercased string (not strictly limited to known constants).
  - Zero value is intentionally invalid; callers must check `IsValid()`/`IsZero()` before string use.
  - `All()` includes zero ports intentionally (ephemeral host port semantics), which can surprise consumers.
- **Study notes**: High-value behavior file; not generated and contains nuanced API semantics.

### `service_info.go`
- **Purpose**: Swarm service networking info in inspect responses.
- **Important symbols/config**: `VIP`, published `Ports`, `LocalLBIndex`, backend `Tasks`.
- **Dependencies**: `net/netip`, `Task`.
- **Integration role**: Value type for `Inspect.Services`.
- **Risks**: Field naming is API-driven (`VIP`, `LocalLBIndex`); not normalized for ergonomics.
- **Study notes**: Generated swarm-focused model.

### `status.go`
- **Purpose**: Runtime network status wrapper.
- **Important symbols/config**: `Status.IPAM IPAMStatus`.
- **Dependencies**: `IPAMStatus`.
- **Integration role**: Optional `Inspect.Status` payload.
- **Risks**: Optional presence; clients must handle nil `Status`.
- **Study notes**: Generated container for status subtree.

### `subnet_status.go`
- **Purpose**: Per-subnet allocation counters for runtime IPAM reporting.
- **Important symbols/config**: `IPsInUse`, `DynamicIPsAvailable` (both `uint64`, saturating semantics documented).
- **Dependencies**: None.
- **Integration role**: Values in `IPAMStatus.Subnets`.
- **Risks**: Saturation semantics mean values may cap at `2^64-1`; not exact infinite precision.
- **Study notes**: Generated metric model.

### `summary.go`
- **Purpose**: Network list item response model.
- **Important symbols/config**: `Summary` embeds `Network`.
- **Dependencies**: `Network`.
- **Integration role**: Lightweight list endpoint schema (same fields via embedding).
- **Risks**: Despite “summary” name, embedding may expose full `Network` shape depending on serialization behavior upstream.
- **Study notes**: Generated alias-style wrapper.

### `task.go`
- **Purpose**: Backend task info for swarm service networking.
- **Important symbols/config**: `Task{Name, EndpointID, EndpointIP, Info}`.
- **Dependencies**: `net/netip`.
- **Integration role**: Included in `ServiceInfo.Tasks` in network inspect data.
- **Risks**: `Info` is free-form map; key schema is not enforced here.
- **Study notes**: Generated swarm task model.

