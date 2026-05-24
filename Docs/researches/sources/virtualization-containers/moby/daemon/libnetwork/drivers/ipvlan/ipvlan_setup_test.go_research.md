# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_setup_test.go

Source group: `group-032536-18f344736853`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan.go`

- **Purpose**: Defines core driver/entity structs (`driver`, `network`, `endpoint`), driver constants/options, and registration entrypoint for the Linux ipvlan libnetwork driver.
- **Important symbols/config**:
  - `NetworkType = "ipvlan"` and option keys: `parent`, `ipvlan_mode`, `ipvlan_flag`.
  - Mode constants: `l2` (default), `l3`, `l3s`; flag constants: `bridge` (default), `private`, `vepa`.
  - `Register(...)` sets capabilities: `DataScope: Local`, `ConnectivityScope: Global`.
- **Dependencies**: `datastore` (persistent state), `driverapi` (driver interface), `scope` (capability scopes), `net`, `sync`.
- **Integration role**: Entry wiring point used by libnetwork to load this driver and restore cache via `initStore`.
- **Risks**:
  - Core maps (`driver.networks`, `network.endpoints`) rely on external lock discipline across package.
  - `EndpointOperInfo` returns empty map; consumers expecting operational metadata get none.
- **Study notes**: This file is the architectural anchor; behavior lives in `*_network`, `*_endpoint`, `*_joinleave`, `*_store`, `*_setup`.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_endpoint.go`

- **Purpose**: Handles endpoint lifecycle creation/deletion.
- **Important symbols/config**:
  - `CreateEndpoint(...)` rejects custom MAC assignment.
  - Warn-only handling for unsupported `PortMap` and `ExposedPorts`.
  - Persists endpoints via `storeUpdate`; removes via `storeDelete`.
- **Dependencies**: `driverapi.InterfaceInfo`, `netlabel`, `types` (port binding/exposed types), `ns` (netlink handle), `errdefs`.
- **Integration role**: Bridges IPAM-assigned address info from libnetwork into driver state and persisted KV objects.
- **Risks**:
  - Port mappings/expose are only warned, not hard-failed; user intent may be silently ineffective.
  - `DeleteEndpoint` best-effort deletes link and store entry; failures are logged and operation continues.
- **Study notes**: Endpoint `srcName` cleanup relies on prior successful `Join` assigning interface name.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_joinleave.go`

- **Purpose**: Implements sandbox attach path (`Join`) and route/gateway setup behavior by ipvlan mode.
- **Important symbols/config**:
  - `defaultV4Net`/`defaultV6Net` represent default routes for L3/L3S via connected route.
  - `Join(...)` creates host-side ipvlan interface (`createIPVlan`), binds it to endpoint, sets interface names in sandbox.
  - `getSubnetForIP(...)` matches endpoint CIDR to configured subnet list (requires equal mask length).
- **Dependencies**: `driverapi.JoinInfo`, `netutils.GenerateIfaceName`, `ns`, `netlabel`, `types`, OpenTelemetry tracing.
- **Integration role**: Critical runtime path that materializes netlink interface and injects gateway/static-route behavior into container sandbox.
- **Risks**:
  - Explicit TODO notes `ep.srcName` assignment should be under lock (possible race).
  - `getSubnetForIP` returns `nil` on first subnet parse error, potentially hiding later valid entries.
  - Gateway service disabling happens broadly; route semantics depend heavily on mode/internal flags.
- **Study notes**: L2 uses configured gateway (or `ForceGw4/6` fallback), L3/L3S disables gw service and installs default connected route.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_network.go`

- **Purpose**: Network lifecycle management and option/IPAM parsing.
- **Important symbols/config**:
  - Kernel guard: requires Linux `>= 4.2`.
  - Rejects null pools when IPv4/IPv6 explicitly enabled.
  - `parseNetworkOptions` sets defaults (`l2`, `bridge`), rejects `lo` parent, marks parentless networks internal.
  - `GetSkipGwAlloc` returns `(true, true)` to skip gateway allocation.
- **Dependencies**: `kernel.GetKernelVersion`, `driverapi` IPAM/network interfaces, `netlabel`, `options.Generic`, `ns`, `types`, `errdefs`.
- **Integration role**: Converts docker network create options + IPAM into internal `configuration`, creates parent links if needed, persists state.
- **Risks**:
  - Parent uniqueness check (`config.Parent` across networks) blocks sharing a parent even for distinct networks.
  - Rollback on store failure deletes in-memory network, but link cleanup relies on delete path correctness.
  - In `DeleteNetwork`, endpoint iteration uses map without explicit network lock.
- **Study notes**: `createNetwork` handles both fresh creates and restore-from-store path (`foundExisting` behavior).

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_setup.go`

- **Purpose**: Netlink-level interface operations (create/delete ipvlan, VLAN subinterfaces, dummy links) and option-to-netlink mode/flag translation.
- **Important symbols/config**:
  - Constants: `dummyPrefix "di-"`, `dummyIDLength 12`, kernel minima constants.
  - `setIPVlanMode` / `setIPVlanFlag` map string config to `netlink` enums.
  - `parseVlan("iface.vid")` enforces naming and VID parse; VID range validated in `createVlanLink`.
  - `getDummyName` truncates network ID for generated parent names.
- **Dependencies**: `ns.NlHandle()` netlink wrapper, `vishvananda/netlink`, `strings`, `strconv`.
- **Integration role**: Low-level substrate used by network and join logic to ensure parent and slave links exist and are configured.
- **Risks**:
  - Runtime errors are host-interface-state sensitive; many failures are environmental.
  - Deletion safeguards rely on naming conventions/parent index checks.
  - Error strings indicate possible operator confusion around mixed macvlan/ipvlan parent usage.
- **Study notes**: Parentless networks rely on dummy link creation; VLAN parent syntax must be strict `name.vlan_id`.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_setup_test.go`

- **Purpose**: Unit tests for link validation, VLAN parsing, and mode/flag mapping helpers.
- **Important symbols/config**:
  - `TestValidateLink`, `TestValidateSubLink`, `TestSetIPVlanMode`, `TestSetIPVlanFlag`.
  - Verifies invalid inputs return zero-value enum + error for mode/flag setters.
- **Dependencies**: Go `testing`, `vishvananda/netlink`.
- **Integration role**: Guards helper correctness for setup path; catches regressions in config parsing/enum translation.
- **Risks**:
  - Host-dependent assumptions (`lo` exists) make tests environment-coupled.
  - No tests for `createVlanLink`, `createDummyLink`, or netlink mutation paths.
- **Study notes**: Coverage is narrow and mostly pure-function-level; operational behavior remains under-tested.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_state.go`

- **Purpose**: In-memory state accessors/mutators for networks/endpoints and ID validation.
- **Important symbols/config**:
  - Mutex-protected map helpers: `addNetwork`, `deleteNetwork`, `getNetworks`, `endpoint`, `addEndpoint`, `deleteEndpoint`.
  - `getNetwork` returns typed libnetwork errors (`InvalidParameter`, `NotFound`).
- **Dependencies**: `sync` usage from struct definitions (other file), `types` for standardized errors, `log`.
- **Integration role**: Shared synchronization layer across network/endpoint/join/store operations.
- **Risks**:
  - `network(nid)` logs error for miss but returns `nil`; mixed use with `getNetwork` may create inconsistent error handling paths.
  - Some callers iterate endpoint maps without holding `n.mu`.
- **Study notes**: Prefer tracing call-sites of `network(...)` vs `getNetwork(...)` to understand differing error semantics.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_store.go`

- **Purpose**: Persistent datastore integration for network config and endpoints, including JSON serialization and KVObject implementations.
- **Important symbols/config**:
  - Store key prefixes: `ipvlan/network`, `ipvlan/endpoint`.
  - `configuration` captures parent/mode/flag/internal/subnets and link-creation provenance.
  - `initStore -> populateNetworks -> populateEndpoints` restores runtime state on daemon start.
  - Backward compatibility: missing `IpvlanFlag` defaults to `bridge` during unmarshal.
- **Dependencies**: `datastore`, `types` (CIDR parsing/errors), `net` (MAC parsing), `encoding/json`.
- **Integration role**: Enables driver restart resilience and stale endpoint cleanup when parent network is missing.
- **Risks**:
  - JSON unmarshal uses unchecked type assertions; malformed persisted data can panic.
  - `store == nil` paths only log and continue, reducing durability guarantees silently.
  - `CopyTo` is shallow for slices/pointers (`Ipv4Subnets`, `Ipv6Subnets`), potential aliasing concerns.
- **Study notes**: Restoration path calls `createNetwork` for each stored config, so setup-side constraints apply during daemon recovery too.

---

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/ipvlan/ipvlan_test.go`

- **Purpose**: Basic registration/type tests for driver bootstrap behavior.
- **Important symbols/config**:
  - `driverTester` mock validates `RegisterDriver` parameters.
  - Tests: `TestIpvlanRegister`, `TestIpvlanNilConfig`, `TestIpvlanType`.
- **Dependencies**: `driverapi` interfaces, `storeutils.NewTempStore`.
- **Integration role**: Sanity-checks that driver can register with libnetwork and report `Type()=="ipvlan"`.
- **Risks**:
  - Minimal behavioral coverage; no lifecycle integration tests (create/join/delete) here.
  - `TestIpvlanNilConfig` re-calls `initStore` after `Register` already did it; mostly ensures idempotent no-op with temp store.
- **Study notes**: Useful as smoke tests only; deeper confidence depends on other package/integration tests.

