# Research: sources/virtualization-containers/moby/daemon/libnetwork/service_common_unix_test.go

Source group: `group-032506-c62a442b1006`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/libnetwork/service_common.go`
**Purpose**
Cross-platform (`linux || windows`) service-discovery and service-binding control-plane logic: DNS record lifecycle, service/load-balancer bookkeeping, and cleanup orchestration.

**Important symbols / configuration**
- `maxSetStringLen`: truncates verbose transient-state logs.
- `addEndpointNameResolution` / `deleteEndpointNameResolution`: maintain `tasks.<name>`, service name, and alias DNS records; switches between VIP and DNS-RR behavior.
- `addServiceBinding` / `rmServiceBinding`: core mutation paths for `serviceBindings`, per-network `loadBalancers`, backends, and alias ref-counting.
- `lb.aliasRefs`: per-network alias reference counts; prevents alias VIP record flapping during rolling updates.
- `networkLocker.Lock(nID)`: lock-order guard (network before service) to avoid races/deadlocks with network deletion.
- `cleanupServiceDiscovery` / `cleanupServiceBindings`: teardown logic, including deferred cleanup function generation.

**Dependencies**
- Controller/network internals: `NetworkByID`, `addSvcRecords`, `deleteSvcRecords`, `addLBBackend`, `rmLBBackend`.
- `slices.Contains` / `slices.Clone` for alias-delta handling.
- Global fwmark allocation (`fwMarkCtr`, `fwMarkCtrMu`) via load balancer creation path.

**Integration role**
Bridges high-level swarm/service events to:
- resolver state (DNS names/aliases/tasks records), and
- platform-specific dataplane backends (`Network.addLBBackend` / `rmLBBackend` implemented in Linux/Windows files).

**Risks**
- Alias ref-count correctness is critical; bad deltas can leak or prematurely remove VIP alias records.
- Concurrency complexity: controller map lock + per-service lock + network lock; easy place for subtle races.
- Uses warning logs for transient inconsistencies (`assignIPToEndpoint` / `removeIPToEndpoint`) rather than hard failures.

**Study notes**
Follow lifecycle in order: `addServiceBinding` -> `addLBBackend` -> `addEndpointNameResolution`, and reverse in `rmServiceBinding`. The alias diff logic around rebinding same `eID` is the key recent behavior.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/service_common_unix_test.go`
**Purpose**
Unix-only tests for service discovery cleanup and service alias ref-count semantics.

**Important symbols / configuration**
- `TestCleanupServiceDiscovery`: validates per-network and full cleanup of `c.svcRecords`.
- `TestServiceAliasRefCounting`: validates:
  - rolling-update alias retention/removal,
  - per-network alias isolation,
  - same-endpoint rebind alias-diff behavior.
- Uses bridge networks with IPv4 enabled and runtime name resolution checks via `ResolveName`.

**Dependencies**
- `New(...)`, `NewNetwork(...)`, `addServiceBinding`, `rmServiceBinding`.
- `netnsutils.SetupTestOSContext` for isolated test OS/network context.
- `gotest.tools/v3/assert`.

**Integration role**
Regression net for resolver+binding logic in `service_common.go`, especially alias ref-count deltas and network scoping.

**Risks**
- Narrow to Unix/non-Windows behavior.
- Resolver-based assertions may hide dataplane issues not visible via DNS alone.

**Study notes**
This file is the executable spec for `aliasRefs` behavior; read it alongside `addServiceBinding` alias-diff code.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/service_linux.go`
**Purpose**
Linux dataplane implementation for service load-balancing and ingress publishing: IPVS service/backend programming, iptables rules, interface VIP aliasing, and ingress proxy sockets.

**Important symbols / configuration**
- `Network.addLBBackend` / `rmLBBackend`: create/remove IPVS service+destinations; manage VIP alias on LB endpoint; configure FW marks.
- `Sandbox.configureFWMark`: mangle/nat rules for fwmarking and NAT-mode SNAT support.
- Ingress plumbing:
  - `ingressChain = "DOCKER-INGRESS"`
  - `initIngressConfiguration`, `addIngressPorts`, `removeIngressPorts`, `restoreIngressPorts`
  - `generateIngressRules`, `programIngressPortsRules`, rollback logic
- Global state:
  - `ingressOnce`, `ingressMu`
  - `portConfigTbl` ref-counting (`filterPortConfigs`)
  - `ingressProxyTbl` listeners (`plumbIngressPortsProxy` / `closeIngressPortsProxy`)
- Utility: `findLBEndpointSandbox`, `findIfaceDstName`, `findOIFName`, `addRedirectRules`.

**Dependencies**
- External: `github.com/moby/ipvs`, `github.com/moby/moby/.../iptables`, `.../ns`, `github.com/ishidawataru/sctp`, netlink (`vishvananda`).
- Kernel/sysfs/procfs writes (e.g., `route_localnet`, `vs/conntrack`).
- Bridge constants (`bridge.DockerForwardChain`).

**Integration role**
Consumes `loadBalancer` state from `service_common.go` and realizes it in Linux kernel networking (IPVS + iptables + socket listeners).

**Risks**
- Privileged mutable host state; partial failures can leave stale rules/aliases/policy.
- Global mutable tables require strict locking discipline.
- IPv6 marked TODO; behavior is IPv4-centric.
- Cleanup ordering matters (notably discussed for Windows parity in common code comments).

**Study notes**
Trace one add/remove path end-to-end: `addServiceBinding` (common) -> `addLBBackend` (linux) -> ipvs/fwmark/iptables; then reverse in teardown.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/service_unsupported.go`
**Purpose**
Fallback stubs for non-Linux/non-Windows builds.

**Important symbols / configuration**
- Build tag: `!linux && !windows`.
- No-op cleanup/population methods.
- `addServiceBinding` / `rmServiceBinding` return `"not supported"`.

**Dependencies**
- Minimal (`errors`, `net`).

**Integration role**
Ensures unsupported platforms compile with explicit non-support behavior.

**Risks**
- Stub signatures can drift from supported-platform implementations over time, causing maintenance friction.
- Behavior is intentionally non-functional; callers must handle unsupported errors.

**Study notes**
Use this file as platform capability boundary, not as behavior reference.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/service_windows.go`
**Purpose**
Windows dataplane implementation for service LB via HNS/VFP policy lists.

**Important symbols / configuration**
- `policyLists` (`ilb`, `elb`) and global `lbPolicylistMap` keyed by `*loadBalancer`.
- `Network.addLBBackend`:
  - discovers LB source VIP from LB endpoint,
  - resolves backend HNS endpoints,
  - recreates ILB/ELB policies.
- `Network.rmLBBackend`:
  - if backends remain, reprograms policies via `addLBBackend`,
  - otherwise deletes ILB/ELB policies.
- `numEnabledBackends` counts active backends.
- `populateLoadBalancers` and `arrangeIngressFilterRule` are no-ops here.

**Dependencies**
- `github.com/Microsoft/hcsshim` for HNS policy operations.
- Shared `loadBalancer` structure from common control-plane code.

**Integration role**
Windows counterpart to Linux IPVS/iptables path; realizes `service_common.go` state in HNS policy objects.

**Risks**
- Global `lbPolicylistMap` has no explicit package-level mutex.
- Policy recreation path is all-or-nothing per update; failure can leave missing policies.
- `elb` storage tracks one pointer field while loop may create multiple ELB policies (potential lifecycle/cleanup visibility concern).

**Study notes**
Compare with Linux file to understand platform divergence: same control-plane inputs, different dataplane primitives.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/store.go`
**Purpose**
Controller/network persistence helpers around datastore CRUD, cache population, and stale-network cleanup.

**Important symbols / configuration**
- `getNetworkFromStore`, `getNetworks`, `getNetworksFromStore` (with FIXME about unification).
- `getEndpointFromStore`, `getEndpointsFromStore`.
- `updateToStore`: atomic put with OpenTelemetry span.
- `deleteFromStore`: atomic delete with `ErrKeyModified` retry loop.
- `networkCleanup`: removes stale networks flagged `inDelete`.

**Dependencies**
- `datastore` KV API and error types.
- `scope.Local` defaulting for unset network scope.
- OTel tracer (`go.opentelemetry.io/otel`).

**Integration role**
Persistence backbone for controller restart/recovery and object lifecycle coherence.

**Risks**
- `goto retry` delete loop has no explicit retry bound.
- Duplicate `getNetworks*` code paths may diverge semantically.
- Cache/store consistency depends on callers respecting lock/lifecycle rules.

**Study notes**
Track where these helpers are called during controller startup/shutdown to understand restore and stale cleanup behavior.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/store_linux_test.go`
**Purpose**
Linux-focused persistence tests for local backend and non-persistent network behavior.

**Important symbols / configuration**
- `TestBoltdbBackend`: validates local backend via `testLocalBackend`.
- `TestNoPersist`: ensures `NetworkOptionPersist(false)` prevents storing both network and endpoint across controller restart.

**Dependencies**
- `config.OptionDataDir`, controller `New`, network/endpoint creation APIs.
- Internal kvstore error check (`store.ErrKeyNotFound`).

**Integration role**
Guards persistence contract details specific to local datastore behavior on Linux test path.

**Risks**
- Focuses on absence/presence in KV; does not deeply validate runtime cache side-effects.

**Study notes**
Use with `store_test.go` as pair: one proves persistence exists, this proves opt-out persistence works.

---

### `sources/virtualization-containers/moby/daemon/libnetwork/store_test.go`
**Purpose**
Shared test helper for local backend persistence and restart restoration.

**Important symbols / configuration**
- `testLocalBackend`:
  - starts controller with custom data dir + bucket,
  - creates host network and endpoint,
  - verifies KV objects exist,
  - restarts controller and verifies network is restorable by ID.

**Dependencies**
- `config.OptionDataDir` and custom datastore bucket injection.
- Network/endpoint creation and `store.GetObject` checks.

**Integration role**
Baseline persistence regression test used by platform-specific wrappers (e.g., Linux test file).

**Risks**
- Uses `"host"` driver/network naming assumptions.
- Checks core restore path but not full object graph integrity.

**Study notes**
This is the minimal persistence smoke test; extend from here for more advanced restore scenarios.

