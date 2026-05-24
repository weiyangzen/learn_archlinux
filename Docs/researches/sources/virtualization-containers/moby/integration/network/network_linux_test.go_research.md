# Research: sources/virtualization-containers/moby/integration/network/network_linux_test.go

Source group: `group-032730-cf26c5988cc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/network/delete_test.go`
- **Purpose:** Validates network deletion semantics, especially ambiguous identifier cases (name vs ID/prefix).
- **Important symbols/configuration:** `containsNetwork`, `createAmbiguousNetworks`, `TestNetworkCreateDelete`, `TestDockerNetworkDeletePreferID`; uses `NetworkRemove` by name, full ID, and 12-char prefix.
- **Dependencies:** Moby API client, integration `network.CreateNoError`, shared `setupTest`, `IsNetworkAvailable` helpers.
- **Integration role:** Regression guard for API resolution rules so deletion targets the intended object when names collide with IDs.
- **Risks:** Depends on deterministic lookup behavior and shared daemon state; OS-specific skip for Windows DinD/network sharing caveat.
- **Study notes:** This file encodes precedence expectations: exact ID removal must not accidentally remove a same-string name object.

## FILE: `sources/virtualization-containers/moby/integration/network/dns_test.go`
- **Purpose:** Tests daemon/container DNS behavior: fallback resolvers, self-DNS loop avoidance, and IPv6-only network external DNS reachability.
- **Important symbols/configuration:** `TestDaemonDNSFallback`, `TestIntDNSAsExtDNS`, `TestExtDNSInIPv6OnlyNw`; daemon flags `-b none`, `--dns`; container DNS via `WithDNS`; custom resolver file via `daemon.WithResolvConf`.
- **Dependencies:** Internal `container` and `network` helpers (`StartDaftDNS`, `GenResolvConf`, `DNSRespAddr`), polling utilities, daemon test harness.
- **Integration role:** Protects resolver pipeline across daemon-level DNS config, embedded DNS (`127.0.0.11`), and bridge IPv6 mode.
- **Risks:** External dependency assumptions (`8.8.8.8` reachability), rootless/remote daemon constraints, timing sensitivity in `poll.WaitOn`.
- **Study notes:** The “self then ext” testcase is key for preventing daemon self-query deadlocks while still honoring fallback behavior.

## FILE: `sources/virtualization-containers/moby/integration/network/helpers.go`
- **Purpose:** Linux-only test utilities for link/VLAN lifecycle and network presence assertions.
- **Important symbols/configuration:** `CreateMasterDummy`, `CreateVlanInterface`, `DeleteInterface`, `LinkExists`, `LinkDoesntExist`, `IsNetworkAvailable`, `IsNetworkNotAvailable`; shell calls to `ip` and `iptables --flush`.
- **Dependencies:** `testutil.RunCommand`, `icmd` assertions, Moby `NetworkList`.
- **Integration role:** Shared primitive layer for network integration tests requiring host interface manipulation.
- **Risks:** Global iptables flush can interfere with concurrent tests; requires host capabilities and Linux tooling availability.
- **Study notes:** `DeleteInterface` does more than delete link; it resets firewall state, which can mask or cause cross-test side effects.

## FILE: `sources/virtualization-containers/moby/integration/network/helpers_windows.go`
- **Purpose:** Windows-compatible subset of helper assertions for network existence/non-existence.
- **Important symbols/configuration:** `IsNetworkAvailable`, `IsNetworkNotAvailable` returning `cmp.Comparison`.
- **Dependencies:** Moby client `NetworkList`, gotest `cmp`.
- **Integration role:** Build-target split preserving common assertion API without Linux link/iptables operations.
- **Risks:** No host-interface management helpers on Windows; tests relying on Linux helpers must be gated.
- **Study notes:** Mirrors Linux comparison helpers to keep call sites portable across OS-specific files.

## FILE: `sources/virtualization-containers/moby/integration/network/inspect_test.go`
- **Purpose:** Exercises `NetworkInspect` in Swarm overlay networks across managers/workers and leader changes.
- **Important symbols/configuration:** `TestInspectNetwork`; creates 3-manager + 1-worker topology; overlay with explicit IPAM subnet/range; checks `Verbose` inspect via full ID, partial ID, name, and `Scope: "swarm"`.
- **Dependencies:** Internal `swarm`, `network`, daemon harness, polling (`RunningTasksCount`, `HasLeader`, `NetworkPoll`).
- **Integration role:** Verifies control-plane/data-plane consistency of network inspection on different node roles and after raft leadership transition.
- **Risks:** Highly timing-sensitive distributed test; known VXLAN kernel object leakage handled by explicit cleanup; potential flakiness around forced leader change.
- **Study notes:** Manager-only `Status` assertions vs worker service-task visibility is an important role-based API contract.

## FILE: `sources/virtualization-containers/moby/integration/network/main_test.go`
- **Purpose:** Test-suite bootstrap for `integration/network`, including tracing and environment setup.
- **Important symbols/configuration:** globals `testEnv`, `baseContext`; `TestMain`; `setupTest` with `environment.ProtectAll` and cleanup hook.
- **Dependencies:** `environment.New`, `EnsureFrozenImagesLinux`, OpenTelemetry tracing hooks.
- **Integration role:** Central fixture orchestration used by almost every test in this package.
- **Risks:** Hard fail (`panic`) on environment bootstrap issues; shared global context/env means misuse can cascade across tests.
- **Study notes:** `setupTest` is the standard entrypoint for per-test context and cleanup discipline.

## FILE: `sources/virtualization-containers/moby/integration/network/network_linux_test.go`
- **Purpose:** Linux-focused functional/regression coverage for bridge/host networking, default network opts, gateway priority routing, and mixed driver routing behavior.
- **Important symbols/configuration:** `TestRunContainerWithBridgeNone`, `TestHostIPv4BridgeLabel`, `TestDefaultNetworkOpts`, `TestForbidDuplicateNetworkNames`, `TestHostGatewayFromDocker0`, `TestCreateWithPriority`, `TestConnectWithPriority`, `TestMixL3IPVlanAndBridge`, helper `checkCtrRoutes`.
- **Dependencies:** Daemon harness, container/network helpers, version gating (`API >=1.48`), host tools (`ip`, `nft`, `iptables`), netlabel options.
- **Integration role:** Validates low-level route/interface outcomes from high-level API/network options, including live-restore state reconstruction.
- **Risks:** Heavy host-kernel coupling, interface-name/order assumptions, firewall backend differences, and route-count assertions that can be brittle.
- **Study notes:** `GwPriority` behavior and lexicographic tie-break expectations are encoded here and are central for multi-network default-route selection semantics.

## FILE: `sources/virtualization-containers/moby/integration/network/network_test.go`
- **Purpose:** API-level tests for network endpoints: bad JSON handling, listing behavior, defaults, filters, and scope-aware inspect.
- **Important symbols/configuration:** `TestNetworkInvalidJSON`, `TestNetworkList`, `TestAPINetworkGetDefaults`, `TestAPINetworkFilter`, `TestNetworkInspectWithScope`; raw HTTP request helpers for direct endpoint validation.
- **Dependencies:** `request` test utility, JSON unmarshal, swarm harness, errdefs (`IsNotFound`).
- **Integration role:** Guards API contract stability and error quality independent of higher-level client wrappers.
- **Risks:** String-based error-message assertions may break with wording changes; parallel subtests require clean shared environment behavior.
- **Study notes:** Good reference for expected HTTP 400 behavior across content type, malformed JSON, and trailing-content parsing.

## FILE: `sources/virtualization-containers/moby/integration/network/service_test.go`
- **Purpose:** Swarm/service-network integration tests covering daemon restarts, default address pools, ingress persistence, datapath port/default pool init, and custom interface naming.
- **Important symbols/configuration:** `TestDaemonRestartWithLiveRestore`, `TestDaemonDefaultNetworkPools`, `TestDaemonRestartWithExistingNetwork*`, `TestServiceWithPredefinedNetwork`, `TestServiceRemoveKeepsIngressNetwork` (flaky skipped), `TestServiceWithDataPathPortInit`, `TestServiceWithDefaultAddressPoolInit`, `TestCustomIfname*`; helper polls `swarmIngressReady`, `noServices`.
- **Dependencies:** Swarm helpers, daemon restart APIs, network/container helpers, Linux `ip`/`iptables`.
- **Integration role:** End-to-end validation that network state and swarm defaults remain correct across lifecycle events (service create/remove, daemon restart, cluster re-init).
- **Risks:** Stateful and long-running flows are flake-prone; interface deletion + iptables flush can affect neighboring tests; explicit skipped flaky ingress test signals instability.
- **Study notes:** Strong source for persistence semantics: existing network subnets should not be retroactively overridden by new default pool configs.

