# Research: sources/virtualization-containers/moby/daemon/libnetwork/sandbox_externalkey_unsupported.go

Source group: `group-032505-1ad3f45464a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/libnetwork_linux_test.go`
- **Purpose:** Linux-focused integration tests for core `libnetwork` behavior: network/sandbox lifecycle, endpoint join/leave/delete, resolver/resolv.conf behavior, plugin drivers, IPAM, host/null/bridge semantics, concurrency, and external-key flow.
- **Important symbols/config:** `newController`, `createTestNetwork`, `makeTesthostNetwork`, `makeTestIPv6Network`, `externalKeyTest`, `parallelTester.Do`, `isV6Listenable`; extensive checks on `cerrdefs` error classes and exact error strings.
- **Dependencies:** `netnsutils` (isolated OS context), bridge/default/null IPAM drivers, plugin spec path (`specPath`), `osl`, `reexec`, `nlwrap`, `netns`, `errgroup`, `httptest`.
- **Integration role:** Acts as behavior contract for `network.go`, `sandbox*.go`, resolver code, driver resolution, and store operations; validates platform assumptions (Linux netns, IPv6 availability, host/null special drivers).
- **Risks:** Many tests assert exact strings and currently expect `PermissionDenied` for conflict-like paths (noted TODO/FIXME), making refactors/error-class cleanups brittle.
- **Study notes:** Good map of expected public semantics (e.g., config-only networks, active endpoint/container deletion guards, multi-network sandbox behavior).

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/libnetwork_unix_test.go`
- **Purpose:** Unix test constant wiring.
- **Important symbols/config:** `specPath = "/etc/docker/plugins"`.
- **Dependencies:** Used by plugin-driver tests.
- **Integration role:** Defines plugin discovery location for non-Windows tests.
- **Risks:** Hard-coded system path assumptions in tests.
- **Study notes:** Platform split is minimal and isolated.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/libnetwork_windows_test.go`
- **Purpose:** Windows test overrides.
- **Important symbols/config:** `bridgeNetType = "nat"`, `specPath` under `%programdata%\docker\plugins`.
- **Dependencies:** `os.Getenv("programdata")`.
- **Integration role:** Aligns generic tests with Windows driver naming/layout.
- **Risks:** Env var availability affects path construction.
- **Study notes:** Mirrors Unix test constants with Windows-specific values.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network.go`
- **Purpose:** Core network domain model and lifecycle: config validation, option application, endpoint creation, IPAM allocation/release, service discovery records, DNS helpers, load-balancer sandbox management, persistence serialization.
- **Important symbols/config:** `Network`, `IpamConf`, `IpamInfo`; `validateConfiguration`, `applyConfigurationTo`, `Delete/delete`, `CreateEndpoint/createEndpoint`, `ipamAllocateVersion`, `ResolveName/ResolveIP/ResolveService`, `createLoadBalancerSandbox/deleteLoadBalancerSandbox`, `NetworkOption*`.
- **Dependencies:** controller/store layers, driverapi/IPAM interfaces, default IPAM mapping hooks, DNS/service-record setmatrix, OTel tracing, scope/networkdb.
- **Integration role:** Central orchestrator between drivers, IPAM, endpoint store, service discovery, and sandbox behavior.
- **Risks:** 
  - Complex delete path can leave partial state after “point of no return”.
  - JSON unmarshal has many type assertions; malformed persisted state can panic.
  - Concurrency depends on multiple locks (`networkLocker`, `mu`, controller locks), prone to subtle races/deadlocks if changed.
- **Study notes:** Option setters and validation logic explain many linux test expectations (config-only/config-from restrictions, duplicate endpoint guard, special-driver shortcuts).

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network_store.go`
- **Purpose:** Thread-safe store/cache wrappers for networks.
- **Important symbols/config:** `storeNetwork`, `deleteStoredNetwork`, `cacheNetwork`, `findNetworks`, `filterNetworkByConfigFrom`.
- **Dependencies:** controller store backend + in-memory map with `networksMu`; `maputil.FilterValues`.
- **Integration role:** Used by network create/delete paths and config-only reference checks.
- **Risks:** `findNetworks` returns live pointers; callers must maintain thread safety.
- **Study notes:** Small but critical for consistency between datastore and cache.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network_store_test.go`
- **Purpose:** Unit coverage for network store/cache behavior and filtering.
- **Important symbols/config:** `TestNetworkStore`, `filterNetworkByConfigFrom`.
- **Dependencies:** real controller with temp data dir.
- **Integration role:** Guards cache identity semantics (returned network pointers are original objects) and delete/store idempotence expectations.
- **Risks:** Lightweight test; doesn’t stress concurrent access.
- **Study notes:** Confirms `findNetworks` is functional filter over in-memory cache.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network_unix.go`
- **Purpose:** Unix implementations/stubs for network platform hooks.
- **Important symbols/config:** `defaultIpamForNetworkType` (always default IPAM), advertise-address option validators, `IsPruneable` via predefined network check.
- **Dependencies:** `osl` bounds for advertise settings, daemon `network.IsPredefined`.
- **Integration role:** Provides Unix validation path used by `network.validateConfiguration`.
- **Risks:** DNS resolver hooks are stubbed here; actual DNS work is sandbox-level on Unix.
- **Study notes:** Advertise options are parsed from `DriverOptions()` string map.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network_windows.go`
- **Purpose:** Windows-specific network behavior, especially resolver startup and endpoint-to-resolver external DNS wiring via HNS.
- **Important symbols/config:** `platformNetwork` fields, `startResolver`, `addEpToResolverImpl`, `deleteEpFromResolverImpl`, `IsPruneable`, Windows IPAM default selection.
- **Dependencies:** `hcsshim` HNS APIs, Windows driver labels (`HNSID`, `HNSOwned`), compartment switching.
- **Integration role:** Binds Docker embedded resolver to Windows HNS network topology and DNS server lists.
- **Risks:** HNS query failures are mostly tolerated/logged; resolver fallback behavior depends on endpoint DNS list shape.
- **Study notes:** Alias/prune logic distinguishes Docker-owned vs adopted host networks.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/network_windows_test.go`
- **Purpose:** Unit tests for Windows resolver endpoint registration/deregistration logic.
- **Important symbols/config:** `TestAddEpToResolver`; validates IPv4/IPv6, resolver matching, internal-DNS disabled path, max external DNS truncation.
- **Dependencies:** synthetic `hcsshim.HNSEndpoint`, resolver internals (`ipToExtDNS.eMap`).
- **Integration role:** Protects correctness of per-source external DNS mapping.
- **Risks:** Tightly coupled to resolver internal map representation.
- **Study notes:** Confirms only matching resolver (gateway) is updated and cleanup removes all entries.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolver.go`
- **Purpose:** Embedded DNS server implementation with local service resolution + optional forwarding to upstream DNS.
- **Important symbols/config:** `DNSBackend` interface, `Resolver`, `extDNSEntry`, `serveDNS`, `forwardExtDNS`, `exchange`, per-source DNS map (`addrToExtDNSMap`), concurrency limiter (`fwdSem`).
- **Dependencies:** `miekg/dns`, backend callbacks (sandbox/network), OTel, rate-limited logging, semaphore/rate.
- **Integration role:** Frontline DNS path for containers (`127.0.0.11` on Unix), connects local service discovery with external DNS.
- **Risks:** 
  - Forwarding behavior sensitive to `proxyDNS`, ndots, upstream failures/timeouts.
  - High query concurrency can refuse requests when semaphore acquisition times out.
  - Correctness relies on backend namespace execution (`ExecFunc`) for non-loopback servers.
- **Study notes:** Local authoritative answers are truncated to negotiated size; unsupported types are forwarded upstream.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolver_test.go`
- **Purpose:** Resolver unit/regression tests for SERVFAIL behavior, oversized UDP replies, NXDOMAIN passthrough, PTR edge cases.
- **Important symbols/config:** `tstwriter`, `noopDNSBackend`, `badSRVDNSBackend`, `ptrDNSBackend`, `TestOversizedDNSReply`, `TestProxyNXDOMAIN`.
- **Dependencies:** local DNS servers (`miekg/dns`), netns canary checks.
- **Integration role:** Captures historical bug regressions and failure semantics.
- **Risks:** Network timing/flakiness in live server tests.
- **Study notes:** Valuable for understanding expected fallback and error-code mapping.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolver_unix.go`
- **Purpose:** Unix resolver NAT plumbing for redirecting sandbox DNS traffic to embedded resolver.
- **Important symbols/config:** `setupNAT`, iptables chains (`DOCKER_OUTPUT`, `DOCKER_POSTROUTING`), nftables alternative.
- **Dependencies:** `iptables` wrapper, internal `nftables`, backend `ExecFunc` namespace execution.
- **Integration role:** Required runtime setup for resolver to intercept traffic reliably.
- **Risks:** Rule management errors can break DNS in container namespace; IPv6 TODO in iptables path.
- **Study notes:** Uses dedicated nft table `docker-dns` when nftables is enabled.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolver_unix_test.go`
- **Purpose:** Linux-only resolver integration tests for local A/MX responses and proxy retry behavior on upstream SERVFAIL.
- **Important symbols/config:** `TestDNSIPQuery`, `TestDNSProxyServFail`.
- **Dependencies:** controller/network/sandbox creation in test netns, local test DNS server.
- **Integration role:** Verifies bridge-mode DNS resolution and retry across multiple external entries.
- **Risks:** Depends on binding localhost:53 in test namespace; may be brittle in constrained environments.
- **Study notes:** Shows case-insensitive local lookup and non-proxy SERVFAIL behavior for unknown names.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/resolver_windows.go`
- **Purpose:** Windows no-op NAT setup for resolver.
- **Important symbols/config:** `setupNAT` returns `nil`.
- **Dependencies:** none beyond interface contract.
- **Integration role:** Keeps resolver startup path platform-compatible.
- **Risks:** Assumes Windows networking stack/HNS handles needed path.
- **Study notes:** NAT interception logic is Unix-specific.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox.go`
- **Purpose:** Sandbox lifecycle and multi-endpoint orchestration: delete/refresh/rename, endpoint ordering, DNS backend implementation (resolve name/service/IP), gateway/default-route selection interactions.
- **Important symbols/config:** `Sandbox` struct, `Delete/delete`, `populateNetworkResources`, `ResolveName/resolveName`, `EnableService/DisableService`, `Endpoint.Less`.
- **Dependencies:** endpoint/network APIs, `etchosts`, resolver, scope/swarm rules, OTel.
- **Integration role:** Main container-level network state machine bridging endpoints, routes, DNS, and service discovery.
- **Risks:** Complex locking (`mu`, `joinLeaveMu`, endpoint locks) and partial-failure cleanup paths; ordering logic influences default gateway correctness.
- **Study notes:** Name resolution tries aliases then canonical names across endpoint/network permutations.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_dns_unix.go`
- **Purpose:** Unix sandbox DNS/hosts file management and embedded resolver bootstrap.
- **Important symbols/config:** `resolverIPSandbox = "127.0.0.11"`, `setupResolutionFiles`, `setupDNS/updateDNS/rebuildDNS`, `setExternalResolvers`, hosts file builders.
- **Dependencies:** `resolvconf` parser/transformer, `etchosts`, os filesystem, resolver.
- **Integration role:** Produces container-visible `/etc/hosts` and `/etc/resolv.conf`, wires internal resolver + upstream list.
- **Risks:** User-modified resolv.conf disables further automatic updates; host-network special casing can be surprising.
- **Study notes:** `rebuildDNS` intentionally writes without hash update (documented TODO), preserving legacy behavior.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_dns_unix_test.go`
- **Purpose:** Validates DNS options handling in sandbox resolv.conf generation.
- **Important symbols/config:** `TestDNSOptions`, `getResolvConfOptions`.
- **Dependencies:** `resolvconf.Parse`, sandbox resolver startup.
- **Integration role:** Ensures `ndots` defaults/overrides/sanitization behavior remains stable.
- **Risks:** Limited to options path; not full resolver forwarding behavior.
- **Study notes:** Invalid `ndots` values collapse back to `ndots:0` in rebuilt config.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_dns_windows.go`
- **Purpose:** Windows stubs for DNS/hosts file operations.
- **Important symbols/config:** no-op `setupResolutionFiles`, path restore, host-entry delete.
- **Dependencies:** none.
- **Integration role:** Platform boundary where Unix file-generation model does not apply.
- **Risks:** Feature differences vs Unix are intentional but can surprise cross-platform readers.
- **Study notes:** DNS behavior on Windows is handled elsewhere (`network_windows.go` / HNS path).

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_externalkey_unix.go`
- **Purpose:** External network-namespace key handoff mechanism via reexec + unix socket listener.
- **Important symbols/config:** reexec command `libnetwork-setkey`, `setExternalKey`, `startExternalKeyListener`, `processExternalKey`, socket under `/run/docker/libnetwork/<ctlr>.sock`.
- **Dependencies:** `reexec`, OCI runtime `specs.State` from stdin, OTel propagation, unix domain sockets.
- **Integration role:** Enables containers using externally created netns keys (`OptionUseExternalKey`) to bind sandbox networking.
- **Risks:** Socket lifecycle/permissions and protocol assumptions; fixed buffer reads in `processExternalKey` could be tight for future payload growth.
- **Study notes:** Listener returns plain `"success"` or raw error text to caller.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_externalkey_unsupported.go`
- **Purpose:** No-op external key listener on unsupported OSes.
- **Important symbols/config:** stub `startExternalKeyListener/stopExternalKeyListener`.
- **Dependencies:** build tags.
- **Integration role:** Keeps controller startup/shutdown cross-platform.
- **Risks:** External-key workflows unavailable off linux/freebsd.
- **Study notes:** Explicitly documents platform limitation.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_linux.go`
- **Purpose:** Linux sandbox OS-namespace operations: interface/route programming, gateway updates, resolver relocation on key switch, stats, endpoint-config finalization.
- **Important symbols/config:** `SetKey`, `populateNetworkResourcesOS`, `updateGateway`, `IPv6Enabled`, `finishEndpointConfig`, `releaseOSSboxResources`.
- **Dependencies:** `osl` namespace APIs, endpoint join info, network advertise settings.
- **Integration role:** Executes actual dataplane setup in netns for endpoint joins/leaves.
- **Risks:** Partial failures during SetKey/migration can leave mixed state; behavior depends on endpoint ordering and populated flags.
- **Study notes:** `joinLeaveMu` protects stable endpoint list during external key transition.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_options.go`
- **Purpose:** Option constructors for sandbox creation/configuration.
- **Important symbols/config:** `OptionUseDefaultSandbox`, `OptionUseExternalKey`, DNS/hosts options, `OptionPortMapping`, `OptionIngress`, `OptionLoadBalancer`.
- **Dependencies:** netlabel keys, `types` structs, `osl` sandbox type tags.
- **Integration role:** User/API inputs are normalized here into `Sandbox.config` and generic driver payloads.
- **Risks:** Mixed typed/untyped generic map usage can drift if caller expectations change.
- **Study notes:** Port/exposed-port options defensively copy slices.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_store.go`
- **Purpose:** Sandbox persistence model (`sbState`), store update/delete, daemon restore logic.
- **Important symbols/config:** `sbState` (`Eps`, `EpPriority`, persisted `ExtDNS2`), `storeUpdate`, `sandboxRestore`.
- **Dependencies:** datastore KV interface, controller lookup methods, `osl.NewSandbox`, scope/swarm logic.
- **Integration role:** Enables live-restore/restart recovery of sandbox-endpoint graph and external DNS upstream state.
- **Risks:** Restore tolerates missing network/endpoint refs and may continue with degraded state; stale sandboxes are force-cleaned.
- **Study notes:** `ErrKeyModified` in `storeUpdate` retries by regenerating state from memory.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_unix_test.go`
- **Purpose:** Unix integration tests for sandbox lookup/deletion and endpoint ordering/gateway selection.
- **Important symbols/config:** `getTestEnv`, `TestControllerGetSandbox`, `TestSandboxAddMultiPrio`, `TestSandboxAddSamePrio`, `TestGatewayEndpointRespectsPriorityPerAddressFamily`.
- **Dependencies:** bridge/default IPAM, netns setup.
- **Integration role:** Validates endpoint ordering semantics implemented by `Endpoint.Less` and gateway endpoint selection logic.
- **Risks:** Relies on internal controller sandbox map state and deterministic ordering assumptions.
- **Study notes:** Confirms priority can differ per address family for gateway choice.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/sandbox_windows.go`
- **Purpose:** Windows sandbox platform hooks (mostly no-op for OS namespace), resolver integration entry.
- **Important symbols/config:** stubbed `updateGateway`, `ExecFunc`, `restoreOslSandbox`; implemented `populateNetworkResourcesOS` via `addEpToResolver`.
- **Dependencies:** Windows resolver path and `errdefs.System`.
- **Integration role:** Keeps sandbox lifecycle API consistent while delegating platform-specific behavior.
- **Risks:** Many Linux behaviors are absent; callers must not assume netns operations exist.
- **Study notes:** `IPv6Enabled` hard-coded false for current Windows container drivers.

## FILE: `sources/virtualization-containers/moby/daemon/libnetwork/service.go`
- **Purpose:** Service/load-balancer in-memory model: service identity, ingress ports, backend tracking, alias reference counting, FW mark allocation.
- **Important symbols/config:** `service`, `loadBalancer`, `lbBackend`, `serviceKey`, global `fwMarkCtr`.
- **Dependencies:** `setmatrix` for IP↔endpoint multiplicity tracking.
- **Integration role:** Backing state for service discovery + LB updates coordinated from endpoint/sandbox operations.
- **Risks:** Global fw mark counter + shared mutable maps require careful locking discipline.
- **Study notes:** `aliasRefs` design preserves VIP alias continuity across rolling updates.

