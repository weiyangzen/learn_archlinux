# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ip_forwarding_test.go

Source group: `group-032526-c1a0a61376e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/bridge_linux.go`
- **Purpose:** Core Linux bridge driver implementation: driver registration, network/endpoint lifecycle, bridge setup orchestration, firewall integration, and external connectivity programming.
- **Important symbols/config:** `Configuration`, `networkConfiguration`, `bridgeNetwork`, `bridgeEndpoint`, `driver`; gateway modes (`nat`, `nat-unprotected`, `routed`, `isolated`); `ValidateFixedCIDRV6`; `CreateNetwork/CreateEndpoint/Join/Leave/ProgramExternalConnectivity`.
- **Dependencies:** `netlink`/`netns` + `nlwrap`; firewaller abstractions (`iptabler`/`nftabler`); `iptables`; `drvregistry.PortMappers`; datastore; OpenTelemetry tracing.
- **Integration role:** Central coordinator between IPAM input, bridge interface setup, firewall policy, and per-endpoint port/link behavior; also handles firewalld reload reconciliation.
- **Risks:** Complex lock choreography (`driver.mu`, `configNetwork`, `bridgeNetwork` mutex) can regress into deadlocks/races if lock order changes; many rollback paths rely on deferred cleanup; `createVeth` degrades to host-netns creation on namespace-handle failure (operationally forgiving but can hide container-netns issues).
- **Study notes:** Track control flow from `CreateNetwork -> createNetwork -> bridgeSetup.apply`; then endpoint flow `CreateEndpoint -> Join -> ProgramExternalConnectivity`; compare behavior when proxy enabled vs disabled and routed vs NAT gw mode.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/bridge_linux_test.go`
- **Purpose:** High-coverage integration/unit tests for bridge driver behavior across config parsing, creation semantics, endpoint lifecycle, veth placement, linking, and IPv6 validation.
- **Important symbols/config:** test doubles (`testInterface`, `testEndpoint`, `stubPortMapper`), `useStubFirewaller`, helpers for IPv4/IPv6 IPAM data.
- **Dependencies:** real netns/netlink test context (`netnsutils.SetupTestOSContext`), `defaultipam`, `storeutils`, gotest `assert/cmp`.
- **Integration role:** Regression safety net for persistent formats, network conflict handling, default gateway behavior, and firewaller wiring.
- **Risks/gaps:** Heavy reliance on kernel/netns environment can make failures environment-sensitive; broad happy-path coverage, but malformed type-assertion inputs from external callers are less emphasized.
- **Study notes:** Good entrypoints for expected behavior: `TestCreateFullOptionsLabels`, `TestCreateVeth`, `TestLinkContainers`, `TestValidateFixedCIDRV6`, `TestSetupIP6TablesWithHostIPv4`.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/bridge_store.go`
- **Purpose:** Persistence and restore logic for networks/endpoints plus JSON serialization compatibility layers.
- **Important symbols/config:** datastore keys (`bridgePrefix`, `bridge-endpoint`), `initStore/populateNetworks/populateEndpoints`, custom `MarshalJSON/UnmarshalJSON`, `restorePortAllocations`.
- **Dependencies:** `datastore.KVObject`, firewaller (including nft cleanup handoff), OTel baggage/trace.
- **Integration role:** Enables daemon restart/live-restore continuity by rebuilding network objects, endpoint firewall state, and host port allocations.
- **Risks:** `map[string]any` type assertions in unmarshal can panic on corrupted/unexpected stored values; endpoint unmarshal logs decode issues and may zero fields; TODO notes ambiguity on nil/invalid handling.
- **Study notes:** Backward compatibility details are important: `"HostIP"` key aliasing and `HostPortEnd = HostPort` normalization for restored operational mappings.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/errors.go`
- **Purpose:** Driver-specific typed errors and errdefs classification.
- **Important symbols/config:** `errInvalidGateway`, `invalidNetworkIDError`, `invalidEndpointIDError`, `endpointNotFoundError`.
- **Dependencies:** `errdefs` typing conventions.
- **Integration role:** Ensures callers receive semantic error categories (`NotFound`, `InvalidParameter`) for API-level behavior.
- **Risks:** Minimal; primarily consistency risk if future errors bypass these types.
- **Study notes:** Check where each custom error is used in `bridge_linux.go` for expected API contracts.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/interface_linux.go`
- **Purpose:** Bridge interface model and low-level interface/address operations, especially IPv6 address reconciliation.
- **Important symbols/config:** `bridgeInterface`, `newInterface`, `addresses`, `programIPv6Addresses`, `DefaultBridgeName`.
- **Dependencies:** `netlink`, `nlwrap`, `netiputil`, `errdefs`.
- **Integration role:** Used during network creation/setup to discover/create bridge and maintain intended L3 state.
- **Risks:** IPv6 reconciliation removes “unexpected” addresses; logic is careful around link-local/multicast but still sensitive to unconventional host addressing.
- **Study notes:** `AddrReplace` prefix-length caveat is explicitly documented; behavior prioritizes traffic continuity over cosmetic prefix updates.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/interface_linux_test.go`
- **Purpose:** Tests bridge interface defaults, address listing behavior, and IPv6 reconciliation edge cases.
- **Important symbols/config:** `prepTestBridge`, `TestProgramIPv6Addresses`.
- **Dependencies:** netns setup + real netlink operations.
- **Integration role:** Validates non-destructive IPv6 behavior (preserving LL/multicast as intended).
- **Risks/gaps:** Environment-coupled tests; mostly functional, not concurrency-focused.
- **Study notes:** `TestProgramIPv6Addresses` is key for understanding address retention/removal rules.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/labels.go`
- **Purpose:** Canonical bridge-driver option label constants.
- **Important symbols/config:** `BridgeName`, `EnableIPMasquerade`, gateway-mode labels, `EnableICC`, `InhibitIPv4`, `DefaultBindingIP`, `TrustedHostInterfaces`.
- **Dependencies:** None beyond consumers in option parsing.
- **Integration role:** Contract surface between network-create options and driver parsing.
- **Risks:** String compatibility is critical; accidental label change is a breaking API/config issue.
- **Study notes:** Cross-reference with `networkConfiguration.fromLabels` for parse semantics.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/network_linux_test.go`
- **Purpose:** Network-level lifecycle tests around endpoint creation/join/delete and MTU/gateway inheritance.
- **Important symbols/config:** `TestLinkCreate`, `TestLinkCreateNoEnableIPv6`, `TestLinkDelete`.
- **Dependencies:** driver + netns/netlink test context.
- **Integration role:** Verifies user-visible behavior from `CreateNetwork` through endpoint operations.
- **Risks/gaps:** Focused on direct workflows; less emphasis on failure-rollback internals.
- **Study notes:** Good sanity checks for endpoint ID validation and duplicate endpoint handling.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/port_mapping_linux.go`
- **Purpose:** Port publication engine: normalize requests, choose mapper (`nat`/`routed`), reserve ports, install firewall rules, start/stop proxies, and cleanup.
- **Important symbols/config:** `addPortMappings`, `mapPorts`, `sortAndNormPBs`, `configurePortBindingIPv4/IPv6`, `releasePorts`, `collectFirewallPorts`.
- **Dependencies:** `drvregistry.PortMappers`, `portallocator`, `portmapper`, `firewallerNetwork`.
- **Integration role:** Implements bridge external connectivity semantics and gateway-mode-specific behavior.
- **Risks:** High complexity in dual-stack + routed/NAT + proxy combinations; many partial-failure rollback paths; silent skips for unsupported mappings can confuse operators if logs are missed.
- **Study notes:** Track `portBindingMode` transitions with `ProgramExternalConnectivity` and `trimPortBindings`.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/port_mapping_linux_test.go`
- **Purpose:** Exhaustive matrix tests for port-mapping normalization/allocation/proxy/firewall behavior.
- **Important symbols/config:** large `TestAddPortMappings` table, mocked `startProxy`, mock RootlessKit port-driver client.
- **Dependencies:** stub firewaller, nat/routed mappers, port allocator, log capture.
- **Integration role:** Primary guard against regressions in mapping semantics across IPv4/IPv6, host IP defaults, routed mode, and rootless behavior.
- **Risks/gaps:** Very comprehensive but complex; failures can be hard to triage due to dense expectation matrix.
- **Study notes:** Use testcase names as behavior spec; they encode most edge conditions better than inline docs.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup.go`
- **Purpose:** Generic setup pipeline (`queueStep` + `apply`) for bridge network initialization.
- **Important symbols/config:** `bridgeSetup`, `setupStep`, `stepFn`, tracing per-step.
- **Dependencies:** OpenTelemetry status recording.
- **Integration role:** Gives deterministic ordered setup with fail-fast semantics.
- **Risks:** No built-in rollback here; callers must handle cleanup externally (done in `createNetwork`).
- **Study notes:** Step ordering in `createNetwork` is the real behavior definition.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_bridgenetfiltering.go`
- **Purpose:** Enables bridge netfilter sysctls when forwarding requires bridge path filtering.
- **Important symbols/config:** `setupIPv4BridgeNetFiltering`, `setupIPv6BridgeNetFiltering`, `enableBridgeNetFiltering`, `DOCKER_IGNORE_BR_NETFILTER_ERROR`.
- **Dependencies:** `/proc/sys/*`, `modprobe` helper for `br_netfilter`.
- **Integration role:** Required for ICC restrictions and no-proxy DNAT correctness on bridge traffic.
- **Risks:** Kernel/module/sysctl variability across environments; optional ignore env can trade correctness for startup continuity.
- **Study notes:** Containerized daemon special-case ignores missing kernel params when running inside container.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_device_linux.go`
- **Purpose:** Create/initialize bridge device, apply MTU, set default sysctls, and bring link up.
- **Important symbols/config:** `setupDevice`, `setupMTU`, `setupDefaultSysctl`, `setupDeviceUp`.
- **Dependencies:** `netlink`, `/proc/sys/net/ipv6/conf/<bridge>/accept_ra`.
- **Integration role:** First concrete host-side device provisioning stage for bridge networks.
- **Risks:** `DefaultBridge` + non-default name forbidden path may surprise callers; sysctl write failures are mostly warnings (best-effort).
- **Study notes:** Bridge MAC is randomized at creation; `setupDeviceUp` refreshes link object post-up.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_device_linux_test.go`
- **Purpose:** Tests bridge creation/up state, naming restrictions, MTU boundaries, and MAC randomness.
- **Important symbols/config:** `TestSetupNewNonDefaultBridge`, `TestMTUBiggerThan64K`.
- **Dependencies:** netns + netlink.
- **Integration role:** Protects device-level setup constraints expected by network creation.
- **Risks/gaps:** Kernel-version behavior around MTU can vary; tests document expected modern behavior.
- **Study notes:** Explicitly references kernel bridge MTU limits/commits.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ip_forwarding.go`
- **Purpose:** Checks/enables IP forwarding sysctls and optionally sets firewall forward-drop policy.
- **Important symbols/config:** `checkIPv4Forwarding`, `checkIPv6Forwarding`, `setupIPv4Forwarding`, `setupIPv6Forwarding`, `configureIPForwarding`.
- **Dependencies:** `/proc/sys/net/ipv4/ip_forward`, `/proc/sys/net/ipv6/conf/{default,all}/forwarding`, firewaller interface `FilterForwardDrop`.
- **Integration role:** Enforces prerequisite host routing posture for bridge networking and NAT/filter behavior.
- **Risks:** Writes host-global sysctls; rollback attempts on failure but may partially apply if later cleanup fails.
- **Study notes:** Behavior differs depending on firewaller capability (`filterForwardDropper`) vs simple check-only path.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ip_forwarding_test.go`
- **Purpose:** Verifies forwarding setup/check functions and forward-drop trigger behavior.
- **Important symbols/config:** `ffDropper` test stub, `setForwarding`.
- **Dependencies:** netns test context and writable sysctl files.
- **Integration role:** Confirms both enable and validation paths for IPv4/IPv6 forwarding.
- **Risks/gaps:** Environment-dependent due to sysctl writes.
- **Study notes:** Useful to confirm expected error messages surfaced to users when forwarding disabled.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ipv4_linux.go`
- **Purpose:** Configures bridge IPv4 address/gateway and loopback routing for hairpin/no-proxy cases.
- **Important symbols/config:** `setupBridgeIPv4`, `setupGatewayIPv4`, `setupLoopbackAddressesRouting`, `selectIPv4Address`.
- **Dependencies:** `netlink`, `/proc/sys/net/ipv4/conf/<bridge>/route_localnet`.
- **Integration role:** Ensures bridge has intended IPv4 L3 identity and default gateway semantics.
- **Risks:** Comment notes panic risk elsewhere if `bridgeIPv4` unset; address replacement can remove unexpected current address.
- **Study notes:** `InhibitIPv4` and `gwModeIPv4.isolated()` materially change whether address assignment/gateway occurs.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ipv4_linux_test.go`
- **Purpose:** Tests IPv4 address assignment and gateway validation/application.
- **Important symbols/config:** `TestSetupBridgeIPv4Fixed`, `TestSetupGatewayIPv4`.
- **Dependencies:** netns + netlink.
- **Integration role:** Basic correctness guard for IPv4 setup steps used during network create.
- **Risks/gaps:** Limited negative-path coverage beyond gateway subnet mismatch elsewhere.
- **Study notes:** Complements `Validate()` tests in `bridge_linux_test.go`.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ipv6_linux.go`
- **Purpose:** Enables/disables bridge IPv6 per mode and sets bridge/gateway IPv6 addresses.
- **Important symbols/config:** `linkLocalPrefix`, `setupBridgeIPv6`, `setupGatewayIPv6`; isolated mode disables IPv6 on interface.
- **Dependencies:** `/proc/sys/net/ipv6/conf/<bridge>/disable_ipv6`, `programIPv6Addresses`.
- **Integration role:** IPv6 counterpart to IPv4 setup with special handling for isolated networks.
- **Risks:** sysctl writes and address reconciliation can be host-kernel sensitive.
- **Study notes:** Gateway storage still occurs independently from interface disabling logic for isolated mode.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_ipv6_linux_test.go`
- **Purpose:** Tests IPv6 enablement, bridge address assignment, and gateway setup.
- **Important symbols/config:** `TestSetupIPv6`, `TestSetupGatewayIPv6`.
- **Dependencies:** netns/netlink and procfs sysctl visibility.
- **Integration role:** Verifies key IPv6 setup primitives used in network initialization.
- **Risks/gaps:** Does not deeply cover isolated mode behavior here.
- **Study notes:** Pair with `interface_linux_test.go` for richer IPv6 address reconciliation cases.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_verify_linux.go`
- **Purpose:** Verifies/reconciles existing bridge IPv4 state and checks bridge interface existence/type.
- **Important symbols/config:** `setupVerifyAndReconcileIPv4`, `bridgeInterfaceExists`.
- **Dependencies:** `netlink` via `ns.NlHandle`.
- **Integration role:** Protects against mismatched pre-existing bridge configuration when reusing interfaces.
- **Risks:** `bridgeInterfaceExists` detects not-found via string match (`"Link not found"`), which is brittle to upstream error text changes.
- **Study notes:** Verification is IP-only (not full subnet semantics) for existing bridge compatibility.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/setup_verify_linux_test.go`
- **Purpose:** Tests IPv4 verification success/mismatch/missing-address scenarios.
- **Important symbols/config:** `TestSetupVerify`, `TestSetupVerifyBad`, `TestSetupVerifyMissing`.
- **Dependencies:** netns/netlink.
- **Integration role:** Confirms pre-existing interface verification behavior used in create flow.
- **Risks/gaps:** Does not test bridge-type mismatch path in `bridgeInterfaceExists`.
- **Study notes:** Helpful for understanding failure messages during startup against preconfigured bridges.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/wsl2_linux.go`
- **Purpose:** Heuristic detection of WSL2 mirrored networking mode to adjust firewaller behavior.
- **Important symbols/config:** `wslinfoPath`, `isRunningUnderWSL2MirroredMode`.
- **Dependencies:** checks `loopback0` via netlink and executable presence/perm on `wslinfo`.
- **Integration role:** Feeds `newFirewaller` config (`WSL2Mirrored`) during driver initialization.
- **Risks:** Heuristic may false-positive/false-negative; intentionally avoids executing `wslinfo` for safety.
- **Study notes:** Detection is low-cost and conservative; behavior comment explains risk tradeoff.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/wsl2_linux_test.go`
- **Purpose:** Tests WSL2 mirrored detection combinations (loopback0 presence + executable perms).
- **Important symbols/config:** `simulateWSL2MirroredMode`, temp override of `wslinfoPath`.
- **Dependencies:** netns setup, netlink dummy device creation, filesystem perms.
- **Integration role:** Regression guard for platform-specific detection heuristic.
- **Risks/gaps:** Simulates only local heuristic conditions, not real WSL runtime behavior.
- **Study notes:** Shows exact criteria for “mirrored=true”: `loopback0` exists and `wslinfoPath` points to executable regular file.

