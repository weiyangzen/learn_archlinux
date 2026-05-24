# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/ov_endpoint_windows.go

Source group: `group-032545-60e5e454ab9c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/joinleave_windows.go`

- **Purpose**
  - Implements endpoint attach/detach hooks for Windows overlay driver (`Join`, `Leave`) and table-watch handling (`EventNotify`) for overlay peer updates.
- **Important symbols / configuration**
  - `Join(...)`: validates IDs, resolves network+endpoint, marshals `overlay.PeerRecord` (`EndpointIP`, `EndpointMAC`, `TunnelEndpointIP`) into `JoinInfo` table entry under `overlay.OverlayPeerTable`.
  - `EventNotify(...)`: reacts only to `overlay.OverlayPeerTable`; decodes old/new peer records; ignores local peers (`TunnelEndpointIP == n.providerAddress`); applies delta via `peerDelete` / `peerAdd`.
  - `DecodeTableEntry(...)`: stub (`"", nil`).
  - `Leave(...)`: currently only ID validation.
  - OTel tracing in `Join` (`libnetwork.drivers.windows_overlay.Join`) with attributes `nid`, `eid`, `sboxKey`.
- **Dependencies**
  - `driverapi.JoinInfo`, `overlay.PeerRecord` + `overlay.UnmarshalPeerRecord`, protobuf marshal, containerd log, OpenTelemetry tracing.
  - Internal driver methods: `network`, `peerAdd`, `peerDelete`, `validateID`.
- **Integration role**
  - Bridges libnetwork gossip/table events to HNS remote endpoint lifecycle by translating peer-table changes into HNS operations through peer DB helpers.
- **Risks**
  - `jinfo.AddTableEntry` error is logged but not returned; join may succeed without peer publication.
  - `Leave` is effectively no-op; relies on other paths for cleanup.
  - `DecodeTableEntry` unimplemented may limit observability/debug tooling.
  - Uses `context.TODO()` in notifications/logging (reduced trace continuity).
- **Study notes**
  - Compare with Linux overlay `Join/Leave` and `DecodeTableEntry` for feature parity.
  - Track who consumes `JoinInfo` failures and whether silent degradation is acceptable.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/ov_endpoint_windows.go`

- **Purpose**
  - Manages overlay endpoint objects on Windows: create/delete endpoint in in-memory map and corresponding HNS endpoint; exposes operational metadata.
- **Important symbols / configuration**
  - `endpoint` struct: `id`, `nid`, `profileID` (HNS endpoint ID), `remote`, `mac`, `addr`, `disablegateway`, `portMapping`.
  - `validateID`: shared guard for network/endpoint identifiers.
  - `CreateEndpoint(...)`:
    - Deletes stale endpoint if same EID exists.
    - Requires interface IP (`ifInfo.Address()`), matches subnet via `n.getSubnetforIP`.
    - Builds `hcsshim.HNSEndpoint` with `VirtualNetwork`, `IPAddress`, `GatewayAddress`, `EnableInternalDNS`, DNS list, optional MAC.
    - Appends PA policy (`Type: "PA"`, network provider address), outbound NAT policy, and port-binding policies.
    - Allocates ports (`windows.AllocatePorts`) with deferred release on error.
    - Sets `ep.disablegateway = true` (consumed by `Join`).
    - Parses returned HNS MAC/policies and stores endpoint.
  - `DeleteEndpoint(...)`: releases ports, removes from map, deletes HNS endpoint.
  - `EndpointOperInfo(...)`: returns `hnsid`, `AllowUnqualifiedDNSQuery`, and copied port mappings (`netlabel.PortMap`).
  - `removeEndpointWithAddress(...)`: stale remote endpoint cleanup by IP, including HNS deletion.
- **Dependencies**
  - HNS via `hcsshim.HNSEndpointRequest`.
  - Windows helper package (`ParseDNSServers`, `ParseEndpointConnectivity`, `AllocatePorts`, `ReleasePorts`, `ConvertPortBindings`, `ParsePortBindingPolicies`).
  - `driverapi.InterfaceInfo`, libnetwork `types.PortBinding`, `netlabel`.
- **Integration role**
  - Core local endpoint lifecycle path called by libnetwork driver API; also provides endpoint bookkeeping needed by peer add/delete and runtime inspection.
- **Risks**
  - Stale endpoint deletion on Create is hard-fail if HNS delete fails.
  - `disablegateway` is hardcoded `true`; behavior coupling to join/gateway logic is implicit.
  - `removeEndpointWithAddress` may delete by IP match only; collisions/stale state handling relies on /32 identity.
- **Study notes**
  - Verify intended semantics of always enabling `OutBoundNAT` and `AllowUnqualifiedDNSQuery`.
  - Inspect `windows` helper package for port allocation persistence and conflict handling.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/ov_network_windows.go`

- **Purpose**
  - Implements overlay network lifecycle on Windows: create/delete network, map subnet+VNI config, and create backing HNS network.
- **Important symbols / configuration**
  - `network` struct: identity (`id`, `name`, `hnsID`), dataplane (`providerAddress`, `interfaceName`, `subnets`), runtime (`endpoints`, port allocator `pa`), plus mutex.
  - `CreateNetwork(...)`:
    - Validates id/info/IPAM.
    - Recreates if network preexists.
    - Parses `netlabel.GenericData` keys:
      - `com.docker.network.windowsshim.networkname`
      - `com.docker.network.windowsshim.interface`
      - `com.docker.network.windowsshim.hnsid`
      - `netlabel.OverlayVxlanIDList` (comma-separated VNIs)
    - Requires VNI per subnet (`len(vnis) >= len(ipV4Data)`).
    - Detects stale networks sharing same VNI and deletes them.
    - Registers table events for `overlay.OverlayPeerTable`.
    - Calls `createHnsNetwork`; stores resulting HNS ID back into generic data.
  - `createHnsNetwork(...)`:
    - Builds HNS subnets with VSID policy (`Type: "VSID", VSID: vni`), gateway, adapter name, `AutomaticDNS: true`.
    - Persists `n.hnsID` and `n.providerAddress` from HNS response.
  - `DeleteNetwork(...)`: deletes HNS network then in-memory map.
  - Helpers: `contains`, `getSubnetforIP`, `getMatchingSubnet`, plus map accessors.
- **Dependencies**
  - HNS network APIs (`HNSNetworkRequest`), libnetwork `driverapi`, overlay constants, `portallocator`, `types` errors.
- **Integration role**
  - Entry point for overlay network provisioning; provides provider address used later in peer records and local/remote peer discrimination.
- **Risks**
  - Global variable `networkMu` and `hostMode` exist but are unused here (possible dead/legacy state).
  - VNI conflict cleanup deletes “stale” networks by VNI match; broad side effects if metadata is inconsistent.
  - `GenericData` strict type assertion to `map[string]string`; malformed options fail hard.
- **Study notes**
  - Check where `initEpoch/initErr/secure` are used; appear unused in this slice.
  - Compare VNI handling with Linux overlay to confirm Windows-specific strictness is intentional.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/overlay_windows.go`

- **Purpose**
  - Driver bootstrap/registration and restore-from-HNS logic for Windows overlay networks.
- **Important symbols / configuration**
  - `NetworkType = "overlay"`.
  - `driver` struct holds `networks` map and mutex; satisfies `driverapi.TableWatcher`.
  - `Register(...)`:
    - Initializes driver, calls `restoreHNSNetworks`, registers capabilities (`DataScope` and `ConnectivityScope` both global).
  - `restoreHNSNetworks(...)`:
    - Lists HNS networks, filters by `Type == overlay`, converts each via `convertToOverlayNetwork`, adds to map.
    - Endpoint restoration intentionally disabled (commented assumption that networks are recreated on daemon restart).
  - `convertToOverlayNetwork(...)`:
    - Maps HNS network to internal `network`.
    - Extracts VSID policy from subnet policies.
    - Parses gateway and CIDR to internal `subnet`.
- **Dependencies**
  - HNS list API, libnetwork `driverapi` and `scope`, JSON policy decoding.
- **Integration role**
  - Establishes persisted control-plane state after daemon restart so other lifecycle methods can operate against existing HNS overlay networks.
- **Risks**
  - `Register` ignores `restoreHNSNetworks` returned error (called without handling), potentially masking restore failures.
  - Not restoring endpoints may leave in-memory state incomplete until network/endpoint recreation.
  - Network `id` is set to `v.Name` during restore, which may differ from expected libnetwork ID semantics.
- **Study notes**
  - Confirm whether ignored restore error is intentional in upstream behavior.
  - Validate implications of `id := v.Name` on cross-component lookups.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers/windows/overlay/peerdb_windows.go`

- **Purpose**
  - Implements remote peer CRUD against HNS for overlay peer updates (`peerAdd`, `peerDelete`).
- **Important symbols / configuration**
  - `peerAdd(...)`:
    - Validates IDs, fetches network.
    - When `updateDb` true, creates remote HNS endpoint (`IsRemoteEndpoint: true`) with PA policy using VTEP IP.
    - Converts peer IP to `/32`, removes any stale endpoint with same address, creates new HNS endpoint, stores local `endpoint` record with returned `profileID`.
  - `peerDelete(...)`:
    - Validates IDs, fetches network and endpoint by EID.
    - When `updateDb` true, deletes HNS endpoint by `profileID`, removes endpoint from map.
- **Dependencies**
  - HNS endpoint API, `types.ParseCIDR`, shared endpoint/network map methods.
- **Integration role**
  - Data-plane sync worker used by `EventNotify` in join/leave file to apply distributed peer-table changes to local HNS VXLAN/FDB representation.
- **Risks**
  - `peerDelete` requires endpoint lookup by EID; if map drift occurs, delete fails even with correct peer IP.
  - `peerAdd`/`peerDelete` return `nil` when network missing, potentially hiding state divergence.
  - Stale cleanup keyed by IP may remove unexpected entry if duplicate/colliding remote state exists.
- **Study notes**
  - Follow call graph from `EventNotify` to understand exact event ordering and EID/IP consistency assumptions.
  - Verify whether HNS supports deterministic endpoint IDs to avoid `profileID` indirection noted by TODO comment.

