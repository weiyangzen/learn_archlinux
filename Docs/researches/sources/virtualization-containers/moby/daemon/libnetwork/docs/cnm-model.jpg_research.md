# Research: sources/virtualization-containers/moby/daemon/libnetwork/docs/cnm-model.jpg

Source group: `group-032520-e567f11d84cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/bridge.md`
- **Purpose:** Minimal overview of libnetwork’s built-in bridge driver.
- **Important symbols/config:** `docker0` bridge; per-endpoint `veth pair`; daemon flag-based configuration.
- **Dependencies:** Linux bridge + `iptables`; Docker daemon network mode handling.
- **Integration role:** Documents the default `bridge` network path only (not general user-defined network behavior).
- **Risks:** Extremely terse; easy to overgeneralize its “default bridge only” statement to all bridge scenarios.
- **Study notes:** Read together with `design.md` (CNM model) and `network.md` (packet flow/iptables behavior).

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/cnm-model.jpg`
- **Purpose:** Visual CNM diagram referenced by `design.md`.
- **Important symbols/config:** Not text-readable in this dump; binary JPEG with embedded metadata.
- **Dependencies:** Serves as documentation artifact for CNM concepts (`Sandbox`, `Endpoint`, `Network`).
- **Integration role:** Anchors conceptual architecture in `design.md`.
- **Risks:** In this source view, image content is not inspectable; only metadata is visible (e.g., creator `julien`, timestamp around `2015-04-30`).
- **Study notes:** Open as an image directly when possible; use `design.md` text as authoritative fallback.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/design.md`
- **Purpose:** Core libnetwork architecture doc defining CNM objects, lifecycles, and driver contracts.
- **Important symbols/config:** `NetworkController`, `Driver`, `Network`, `Endpoint`, `Sandbox`; `Options` vs `Labels`; lifecycle APIs (`NewNetwork`, `CreateEndpoint`, `Join`, `Leave`, `Delete`); driver API mapping (`driver.CreateNetwork`, etc.).
- **Dependencies:** Driver implementations (`bridge`, `overlay`, `null`, `remote`), Linux sandbox implementation (`namespace_linux.go`, `configure_linux.go`), netlink, plugin mechanism.
- **Integration role:** Canonical high-level contract tying Docker Engine to libnetwork and driver/IPAM interactions.
- **Risks:** Some parts are explicitly WIP/legacy-era assumptions; behavior may differ in modern Engine paths.
- **Study notes:** Treat as conceptual source of truth; verify exact runtime behavior in code for join/leave/IP retention semantics.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/ipam.md`
- **Purpose:** Defines remote/built-in IPAM contract, request flow, and JSON RPC payloads.
- **Important symbols/config:** `NetworkOptionIpam(...)`; `IpamConf` fields (`PreferredPool`, `SubPool`, `Gateway`, `AuxAddresses`); RPCs (`GetDefaultAddressSpaces`, `RequestPool`, `RequestAddress`, `Release*`, `GetCapabilities`); capabilities (`RequiresMACAddress`, `RequiresRequestReplay`).
- **Dependencies:** CNM lifecycle, remote plugin transport, address-space semantics, driver-network scope.
- **Integration role:** Governs how network creation/deletion and endpoint create/delete allocate and release addresses.
- **Risks:** Driver implementers can easily break idempotency/reference counting (`RequestPool`), or mishandle replay/restart behavior.
- **Study notes:** Focus on lifecycle ordering and mandatory vs optional request fields; these are failure hotspots.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/legacy.md`
- **Purpose:** Short historical summary of pre-libnetwork Docker v1.6 networking design.
- **Important symbols/config:** `--link`, `--expose`, bridge + NAT/port mapping, Engine-to-libcontainer network setup split.
- **Dependencies:** References old Moby docs and older runtime architecture.
- **Integration role:** Historical context for why CNM/libnetwork abstractions were introduced.
- **Risks:** Not a current behavior spec; architectural details are legacy.
- **Study notes:** Use for evolution context only, not implementation decisions.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/macvlan.md`
- **Purpose:** Operator-facing deep guide for `macvlan` driver modes and practical deployment.
- **Important symbols/config:** `-d macvlan`, `-o parent=...`, `-o macvlan_mode=bridge`, VLAN subinterfaces (`eth0.50`), `--subnet`, `--gateway`, `--ip-range`, `--aux-address`, dual-stack `--ipv6`.
- **Dependencies:** Linux macvlan + kernel support, upstream L2/L3 network design, optional 802.1Q trunking.
- **Integration role:** Maps physical network/VLAN operational patterns into Docker/libnetwork config.
- **Risks:** Strong environmental assumptions (promiscuous mode, external router hairpin, host<->container reachability limits in macvlan).
- **Study notes:** Distinguish bridge-mode local L2 behavior from routed inter-subnet behavior; validate parent-link lifecycle expectations.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/network.md`
- **Purpose:** Explains bridge and swarm/overlay traffic flow with namespace/iptables/ipvs path descriptions.
- **Important symbols/config:** `docker0`, `docker_gwbridge`, `ingress_sbox`, `br0`, VXLAN, iptables chains (`DOCKER`, `DOCKER-INGRESS`, NAT/FILTER/MANGLE), IPVS marks/policies.
- **Dependencies:** Linux namespaces, bridge, iptables, ipvs, VXLAN, swarm ingress model.
- **Integration role:** End-to-end packet processing narrative across host/container/ingress namespaces.
- **Risks:** Contains wording/formatting errors and possible inaccuracies; should not be treated as exact rule dump.
- **Study notes:** Use as mental model, then confirm with live `iptables-save`, `ip netns`, `ipvsadm`, and current code paths.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/networkdb.md`
- **Purpose:** Describes NetworkDB’s gossip-based runtime state layer and convergence model.
- **Important symbols/config:** SWIM/memberlist; cluster-wide state vs per-network table state; events (`NodeEventTypeJoin/Leave`, `NetworkEventTypeJoin/Leave`); push-pull sync vs network bulk-sync.
- **Dependencies:** memberlist library, overlay/service-discovery consumers, swarm bootstrap addresses.
- **Integration role:** Runtime dissemination backbone for distributed libnetwork state outside persistent raft config.
- **Risks:** Eventual consistency and stale-event handling can produce temporary divergence; failure/rejoin paths are subtle.
- **Study notes:** Internalize the two separate sync planes (cluster-wide vs network-local tables); this is key for debugging drift.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/remote.md`
- **Purpose:** Remote network driver protocol and registration/integration contract.
- **Important symbols/config:** `/Plugin.Activate`; `/NetworkDriver.*` RPC endpoints; capability fields (`Scope`, `ConnectivityScope`, `GwAllocChecker`); JSON `Err` contract; `Join` response (`InterfaceName`, `Gateway`, `StaticRoutes`).
- **Dependencies:** Docker plugin framework (`plugins.Client`), libnetwork `driverapi`, optional discovery notifications.
- **Integration role:** Adapter layer enabling out-of-process/custom-language network drivers to behave like built-ins.
- **Risks:** Strict handshake/capability semantics; malformed/missing endpoint behavior can cause rollback or hidden partial failures.
- **Study notes:** Pay attention to non-empty `Interface` request/response rules in `CreateEndpoint`; it is an easy compliance trap.

## `sources/virtualization-containers/moby/daemon/libnetwork/docs/vagrant.md`
- **Purpose:** Legacy hands-on lab guide for testing overlay networking with a 3-VM Vagrant setup.
- **Important symbols/config:** VM roles (`consul-server`, `net-1`, `net-2`), old Docker commands (`docker service ls`, `--publish-service`), overlay network examples, namespace inspection via `/var/run/docker/netns`.
- **Dependencies:** Vagrant/VirtualBox versions, Ubuntu images, Consul-based discovery era assumptions.
- **Integration role:** Demonstrates practical multi-host overlay behavior and inspection workflow.
- **Risks:** Highly time-bound (old Docker/Swarm semantics); commands may not work unchanged on modern Docker.
- **Study notes:** Useful for conceptual observability steps (`ip netns`, VXLAN link inspection), but modernize command/API usage before execution.

