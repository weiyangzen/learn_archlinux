# Research: sources/virtualization-containers/moby/integration/networking/port_mapping_linux_test.go

Source group: `group-032742-95c681cd2a97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/networking/bridge_linux_test.go`
- Purpose: Large Linux bridge-network integration suite covering ICC/INC connectivity, gateway modes (`nat`, `routed`, `nat-unprotected`), published-port reachability, IPv4/IPv6 enablement toggles, DNS/`/etc/hosts` effects, iptables/ip6tables behavior, proxy gateway selection, ARP/NA advertisement, and multiple regressions.
- Important symbols/configuration: `bridge.*` options (`BridgeName`, `IPv4GatewayMode`, `IPv6GatewayMode`, `TrustedHostInterfaces`), `netlabel.*` (`EndpointSysctls`, `AdvertiseAddrNMsgs`, `AdvertiseAddrIntervalMs`, `Ifname`), daemon flags (`--ipv6`, `--fixed-cidr-v6`, `--ip6tables`, `--userland-proxy`, `--live-restore`), and env toggles (`DOCKER_TEST_RO_DISABLE_IPV6`, `DOCKER_KEEP_DEPRECATED_LEGACY_LINKS_ENV_VARS`).
- Dependencies: Integration helpers (`daemon`, `container`, `network`, `integration/internal/testutils/networking`, `integration/network`), firewall tooling (`iptables`/`nft`), OS commands (`ip`, `ps`, `ping`, `wget`, `nslookup`), and busybox utilities.
- Integration role: Acts as primary behavior contract for bridge driver + libnetwork policy/routing/firewall interactions across daemon restart, API-version differences, and multi-network endpoint transitions.
- Risks: High flake surface from timing and host state (`firewalld` reloads, ARP/NA timing windows, parallel ping/http subtests, rootless/netns differences, external command output assumptions). Some tests intentionally rely on exact stderr substrings and daemon implementation details.
- Study notes: Best read by themes: `ICC/INC` basics, `gateway mode routing policy`, `published-port access matrix`, `address assignment/disablement`, `proxy selection via multi-endpoint gateway changes`, `ARP/NA advertise knobs + live-restore`, then regression-focused edge cases.

## `sources/virtualization-containers/moby/integration/networking/drivers_windows_test.go`
- Purpose: Windows-specific driver validation for `nat`, `transparent`, `l2bridge`, plus NAT port mapping, DNS resolution, lifecycle connect/disconnect, isolation, and endpoint-count/connectivity checks.
- Important symbols/configuration: Driver selection via `NetworkCreateOptions.Driver`; Windows DNS option `com.docker.network.windowsshim.dnsservers`; port mapping validation via inspect + host HTTP probe on `localhost:8080`; containerd runtime skip for lifecycle test.
- Dependencies: `container`/`network` helpers, `poll.WaitOn` for readiness, Windows `ping` semantics (`Sent/Received/Lost`), PowerShell `HttpListener` script inside container.
- Integration role: Ensures Windows networking paths remain minimally functional and API-visible behavior (inspect/lifecycle) stays consistent.
- Risks: Environment-sensitive drivers (`transparent`/`l2bridge` may require host infra), runtime differences (`windows-containerd`), and looser failure matching in isolation test can mask specific failures.
- Study notes: Treat as broad smoke/contract tests rather than deep dataplane verification; NAT functional coverage is split with `nat_windows_test.go`.

## `sources/virtualization-containers/moby/integration/networking/etchosts_test.go`
- Purpose: Verifies `/etc/hosts` generation/update rules in Linux containers, especially IPv6-enabled vs IPv6-disabled cases and network disconnect/reconnect entry pruning.
- Important symbols/configuration: Sysctl toggle `net.ipv6.conf.all.disable_ipv6`; deterministic hostname/address checks via inspect; multi-network disconnect ordering validated with golden files (`TestEtcHostsDisconnect*.golden`).
- Dependencies: daemon + container/network helpers, `golden.Assert`, `sanitizeCtrName`.
- Integration role: Guards name-resolution correctness and hostfile maintenance when endpoint membership changes.
- Risks: Assumes stable line ordering and exact formatting; sensitive to platform differences (explicitly skipped on Windows).
- Study notes: Golden tests here encode subtle ordering behavior (entries removed from middle/end depending on connect sequence).

## `sources/virtualization-containers/moby/integration/networking/firewall_linux_test.go`
- Purpose: Checks daemon `Info` reports firewall backend correctly and preserves API compatibility behavior.
- Important symbols/configuration: `DOCKER_FIREWALL_BACKEND`, `networking.FirewalldRunning()`, expected `driver+firewalld` suffix, and API gate where `FirewallBackend` must be omitted for API `<=1.48`.
- Dependencies: `daemon`, `client.Info`, versioned API client via `request.NewAPIClient`.
- Integration role: Validates externally visible API surface for firewall backend introspection.
- Risks: Expected value depends on runtime rootless/firewalld state and host env var.
- Study notes: Small but important compatibility test; pairs with broader firewall behavior tests elsewhere.

## `sources/virtualization-containers/moby/integration/networking/mac_addr_test.go`
- Purpose: MAC-address lifecycle and API-migration regression tests: generated MAC uniqueness after restart, configured MAC persistence across container/daemon restart, inspect JSON semantics, legacy create-path migration, and `NetworkConnect` MAC assignment.
- Important symbols/configuration: Deprecated container-wide `MacAddress` vs endpoint `EndpointSettings.MacAddress`; API version pivots (`1.25`, `1.43`, `1.51`); helper `createLegacyContainer` posts raw create payload with legacy field.
- Dependencies: bridge driver networks, manual `request.Post` API usage, inspect raw JSON parsing.
- Integration role: Protects backward compatibility while enforcing new per-endpoint MAC behavior.
- Risks: Legacy API behavior is brittle and version-coupled; tests rely on exact inspect field presence/absence and network-name/id mapping nuances.
- Study notes: `TestWatchtowerCreate` is key for migration logic when `NetworkMode` uses ID and endpoint config key uses name.

## `sources/virtualization-containers/moby/integration/networking/main_test.go`
- Purpose: Test harness bootstrap for networking integration suite.
- Important symbols/configuration: Global `testEnv`, `baseContext`; tracing setup (`ConfigureTracing`, OTEL span/status); `EnsureFrozenImagesLinux`; `setupTest` wrapper with `ProtectAll` + cleanup; `sanitizeCtrName` utility.
- Dependencies: `environment.Execution`, tracing/otel packages, testutil cleanup mechanics.
- Integration role: Centralizes environment gating, cleanup, and trace instrumentation for all tests in this package.
- Risks: Fail-fast panics on env/image setup errors; shared globals require disciplined per-test cleanup.
- Study notes: Understanding `setupTest()` is necessary to reason about resource isolation and automatic cleanup across files.

## `sources/virtualization-containers/moby/integration/networking/nat_windows_test.go`
- Purpose: Windows NAT-focused tests for intra-network connectivity and host-published-port hairpin between different NAT networks.
- Important symbols/configuration: Default `nat` and user-defined `nat`; Windows ping flags; host address discovery via outbound TCP dial; mapped-port probe using `wget`.
- Dependencies: standard container/network helpers; Windows networking behavior.
- Integration role: Complements generic Windows driver tests with NAT datapath checks and regression coverage.
- Risks: Hairpin test marked flaky (`FIXME`, issue linked), depends on external routability for host-address discovery and timing.
- Study notes: `TestNatNetworkICC` is foundational DNS+connectivity sanity; hairpin test is informative but reliability-limited.

## `sources/virtualization-containers/moby/integration/networking/port_mapping_linux_test.go`
- Purpose: Comprehensive Linux published-port and routing behavior suite: NAT disable modes, hairpin TCP/UDP, host/local/remote access, direct routing policy, loopback publish isolation, raw table rule skipping, fwmark acceptance, and allocator edge cases.
- Important symbols/configuration: Bridge gateway modes (`nat`, `routed`, `nat-unprotected`), daemon flags (`--userland-proxy`, `--allow-direct-routing`, `--bridge-accept-fwmark`), env `DOCKER_INSECURE_NO_IPTABLES_RAW`, helper primitives (`enableIPv6OnAll`, `sendPayloadFromHost`, `retryFlaky`, `getIfaceAddrs`), L3 netns simulation via `networking.NewL3Segment`.
- Dependencies: iptables/nftables tooling, sysctl/procfs writes, host interface manipulation, curl/wget/nslookup/nc/ping, integration helpers and golden assertions.
- Integration role: Core end-to-end enforcement of security boundaries and reachability semantics for published ports across host/container/remote paths.
- Risks: Very high environment coupling (rootless skips, firewalld interference, kernel modules, interface names, external connectivity for host IP discovery), plus known flaky segments.
- Study notes: Read as matrix tests: source (host/container/remote) x destination (host-published vs direct container) x gateway mode x proxy mode x IPv4/IPv6.

## `sources/virtualization-containers/moby/integration/networking/resolvconf_test.go`
- Purpose: DNS/resolver behavior tests for generated `resolv.conf`, internal-network DNS forwarding restrictions, local DNS-in-internal-network override, and Windows nslookup sanity.
- Important symbols/configuration: daemon resolv.conf override (`daemon.WithResolvConf(network.GenResolvConf(...))`), internal network flag, container `--dns`, and assertion of Docker internal resolver content/comments.
- Dependencies: helper DNS fixtures (`StartDaftDNS`, `DNSRespAddr`), container exec/runattach, mount bind for `dnsd` config.
- Integration role: Verifies Docker DNS proxy policy boundaries and container resolver file generation across Linux/Windows paths.
- Risks: Requires host/network conditions (loopback DNS availability, rootless limitations, Windows behavior differences), and strict text match for generated resolv.conf may be fragile.
- Study notes: `TestInternalNetworkDNS` captures an important policy: internal-only attachments must not forward to localhost upstream resolvers.

