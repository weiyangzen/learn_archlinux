# Research: sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/network/disconnect_request.go

Source group: `group-037349-987552bc648a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/moby/moby/api/types/network/config_reference.go`
- Purpose: Defines `ConfigReference`, pointing a new network at a config-only source network.
- Important symbols/config: `Network string` JSON key `Network`; comments require an existing config-only **name** (not ID).
- Dependencies: None beyond package `network`.
- Integration role: Embedded in `Network.ConfigFrom` and `CreateRequest.ConfigFrom`.
- Risks: Server-side validation is required; type itself cannot enforce “name only” or existence.
- Study notes: Swagger-generated model; edits should happen in source API spec, not this file.

### `.../connect_request.go`
- Purpose: Request payload for connecting a container to a network.
- Important symbols/config: `Container` (required), optional `EndpointConfig *EndpointSettings`.
- Dependencies: Depends on local `EndpointSettings` type.
- Integration role: Used by Engine API network-connect endpoint.
- Risks: Nil `EndpointConfig` means defaults; caller must provide valid container ID/name.
- Study notes: Generated API shape; useful for client/server contract mapping.

### `.../create_response.go`
- Purpose: Response payload for network creation.
- Important symbols/config: `ID` (JSON `Id`), `Warning`.
- Dependencies: None.
- Integration role: Return type for network create operation.
- Risks: `Warning` is singular string; consumers expecting list semantics may miss multiple warnings.
- Study notes: Generated type, effectively DTO-only.

### `.../disconnect_request.go`
- Purpose: Request payload for disconnecting container from network.
- Important symbols/config: `Container` (required), `Force bool`.
- Dependencies: None.
- Integration role: Used by network-disconnect API.
- Risks: Force disconnect can mask coordination issues if overused.
- Study notes: Minimal request object; behavior lives in daemon, not here.

### `.../endpoint.go`
- Purpose: Core endpoint/network attachment model plus copy helpers.
- Important symbols/config: `EndpointSettings`, `EndpointIPAMConfig`; deep-copy via `Copy()`; gateway selection field `GwPriority`; DNS-related `Aliases`/`DNSNames`; address fields using `netip`.
- Dependencies: `maps`, `slices`, `net/netip`; local `HardwareAddr`.
- Integration role: Shared between create/connect flows and inspect-style data handling.
- Risks: `DriverOpts` and other maps/slices are mutable; safe cloning depends on callers using `Copy()`. `GwPriority` tie-break depends on external network-name ordering logic.
- Study notes: Non-generated and behaviorful; one of the key files for semantic understanding.

### `.../endpoint_resource.go`
- Purpose: Runtime endpoint resource snapshot for attached containers.
- Important symbols/config: `Name`, `EndpointID`, `MacAddress`, `IPv4Address/IPv6Address` as `netip.Prefix`.
- Dependencies: `net/netip`, local `HardwareAddr`.
- Integration role: Value type used in `Inspect.Containers` map.
- Risks: Prefix-based address fields include mask; consumers must not treat as plain IP strings.
- Study notes: Generated inspect payload model.

### `.../hwaddr.go`
- Purpose: Wrapper around `net.HardwareAddr` with text marshal/unmarshal support.
- Important symbols/config: `type HardwareAddr net.HardwareAddr`; implements `encoding.TextMarshaler`, `encoding.TextUnmarshaler`, `fmt.Stringer`.
- Dependencies: `encoding`, `fmt`, `net`.
- Integration role: Used across endpoint/network structs for stable JSON/text behavior.
- Risks: Empty input to `UnmarshalText` sets nil address; downstream code must tolerate nil/empty MAC.
- Study notes: Small but important compatibility shim (comment references Go issue 29678).

### `.../inspect.go`
- Purpose: Full network inspect response model.
- Important symbols/config: Embeds `Network`; adds `Containers map[string]EndpointResource`, optional `Services`, optional `Status`.
- Dependencies: Local `Network`, `EndpointResource`, `ServiceInfo`, `Status`.
- Integration role: Primary response type for `GET network/{id}` style calls.
- Risks: Optional fields omitted by scope/type; clients must handle missing `Services`/`Status`.
- Study notes: Generated composition type; inspect semantics span several other structs.

### `.../ipam.go`
- Purpose: IPAM configuration models for network creation/inspection.
- Important symbols/config: `IPAM` (`Driver`, `Options`, `Config []IPAMConfig`), `IPAMConfig` (`Subnet`, `IPRange`, `Gateway`, `AuxAddress`), alias `SubnetStatuses`.
- Dependencies: `net/netip`.
- Integration role: Embedded in `Network`, `CreateRequest`, `Status`.
- Risks: `omitzero` tags rely on modern encoder behavior; tooling mismatch can affect output.
- Study notes: Foundational config schema reused broadly.

### `.../ipam_status.go`
- Purpose: Runtime IPAM usage summary.
- Important symbols/config: `IPAMStatus.Subnets SubnetStatuses`.
- Dependencies: Local alias/type from `ipam.go` and `subnet_status.go`.
- Integration role: Nested under `Status.IPAM`.
- Risks: Map key type is `netip.Prefix`; serialization/deserialization correctness depends on encoder support.
- Study notes: Generated status wrapper, low logic.

### `.../network.go`
- Purpose: Canonical network object model for API responses.
- Important symbols/config: identity (`Name`, `ID`, `Created`), topology (`Scope`, `Driver`, `EnableIPv4/6`), behavior flags (`Internal`, `Attachable`, `Ingress`, `ConfigOnly`), config maps (`Options`, `Labels`), relationships (`IPAM`, `ConfigFrom`, `Peers`).
- Dependencies: `time` alias, plus local types (`IPAM`, `ConfigReference`, `PeerInfo`).
- Integration role: Embedded by `Inspect` and `Summary`; central schema for network APIs.
- Risks: Many optional/driver-specific semantics are not encoded in type system; correctness depends on daemon-side validation and scope rules.
- Study notes: Core generated model to understand field-level API contract.

### `.../network_types.go`
- Purpose: Handwritten constants and request/helper types around networks.
- Important symbols/config: predefined network names (`default`, `host`, `none`, `bridge`, `nat`); `CreateRequest`; `NetworkingConfig`; `PruneReport`.
- Dependencies: Local `IPAM`, `ConfigReference`, `EndpointSettings`.
- Integration role: Client-side request composition and container networking config wiring.
- Risks: `EnableIPv4/EnableIPv6` pointers encode tri-state (unset vs false vs true); mishandling pointers changes API behavior.
- Study notes: Not generated; important for request semantics and defaults.

### `.../peer_info.go`
- Purpose: Overlay network peer descriptor.
- Important symbols/config: `PeerInfo{Name, IP}`.
- Dependencies: `net/netip`.
- Integration role: Used by `Network.Peers` for swarm overlay visibility.
- Risks: Present only for overlay/swarm contexts; consumers must not assume availability.
- Study notes: Generated simple model.

### `.../port.go`
- Purpose: Rich typed port and port-range parsing/formatting model.
- Important symbols/config: `IPProtocol` constants (`tcp`,`udp`,`sctp`); `Port`, `PortRange`; parsers (`ParsePort`, `ParsePortRange`), constructors (`PortFrom`, `PortRangeFrom`), text marshal/unmarshal, iterators (`All`), collection aliases (`PortSet`, `PortMap`), `PortBinding`.
- Dependencies: `errors`, `fmt`, `iter`, `net/netip`, `strconv`, `strings`, `unique`.
- Integration role: Used for container port exposure/bind mapping with normalized protocol handling and map-key stability.
- Risks: Protocol normalization lowercases but does not whitelist values, so unknown protocols can still parse; zero values are intentionally meaningful in some contexts (ephemeral host port mapping), easy to misuse if callers equate zero with invalid everywhere.
- Study notes: High-value logic file; read closely for zero-value and iteration semantics.

### `.../service_info.go`
- Purpose: Service-level networking info (mostly swarm).
- Important symbols/config: `VIP`, `Ports []string`, `LocalLBIndex`, `Tasks []Task`.
- Dependencies: `net/netip`, local `Task`.
- Integration role: Appears in `Inspect.Services`.
- Risks: `Ports` are raw strings (not typed `Port`), so format validation may vary by producer.
- Study notes: Generated model with limited local logic.

### `.../status.go`
- Purpose: Wrapper for runtime network status.
- Important symbols/config: `Status{IPAM IPAMStatus}`.
- Dependencies: Local `IPAMStatus`.
- Integration role: Optional field in inspect response.
- Risks: Only exposes current limited status domain; clients may over-assume completeness.
- Study notes: Generated thin envelope type.

### `.../subnet_status.go`
- Purpose: Per-subnet utilization counters.
- Important symbols/config: `IPsInUse`, `DynamicIPsAvailable` as `uint64` with saturation semantics.
- Dependencies: None.
- Integration role: Values inside `IPAMStatus.Subnets`.
- Risks: Saturation at `2^64-1` means counters can cap; consumers should not assume exactness at extreme scale.
- Study notes: Generated metrics model.

### `.../summary.go`
- Purpose: Network list item model.
- Important symbols/config: `Summary` embeds `Network`.
- Dependencies: Local `Network`.
- Integration role: Returned by list networks endpoints.
- Risks: Embedding implies full network fields may appear; clients should still treat list payload as potentially subset/simplified depending on API behavior.
- Study notes: Generated alias-like wrapper.

### `.../task.go`
- Purpose: Backend task record for service networking.
- Important symbols/config: `Name`, `EndpointID`, `EndpointIP`, `Info map[string]string`.
- Dependencies: `net/netip`.
- Integration role: Nested in `ServiceInfo.Tasks`.
- Risks: `Info` is free-form key/value data; schema may vary by backend/driver.
- Study notes: Generated leaf model used in swarm service inspect contexts.

