# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_setup_test.go

Source group: `group-032537-b9cdcfcb8fb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `macvlan.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan.go)
- Purpose: Defines core driver/network/endpoint structs, driver constants, and registration entrypoint for the Linux macvlan libnetwork driver.
- Important symbols/configuration: `NetworkType="macvlan"`, mode constants (`bridge`, `private`, `vepa`, `passthru`), `parentOpt`, `driverModeOpt`; mutex-protected `driver.networks` and `network.endpoints`.
- Dependencies: `driverapi` registration/capabilities, `datastore.Store` persistence handle, libnetwork `scope` for capability scopes.
- Integration role: `Register()` initializes in-memory state, restores persisted state via `initStore()`, and registers driver capabilities (`DataScope: Local`, `ConnectivityScope: Global`).
- Risks: `EndpointOperInfo` is stubbed (always empty), so no operational metadata exposure; correctness depends on lock discipline across other files.
- Study notes: Start here to map object model and lifecycle anchors (`Register`, `Type`, `IsBuiltIn`).

## `macvlan_endpoint.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_endpoint.go)
- Purpose: Endpoint create/delete lifecycle logic.
- Important symbols/configuration: `CreateEndpoint`, `DeleteEndpoint`; endpoint fields (`addr`, `addrv6`, `mac`, `srcName`) persisted with `storeUpdate/storeDelete`.
- Dependencies: `driverapi.InterfaceInfo` for IP/MAC assignment, `netutils.GenerateRandomMAC`, `ns.NlHandle` netlink ops, `netlabel`/`types` for unsupported port map/expose options warnings.
- Integration role: Bridges IPAM-provided interface metadata into driver endpoint state; cleans link and store on delete.
- Risks: Port mapping/expose are only warned, not hard-failed; delete path tolerates link/store cleanup failures (logs only), so stale artifacts are possible.
- Study notes: Note validation flow (`validateID` + `getNetwork`) and that endpoint persistence happens before `addEndpoint`.

## `macvlan_joinleave.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_joinleave.go)
- Purpose: Sandbox attach logic (`Join`) and subnet/gateway resolution; `Leave` is no-op.
- Important symbols/configuration: `Join`, `getSubnetForIP`, `jinfo.SetGateway`, `ForceGw4/ForceGw6`, `DisableGatewayService`, interface rename via `SetNames(vethName, "eth", ...)`.
- Dependencies: OTel tracing, netlink interface name generation (`netutils.GenerateIfaceName`), macvlan link creation (`createMacVlan`), `netlabel.GetIfname`.
- Integration role: Materializes per-endpoint macvlan link and programs gateway behavior from network IPAM subnets unless network is internal.
- Risks: Explicit TODO says `ep.srcName` mutation should be under lock; `getSubnetForIP` returns `nil` on CIDR parse failure for any entry; `Leave` does nothing (cleanup deferred to delete paths).
- Study notes: Gateway behavior is nuanced: empty GW triggers `ForceGw*` (preserves legacy external-connectivity semantics).

## `macvlan_network.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_network.go)
- Purpose: Network create/delete, option parsing, IPAM processing, and parent-link ownership rules.
- Important symbols/configuration: `CreateNetwork`, `DeleteNetwork`, `createNetwork`, `parseNetworkOptions`, `GetSkipGwAlloc` (returns true/true), `CreatedSlaveLink`, passthru exclusivity checks.
- Dependencies: `driverapi.IPAMData`, `netlabel` flags (`EnableIPv4/IPv6`, `Internal`, `GenericData`), link helpers (`createDummyLink`, `createVlanLink`, delete variants), `errdefs/types` errors.
- Integration role: Converts Docker network options + IPAM data into persisted `configuration`, provisions/reuses parent interfaces, and tears down managed links when last user disappears.
- Risks: Type assertions on option flags (`v.(bool)`) assume correct type; `DeleteNetwork` iterates `n.endpoints` without network lock; partial cleanup failures are logged and continue.
- Study notes: Key policy: no parent implies internal network + auto dummy parent; passthru mode forbids parent sharing with other networks.

## `macvlan_setup.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_setup.go)
- Purpose: Low-level netlink setup/teardown helpers for macvlan, VLAN subinterfaces, and dummy parent links.
- Important symbols/configuration: `createMacVlan`, `setMacVlanMode`, `createVlanLink`, `parseVlan`, `createDummyLink`, `getDummyName` (`dm-` + 12-char net ID).
- Dependencies: `vishvananda/netlink`, libnetwork `ns.NlHandle`, string/int parsing.
- Integration role: Encapsulates host interface mutations used by join/create/delete flows.
- Risks: Requires host-side netlink permissions and expected interface state; VLAN parsing strictly enforces `name.vlan_id`; interface creation conflicts can fail runtime attach.
- Study notes: `parentExists` is the core guard used broadly across create/delete/parse paths.

## `macvlan_setup_test.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_setup_test.go)
- Purpose: Unit tests for interface validation, VLAN parsing, and mode mapping.
- Important symbols/configuration: `TestValidateLink`, `TestValidateSubLink`, `TestSetMacVlanMode`.
- Dependencies: `testing`, `netlink` constants.
- Integration role: Validates helper invariants used by runtime setup code.
- Risks: Tests assume presence of `lo`; no deep netlink mutation tests (mostly parser/mapping behavior).
- Study notes: Good quick reference for accepted/rejected mode and parent/VLAN naming inputs.

## `macvlan_state.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_state.go)
- Purpose: In-memory state accessors/mutators for networks and endpoints plus ID validation.
- Important symbols/configuration: `driver.mu`, `network.mu`, `getNetwork`, `getNetworks`, `endpoint`, `validateID`.
- Dependencies: `types` error helpers, containerd logging.
- Integration role: Central concurrency boundary for driver state used by create/join/delete/store restore paths.
- Risks: Mixed accessor styles (`network()` logs and returns nil vs `getNetwork()` returns typed errors) can create inconsistent caller behavior.
- Study notes: Lock granularity is per-driver map and per-network endpoint map; read/write paths elsewhere should align with these helpers.

## `macvlan_store.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_store.go)
- Purpose: Persistent datastore integration and JSON serialization for `configuration` and `endpoint`.
- Important symbols/configuration: datastore prefixes (`macvlan/network`, `macvlan/endpoint`), `initStore`, `populateNetworks`, `populateEndpoints`, KVObject interface methods.
- Dependencies: `datastore.Store`, custom JSON marshal/unmarshal, `types.ParseCIDR`, `net.ParseMAC`.
- Integration role: Restores driver state on startup and keeps network/endpoint objects synchronized to persistent storage.
- Risks: `UnmarshalJSON` uses direct type assertions from `map[string]any` (can panic on schema drift/corruption); stale endpoint cleanup is best-effort.
- Study notes: Endpoint restore depends on network already restored; missing network causes endpoint deletion from store.

## `macvlan_test.go` (sources/virtualization-containers/moby/daemon/libnetwork/drivers/macvlan/macvlan_test.go)
- Purpose: Driver registration/type smoke tests using a fake `Registerer`.
- Important symbols/configuration: `driverTester`, `TestMacvlanRegister`, `TestMacvlanNilConfig`, `TestMacvlanType`.
- Dependencies: `driverapi`, temp datastore helper `storeutils.NewTempStore`.
- Integration role: Confirms driver wires correctly into libnetwork registration and exposes expected type.
- Risks: Coverage is narrow (registration/type only), does not exercise network/endpoint/join logic.
- Study notes: Useful for understanding registration contract (`RegisterDriver` expected, `RegisterNetworkAllocator` not expected).

