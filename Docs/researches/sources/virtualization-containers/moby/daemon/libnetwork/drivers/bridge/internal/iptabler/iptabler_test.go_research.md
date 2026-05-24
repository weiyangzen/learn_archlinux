# Research: sources/virtualization-containers/moby/daemon/libnetwork/drivers/bridge/internal/iptabler/iptabler_test.go

Source group: `group-032528-20ccfa759b28`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cleaner.go`
- **Purpose:** Startup/upgrade cleanup bridge for old daemon-managed iptables state; removes what can be safely identified globally, then returns a deferred cleaner for per-network/per-endpoint/per-port leftovers.
- **Important symbols/config:** `NewCleaner`, `iptablesCleaner`, `DockerForwardChain`, `isolationChain1`, `firewaller.Config{IPv4,IPv6}`.
- **Dependencies:** `firewaller` interfaces, `iptables` helpers (`Exists`, `DeleteJumpRule`, `HasPolicy`), `types.PortBinding`, `network` + `Iptabler` methods.
- **Integration role:** `NewCleaner` gates whether cleanup is needed; `DelNetwork`/`DelEndpoint`/`DelPorts` replay deletion paths by calling normal rule-programming methods with `enable=false`.
- **Risks:** Many delete calls intentionally ignore errors (`_ = ...`), so cleanup can be partial; warning highlights `FORWARD DROP` policy can still drop traffic even after nftables accepts it.
- **Study notes:** This is migration glue across versions (not normal steady-state logic). Track where `FirewallCleaner` is invoked during daemon restore/replay.

## `endpoint.go`
- **Purpose:** Add/remove endpoint-level direct-access filtering rules, mainly in `raw/PREROUTING`.
- **Important symbols/config:** `AddEndpoint`, `DelEndpoint`, `modEndpoint`, `filterDirectAccess`; checks `Internal`, `Unprotected`, `Routed`, `AllowDirectRouting`, `TrustedHostInterfaces`, `rawRulesDisabled`.
- **Dependencies:** `firewaller.NetworkConfigFam`, `iptables.Rule`, helper `appendOrDelChainRule`.
- **Integration role:** Called when container endpoints are attached/detached, complementing per-port rules by blocking direct routing to container IP unless allowed.
- **Risks:** If raw rules are disabled (`DOCKER_INSECURE_NO_IPTABLES_RAW=1`), protection is skipped; behavior depends on interface trust list correctness.
- **Study notes:** Compare with `port.go` legacy direct-access cleanup to understand transition from per-port filtering to per-endpoint filtering.

## `iptabler.go`
- **Purpose:** Top-level iptables backend initialization for bridge firewaller, including chain creation, reload hooks, and legacy rule cleanup.
- **Important symbols/config:** chain constants (`DOCKER`, `DOCKER-FORWARD`, `DOCKER-BRIDGE`, `DOCKER-CT`, `DOCKER-INTERNAL`), `NewIptabler`, `FilterForwardDrop`, `setupIPChains`, `deleteLegacyTopLevelRules`.
- **Dependencies:** `iptables` package (chain/rule management + `OnReloaded`), `modprobe` for `ip6_tables`, `firewaller.Config`.
- **Integration role:** Establishes base chain topology before per-network/per-port programming; registers reload callbacks so firewall reload restores Docker-owned structure.
- **Risks:** IPv6 setup failures are tolerated (daemon continues), so dual-stack expectations can silently degrade; several cleanup paths log/debug rather than fail hard.
- **Study notes:** `setupIPChains` uses deferred rollback heavily; good file to trace failure atomicity and chain dependency ordering.

## `iptabler_test.go`
- **Purpose:** End-to-end behavioral tests (including regression/compatibility) with golden `iptables-save` snapshots.
- **Important symbols/config:** `TestCleanupIptableRules`, `TestIptabler`, `testIptabler`; large boolean matrix over IPv4/IPv6/hairpin/internal/ICC/masq/SNAT/bind-localhost/WSL2 mirrored + gateway mode.
- **Dependencies:** real netns test harness (`netnsutils`), `iptables` binaries, golden-file framework.
- **Integration role:** Verifies full lifecycle: init chains, add network, add endpoint, publish ports, assert tables, then teardown and assert “cleaned” state.
- **Risks:** Environment-sensitive (firewalld, kernel features, backend differences); mitigated by skipping and per-table dumps, but still integration-heavy.
- **Study notes:** Goldens encode intended policy contract; most useful artifact for understanding rule deltas across config combinations.

## `link.go`
- **Purpose:** Programs legacy container link rules in `DOCKER` chain for selected ports/protocols.
- **Important symbols/config:** `AddLink`, `DelLink`, `iptables.ChainInfo.Link`, parent/child IP validation.
- **Dependencies:** `types.TransportPort`, `iptables` chain API, structured logging.
- **Integration role:** Optional/legacy compatibility path for container linking semantics separate from normal port publishing.
- **Risks:** `DelLink` is best-effort (logs warning, no returned error), so stale rules are possible.
- **Study notes:** Small surface; main behavior lives in `iptables.ChainInfo.Link` implementation.

## `network.go`
- **Purpose:** Per-network rule orchestration: create/apply/cleanup network-level firewall, NAT, ICC, and compatibility rules.
- **Important symbols/config:** `network` struct with `cleanFuncs`; `NewNetwork`, `ReapplyNetworkLevelRules`, `DelNetworkLevelRules`, `setupIPTables`, `setupNonInternalNetworkRules`, `setupInternalNetworkRules`, `setIcc`, `setDefaultForwardRule`, `deleteLegacyFilterRules`, `removeIPChains`, `iptablesFwMark`.
- **Dependencies:** `firewaller.NetworkConfig`, `iptables.Rule`/`ChainInfo`, logging, `errors.Join`.
- **Integration role:** Central bridge between daemon network config and concrete iptables programming for both internal and external bridge networks.
- **Risks:** Cleanup function order is append-order (not explicit reverse-order); many legacy-deletion operations are tolerant/logging, so drift can persist; `loopbackAddress` panics on unknown version.
- **Study notes:** This is the core policy file; read alongside tests to map each config flag to exact rule changes.

## `network_test.go`
- **Purpose:** Unit/integration checks for network-rule primitives and NAT decision matrix.
- **Important symbols/config:** `TestProgramIPTable`, `TestSetupIPChains`, `TestSetupIP6TablesWithHostIPv4` (regression for #46445), `TestOutgoingNATRules`.
- **Dependencies:** isolated netns, real iptables, assertion libs.
- **Integration role:** Confirms add/remove idempotence for rules, network setup teardown safety, and MASQUERADE vs SNAT selection across IPv4/IPv6 + host IP combinations.
- **Risks:** Focuses on rule existence rather than packet-path validation; still valuable as guard against regressions in rule generation.
- **Study notes:** `TestOutgoingNATRules` documents intended NAT policy better than comments in code.

## `port.go`
- **Purpose:** Per-port publish/unpublish logic: DNAT/MASQUERADE plus filter accept rules and loopback/direct-access protections.
- **Important symbols/config:** `AddPorts`, `DelPorts`, `setPerPortIptables`, `setPerPortNAT`, `setPerPortForwarding`, `filterPortMappedOnLoopback`, `dropLegacyFilterDirectAccess`, `rawRulesDisabled`.
- **Dependencies:** `types.PortBinding`, `iptables.Rule`, bridge/network config, env var `DOCKER_INSECURE_NO_IPTABLES_RAW`.
- **Integration role:** Implements host-port exposure for containers and ties into network policy (`Unprotected`, `Hairpin`, `Internal`, WSL2 mirrored behavior).
- **Risks:** Batch apply is not transactional (later failure can leave partial rules); disabling raw rules weakens filtering guarantees; cross-family binding path relies on `docker-proxy`.
- **Study notes:** Key transition logic from 28.0.x legacy per-port direct-access drops to newer endpoint-level raw filtering is here.

## `wsl2.go`
- **Purpose:** Special-case NAT-chain rule for WSL2 mirrored networking to avoid broken localhost DNAT path via `loopback0`.
- **Important symbols/config:** `mirroredWSL2Workaround`, IPv4-only guard, `RETURN` rule in `nat/DOCKER`.
- **Dependencies:** `iptables.Rule`, shared `programChainRule`.
- **Integration role:** Called during chain setup; feature-gated by config (`WSL2Mirrored`) and hairpin condition at call site.
- **Risks:** Platform-specific heuristic; if interface/model changes upstream, workaround may become stale.
- **Study notes:** Read with loopback filtering in `port.go` for full WSL2 mirrored handling path.

