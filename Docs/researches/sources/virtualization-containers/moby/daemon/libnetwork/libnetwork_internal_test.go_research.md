# Research: sources/virtualization-containers/moby/daemon/libnetwork/libnetwork_internal_test.go

Source group: `group-032504-6be8e8f4a0e8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/.dockerignore`
- **Purpose:** Defines minimal Docker build context for this subdir.
- **Important symbols/config:** Excludes `.git`, `.dockerignore`, `Dockerfile`, `bin`, `tags`.
- **Dependencies:** Docker build context behavior.
- **Integration role:** Prevents shipping local build artifacts and VCS metadata into image context.
- **Risks:** Missing needed files in context if Dockerfile later depends on excluded paths.
- **Study notes:** Compare with root-level build workflows to confirm this submodule is ever built standalone.

### `sources/virtualization-containers/moby/daemon/libnetwork/.gitignore`
- **Purpose:** Ignores generated binaries, Go build/test artifacts, temp dirs, coverage files, IDE files.
- **Important symbols/config:** `bin/`, `_test`, `_obj`, `*.test`, `*.prof`, `*.coverprofile`, `integration-tmp/`.
- **Dependencies:** Go toolchain output conventions, local dev tooling.
- **Integration role:** Keeps libnetwork tree clean across local/test runs.
- **Risks:** Overbroad patterns can hide accidentally committed artifacts or real files.
- **Study notes:** Several legacy entries (`cmd/dnet/dnet`, `test/networkDb/*`) hint historical tooling.

### `sources/virtualization-containers/moby/daemon/libnetwork/agent.go`
- **Purpose:** Core swarm/libnetwork gossip agent logic: cluster join/leave, key rotation, service endpoint gossip, table watches.
- **Important symbols/config:** `nwAgent`, `subsysGossip`, `subsysIPSec`, `keyringSize=3`, `libnetworkEPTable`, `handleKeyChange`, `agentInit/agentJoin/agentClose`, `handleEpTableEvent`, `endpointEvent.EquivalentTo`.
- **Dependencies:** `networkdb`, `discoverapi`, `driverapi`, `cluster.Provider`, protobuf `EndpointRecord`, `iterutil`, `events`.
- **Integration role:** Bridges controller/network/endpoint lifecycle with distributed state and driver notifications.
- **Risks:** Concurrency and race-sensitive paths (sandbox/service locks), key-order assumptions (`getKeys` swap TODO), subtle event equivalence semantics.
- **Study notes:** `handleEpTableEvent` + `EquivalentTo` is the critical reconciliation path for remote service/container name resolution.

### `sources/virtualization-containers/moby/daemon/libnetwork/agent.pb.go`
- **Purpose:** Generated Go bindings for `agent.proto` messages/enums.
- **Important symbols/config:** `EndpointRecord`, `PortConfig`, `PortConfig_Protocol` enum, marshal/unmarshal/size methods.
- **Dependencies:** `github.com/gogo/protobuf/proto`.
- **Integration role:** Wire format for endpoint/service gossip payloads in `networkdb`.
- **Risks:** Manual edits will be overwritten; generator/runtime version mismatch can break compatibility.
- **Study notes:** Field numbers and names here define on-wire compatibility constraints.

### `sources/virtualization-containers/moby/daemon/libnetwork/agent.proto`
- **Purpose:** Source schema for gossip payloads about service endpoints and ingress ports.
- **Important symbols/config:** `EndpointRecord` fields (name/service IDs/VIP/endpoint IP/aliases/disabled flag), `PortConfig` and `Protocol` enum; gogo options enable custom marshaling/stringers.
- **Dependencies:** gogo protobuf extensions.
- **Integration role:** Contract between nodes/drivers for service-discovery updates.
- **Risks:** Schema changes require careful backward compatibility and regen of `agent.pb.go`.
- **Study notes:** `service_disabled` is semantically important for non-destructive disable vs full delete paths.

### `sources/virtualization-containers/moby/daemon/libnetwork/agent_test.go`
- **Purpose:** Validates endpoint event equivalence and service-binding actions from endpoint table watch events.
- **Important symbols/config:** `TestEndpointEvent_EquivalentTo`, `TestHandleEPTableEvent`, `mockServiceBinder`.
- **Dependencies:** `networkdb.WatchEvent`, protobuf marshal helpers, `gotest.tools`.
- **Integration role:** Locks in reconciliation behavior for insert/update/delete/replace across service vs container records.
- **Risks:** Matrix is extensive but string-based expected actions may miss payload detail regressions.
- **Study notes:** Good executable spec for `handleEpTableEvent` state machine.

### `sources/virtualization-containers/moby/daemon/libnetwork/controller.go`
- **Purpose:** Main libnetwork controller lifecycle: init, driver/IPAM/plugin registration, network/sandbox CRUD, swarm agent orchestration.
- **Important symbols/config:** `Controller` struct caches/maps/channels, `New`, `SetClusterProvider`, `SetKeys`, `clusterAgentInit`, `NewNetwork`, `joinCluster`.
- **Dependencies:** datastore, driver/ipam registries, cluster provider, plugins, diagnostics, OTel.
- **Integration role:** Central coordinator for all network objects and platform setup.
- **Risks:** High concurrency complexity (multiple maps/locks + store hydration), rollback/defer chains in `NewNetwork`, mixed legacy behavior for downgrade compatibility.
- **Study notes:** Read `NewNetwork` and `clusterAgentInit` together to understand local-vs-swarm branching and failure recovery.

### `sources/virtualization-containers/moby/daemon/libnetwork/controller_linux.go`
- **Purpose:** Linux-specific controller pieces: firewall info reporting and OSL sandbox setup.
- **Important symbols/config:** `FirewallBackend`, `enabledIptablesVersions`, `getDefaultOSLSandbox`, `setupOSLSandbox`.
- **Dependencies:** nftables/iptables helpers, OSL namespace.
- **Integration role:** Supplies Linux runtime behavior hidden behind platform split.
- **Risks:** Dual `ApplyOSTweaks` call may be intentional compatibility behavior; failure handling resets `sync.Once`.
- **Study notes:** Track interplay with `firewall_linux.go` for complete Linux firewall lifecycle.

### `sources/virtualization-containers/moby/daemon/libnetwork/controller_others.go`
- **Purpose:** Non-Linux stubs for firewall and OSL setup.
- **Important symbols/config:** no-op `FirewallBackend`, `enabledIptablesVersions`, `setupOSLSandbox`.
- **Dependencies:** build tags `!linux`.
- **Integration role:** Keeps cross-platform build surface stable.
- **Risks:** Divergence if Linux expectations leak into shared code.
- **Study notes:** Verify callers tolerate nil/empty returns.

### `sources/virtualization-containers/moby/daemon/libnetwork/default_gateway.go`
- **Purpose:** Default gateway endpoint orchestration (`docker_gwbridge`/platform equivalent) for sandboxes lacking external route/gateway.
- **Important symbols/config:** `setupDefaultGW`, `clearDefaultGW`, `needDefaultGW`, `defaultGwNetwork`, `getGatewayEndpoint`, `procGwNetwork` serialization chan.
- **Dependencies:** controller network lookup/create, endpoint join/leave, netlabel options.
- **Integration role:** Fallback connectivity layer when driver/network does not provide gateway.
- **Risks:** Edge-case races around sandbox endpoint changes; route/gateway detection correctness directly affects connectivity.
- **Study notes:** `needDefaultGW` + `getGatewayEndpoint` govern when gw bridge is injected or removed.

### `sources/virtualization-containers/moby/daemon/libnetwork/default_gateway_freebsd.go`
- **Purpose:** FreeBSD platform constants and explicit non-implementation for gateway network creation.
- **Important symbols/config:** `libnGWNetwork = "docker_gwbridge"`, `createGWNetwork` returns `NotImplemented`.
- **Dependencies:** `types.NotImplementedErrorf`.
- **Integration role:** Compiles platform path while signaling unsupported feature.
- **Risks:** Callers must handle unsupported default-gateway path gracefully.
- **Study notes:** `getPlatformOption` is nil; no special endpoint opts on FreeBSD.

### `sources/virtualization-containers/moby/daemon/libnetwork/default_gateway_linux.go`
- **Purpose:** Linux implementation for creating `docker_gwbridge` via bridge driver.
- **Important symbols/config:** `createGWNetwork` calls `NewNetwork` with driver opts: bridge name, `EnableICC=false`, `EnableIPMasquerade=true`, IPv4 on/IPv6 off.
- **Dependencies:** bridge driver constants, OTel baggage.
- **Integration role:** Realizes fallback egress network for Linux sandboxes.
- **Risks:** Creation failures cascade into container connectivity issues.
- **Study notes:** Uses tracing baggage trigger key for observability.

### `sources/virtualization-containers/moby/daemon/libnetwork/default_gateway_windows.go`
- **Purpose:** Windows-specific gateway behavior: uses `nat` as GW network name and endpoint generic options.
- **Important symbols/config:** `libnGWNetwork = "nat"`, `getPlatformOption` sets `DisableICC` and `DisableDNS`.
- **Dependencies:** windows driver options package.
- **Integration role:** Supplies Windows-specific endpoint options even though gateway network creation is not implemented.
- **Risks:** `createGWNetwork` NotImplemented means behavior depends on existing NAT setup.
- **Study notes:** DriverInfo path on Windows adds GW-related info separately.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers_linux.go`
- **Purpose:** Registers built-in Linux network drivers and port mappers.
- **Important symbols/config:** `registerNetworkDrivers` for bridge/host/ipvlan/macvlan/null/overlay; `registerPortMappers` registers `nat` and `routed`, with rootless `rlkclient`.
- **Dependencies:** driver packages, config, store, portmapper registry.
- **Integration role:** Boot-time wiring of available networking backends.
- **Risks:** Registration order/partial failure blocks controller startup.
- **Study notes:** Rootless-specific port driver client is created only when `cfg.Rootless`.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers_unsupported.go`
- **Purpose:** Build-tag fallback for non-linux/non-windows with empty driver registration.
- **Important symbols/config:** `//go:build !linux && !windows`, no-op `registerNetworkDrivers`.
- **Dependencies:** platform build selection.
- **Integration role:** Prevents unsupported platforms from failing compile.
- **Risks:** Signature appears mismatched vs other files (watch for compile constraints/context in full repo).
- **Study notes:** Confirm this file is in sync with current function prototypes.

### `sources/virtualization-containers/moby/daemon/libnetwork/drivers_windows.go`
- **Purpose:** Registers Windows drivers and no-op port mapper registration.
- **Important symbols/config:** Registers `null` and windows `overlay`, then `windows.RegisterBuiltinLocalDrivers`.
- **Dependencies:** windows driver packages, store.
- **Integration role:** Windows boot-time network backend setup.
- **Risks:** Missing/failed registration reduces supported network modes.
- **Study notes:** Unlike Linux, portmapper registration intentionally returns nil.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint.go`
- **Purpose:** Endpoint lifecycle and behavior: create/join/leave/delete, address allocation, external connectivity programming, service/DNS record updates.
- **Important symbols/config:** `Endpoint` struct fields, `ByNetworkType`, `EndpointOption` family, `sbJoin/sbLeave`, `updateExternalConnectivity`, `assignAddressVersion`, `cleanupLocalEndpoints`.
- **Dependencies:** controller/network store, drivers (`Join/Leave`, `ExtConner`), IPAM, resolver/service-cluster paths.
- **Integration role:** Primary link object between network and sandbox, and key transition point for runtime network state.
- **Risks:** Heavy rollback/defer logic + concurrency around sandbox/gateway changes; JSON unmarshal sections intentionally ignore errors in legacy paths.
- **Study notes:** Gateway reselection and default-GW injection/removal are concentrated in `sbLeave` and `updateExternalConnectivity`.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_cnt.go`
- **Purpose:** Deprecated persisted endpoint count object retained for downgrade compatibility.
- **Important symbols/config:** `endpointCnt`, `epCntKeyPrefix`, `TODO remove in v30`.
- **Dependencies:** datastore `KVObject`.
- **Integration role:** Store placeholder to keep older daemon versions from failing reads.
- **Risks:** Count is no longer maintained; relying on it functionally would be incorrect.
- **Study notes:** Only compatibility scaffolding, not active endpoint accounting.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_info.go`
- **Purpose:** Endpoint info abstractions plus endpoint interface/join-info serialization and mutators.
- **Important symbols/config:** `EndpointInfo` interface, `EndpointInterface`, `endpointJoinInfo`, `SetMacAddress/SetIPAddress`, `hasGatewayOrDefaultRoute`, `DisableGatewayService`.
- **Dependencies:** `netiputil`, `types.StaticRoute`, driver interfaces.
- **Integration role:** Driver-facing and API-facing representation of endpoint network properties.
- **Risks:** Some JSON unmarshalling paths assume type presence; deep-copy semantics mixed (`slices.Clone` of pointer slices).
- **Study notes:** `hasGatewayOrDefaultRoute` is key for gateway selection logic across static/default routes.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_info_unix.go`
- **Purpose:** Unix `DriverInfo` implementation: hydrate endpoint/network, call driver `EndpointOperInfo`.
- **Important symbols/config:** `DriverInfo()` with store re-fetch.
- **Dependencies:** network driver lookup.
- **Integration role:** Operational introspection path used by higher layers.
- **Risks:** Fails if store hydration/driver resolution fails.
- **Study notes:** Straight pass-through; behavior mostly driver-defined.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_info_windows.go`
- **Purpose:** Windows `DriverInfo` adds GW endpoint driver info under `GW_INFO`.
- **Important symbols/config:** merges current endpoint oper info with optional gateway endpoint info.
- **Dependencies:** sandbox GW endpoint lookup + driver info calls.
- **Integration role:** Windows-specific richer diagnostics/introspection.
- **Risks:** Recursive GW info retrieval complexity; nil map handling branches.
- **Study notes:** Returns GW info alone if endpoint info is nil.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_store.go`
- **Purpose:** Thread-safe endpoint persistence/cache helpers.
- **Important symbols/config:** `storeEndpoint`, `deleteStoredEndpoint`, `cacheEndpoint`, `findEndpoints`, `filterEndpointByNetworkId`.
- **Dependencies:** controller store methods, in-memory map cache.
- **Integration role:** Shared persistence boundary for endpoint lifecycle operations.
- **Risks:** Returned endpoint pointers are shared objects (not copies), requiring caller-side synchronization discipline.
- **Study notes:** Comment warns explicitly about unsafe use of cached objects.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_store_test.go`
- **Purpose:** Tests endpoint store/cache insert-delete-find behavior.
- **Important symbols/config:** `TestEndpointStore`.
- **Dependencies:** real controller with temp data dir.
- **Integration role:** Guards basic cache/store coherence.
- **Risks:** Does not stress concurrency or stale object replacement races.
- **Study notes:** Confirms found endpoints are original pointers, not deep copies.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_test.go`
- **Purpose:** Tests endpoint sorting by network type priority.
- **Important symbols/config:** `TestSortByNetworkType`, `ByNetworkType`.
- **Dependencies:** stdlib `sort`.
- **Integration role:** Preserves DNS/service resolution ordering assumptions in swarm multi-network attachments.
- **Risks:** Order within same class depends on sort stability/input order expectations.
- **Study notes:** Expected order enforces dynamic > ingress > local.

### `sources/virtualization-containers/moby/daemon/libnetwork/endpoint_unix_test.go`
- **Purpose:** Validates `/etc/hosts` entries after endpoint join and sandbox cleanup on Unix.
- **Important symbols/config:** `TestHostsEntries`.
- **Dependencies:** network namespace test helpers, default IPAM.
- **Integration role:** Ensures endpoint join populates host mappings correctly.
- **Risks:** Environment-sensitive (netns, filesystem timing).
- **Study notes:** Confirms dual-stack host entry formatting and sandbox teardown completeness.

### `sources/virtualization-containers/moby/daemon/libnetwork/error.go`
- **Purpose:** Defines core libnetwork typed errors for not-found/conflict/forbidden/maskable behaviors.
- **Important symbols/config:** `ErrNoSuchNetwork`, `NetworkNameError`, `ActiveEndpointsError`, `ActiveContainerError`, `ManagerRedirectError`.
- **Dependencies:** containerd-style error-interface mapping via marker methods.
- **Integration role:** Enables upper layers to classify responses semantically.
- **Risks:** Message strings are generic; callers should rely on type/traits not text.
- **Study notes:** `ManagerRedirectError` marked maskable to support swarm redirect flow.

### `sources/virtualization-containers/moby/daemon/libnetwork/errors_test.go`
- **Purpose:** Verifies error types satisfy expected interfaces/category checks.
- **Important symbols/config:** `TestErrorInterfaces`.
- **Dependencies:** `cerrdefs` predicates, `types.MaskableError`.
- **Integration role:** Prevents regressions in error classification contracts.
- **Risks:** Small surface; not all custom errors validated.
- **Study notes:** Good quick map of which errors should be NotFound/Forbidden/Maskable.

### `sources/virtualization-containers/moby/daemon/libnetwork/firewall_linux.go`
- **Purpose:** Linux firewall backend selection/setup and firewalld reload handling.
- **Important symbols/config:** `userChain=DOCKER-USER`, `selectFirewallBackend`, `setupUserChains`, `setupUserChain`, `handleFirewalldReload`, `handleFirewallReloadService`.
- **Dependencies:** `iptables`, optional `nftables`, service binding state.
- **Integration role:** Ensures persistent user hook chain and restores ingress programming after firewall reload.
- **Risks:** Reload race with service lifecycle; nftables mode skips DOCKER-USER behavior by design.
- **Study notes:** DOCKER-USER chain is intentionally preserved and not daemon-owned for policy contents.

### `sources/virtualization-containers/moby/daemon/libnetwork/firewall_linux_test.go`
- **Purpose:** Tests DOCKER-USER setup behavior under iptables enabled/disabled and appended FORWARD rules.
- **Important symbols/config:** `TestUserChain`, `versionLt`, golden file comparisons.
- **Dependencies:** real `iptables`/`ip6tables`, netns test context, golden fixtures.
- **Integration role:** Regression coverage for chain creation/jump ordering and compatibility quirks.
- **Risks:** Highly environment-dependent; nftables and iptables version differences handled explicitly.
- **Study notes:** Includes nuanced handling for pre-1.8.10 `iptables-nft` error text.

### `sources/virtualization-containers/moby/daemon/libnetwork/firewall_others.go`
- **Purpose:** Non-Linux stubs for firewall selection/setup.
- **Important symbols/config:** no-op `selectFirewallBackend`, `setupPlatformFirewall`.
- **Dependencies:** build tag `!linux`.
- **Integration role:** Keeps platform-neutral controller init path simple.
- **Risks:** If shared code expects Linux side effects, non-Linux behavior may differ silently.
- **Study notes:** All firewall state management is Linux-only in this package.

### `sources/virtualization-containers/moby/daemon/libnetwork/libnetwork_internal_test.go`
- **Purpose:** Broad internal behavior tests: marshalling, IPAM aux addresses, svc records, SRV resolution, VIP reuse, rollback on bad driver failures.
- **Important symbols/config:** `TestNetworkMarshalling`, `TestEndpointMarshalling`, `TestAuxAddresses`, `TestUpdateSvcRecord`, `TestSRVServiceQuery`, `TestServiceVIPReuse`, `TestIpamReleaseOnNetDriverFailures`.
- **Dependencies:** test env/network namespace setup, default IPAM, custom bad driver.
- **Integration role:** Safety net across serialization compatibility and lifecycle rollback correctness.
- **Risks:** Large integration-style tests can be brittle and OS-specific.
- **Study notes:** `badDriver` tests are key evidence for rollback guarantees in `NewNetwork`/endpoint create paths.

