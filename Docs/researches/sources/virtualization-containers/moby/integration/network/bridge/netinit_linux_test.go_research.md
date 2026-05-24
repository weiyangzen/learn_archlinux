# Research: sources/virtualization-containers/moby/integration/network/bridge/netinit_linux_test.go

Source group: `group-032731-182aa95f06d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/network/bridge/bridge_linux_test.go`

**Purpose**
- Large Linux-only integration suite for bridge-network behavior in Moby.
- Validates IPv4/IPv6 defaults, IPAM allocation accounting, firewall policy/rule lifecycle, legacy link behavior, daemon restart persistence, and specific regressions (issue-linked tests).

**Important symbols/configuration**
- Core harness/helpers: `setupTest`, `testEnv`, `daemon.New(...).StartWithBusybox`, `network.CreateNoError`, `ctr.Run/RunAttach/Create/Inspect`.
- Bridge/network options under test:
  - `com.docker.network.enable_ipv4`, `com.docker.network.enable_ipv6`
  - `bridge.InhibitIPv4`, `bridge.IPv4GatewayMode`, `bridge.IPv6GatewayMode`, `bridge.BridgeName`
  - IPAM settings via `network.WithIPAM*`, `network.WithIPAMConfig`, `network.WithIPv4/WithIPv6`.
- API compatibility gates:
  - explicit version checks (`1.44`, `1.51`, `1.52`, `1.53`) and behavior differences (port-binding backfill warnings/status fields).
- Host/network namespace and firewall introspection:
  - `networking.NewL3Segment`, `iptables/ip6tables/nft`, firewalld reload paths, sysctl checks.
- Regression-focused tests: ports-in-use restart behavior, dual-stack port mapping reporting, firewalld zombie rules, join rollback, backend switch cleanup, preferred subnet restore.

**Dependencies**
- Moby internal integration helpers: `integration/internal/container`, `integration/internal/network`, `integration/internal/testutils/networking`, daemon test utilities.
- Engine/client types: container/network API types, version helpers.
- Kernel/network libs: `netlink` via `nlwrap`, host tooling (`iptables-save`, `nft`, `sysctl`, `ip`, `route`, `ping`, `wget`).
- Assertion/test stack: `gotest.tools`, `cmpopts`.

**Integration role**
- End-to-end contract tests between daemon startup/config, libnetwork bridge driver, kernel networking state, and API inspect output.
- Ensures behavior remains stable across daemon restarts, firewall backend changes, and mixed API client versions.

**Risks**
- Environment-sensitive/flaky surfaces: rootless mode, firewalld presence, nftables vs iptables backend, host netns assumptions, command timeouts.
- Known temporary gaps:
  - explicit XFAIL path for firewalld+IPv6 isolated networking.
  - deferred API behavior removal (empty port-binding backfill) still skipped/pending.
- Heavy state mutation (sysctls, firewall rules, daemon restarts, on-disk config tampering) increases cross-test pollution risk; suite mitigates with netns isolation and cleanup, but failure paths still matter.

**Study notes**
- Read by themes, not linearly:
  1. Network creation/IP defaults (`TestCreate*`, `TestDefaultIPvOptOverride`, `TestPreferredSubnetRestore`).
  2. IPAM edges/counters (`Test64BitIPRange`, `TestIPRangeAt64BitLimit`, `TestBridgeIPAMStatus`).
  3. Firewall/forwarding lifecycle (`TestFilterForwardPolicy`, `TestFirewallBackendSwitch`, `TestFirewalldReloadNoZombies`).
  4. Legacy compatibility (`TestLegacyLink`, `TestRemoveLegacyLink`, empty port-binding BC tests).
  5. Failure rollback/resilience (`TestPublishedPortAlreadyInUse`, `TestJoinError`, restart restore tests).

---

## FILE: `sources/virtualization-containers/moby/integration/network/bridge/main_test.go`

**Purpose**
- Test-suite entrypoint and shared per-test setup for bridge integration tests.

**Important symbols/configuration**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain` responsibilities:
  - configure tracing (`testutil.ConfigureTracing`, OTel span lifecycle),
  - initialize execution environment (`environment.New`),
  - ensure required Linux images are pre-frozen (`EnsureFrozenImagesLinux`),
  - print environment, run tests, propagate exit code.
- `setupTest(t)`:
  - starts child trace span,
  - calls `environment.ProtectAll` guardrails,
  - registers cleanup via `testEnv.Clean`.

**Dependencies**
- Internal environment/testutil packages and OpenTelemetry APIs.

**Integration role**
- Provides stable, instrumented, cleanup-aware scaffolding so individual bridge tests can assume a prepared daemon/image environment.

**Risks**
- Any failure in environment/tracing init panics before tests run.
- Global shared context/env means setup regressions affect entire package.

**Study notes**
- This file defines lifecycle contracts used implicitly by all tests in `bridge_linux_test.go` and `netinit_linux_test.go`; read it first to understand cleanup/protection semantics.

---

## FILE: `sources/virtualization-containers/moby/integration/network/bridge/netinit_linux_test.go`

**Purpose**
- Focused regression tests around bridge network initialization failure handling at daemon startup and network-create time.

**Important symbols/configuration**
- Fault injection knob: env var `DOCKER_TEST_BRIDGE_INIT_ERROR` (set to bridge name).
- Key scenarios:
  - default bridge (`docker0`) init failure blocks startup until issue cleared.
  - user-defined bridge init failure allows daemon startup, supports remove/recreate flow.
  - create-time failure must not leak bridge device.
- Verification primitives:
  - daemon restarts with expected error/success paths,
  - network remove/create via API,
  - link existence check via `nlwrap.LinkByName` expecting `netlink.LinkNotFoundError`.

**Dependencies**
- Same internal daemon/network helper stack as main bridge tests; `nlwrap` + `netlink` for kernel object validation.

**Integration role**
- Protects daemon resilience and cleanup correctness when bridge init fails, preventing persistent broken state across restarts.

**Risks**
- Behavior depends on test-only env-var hooks; if hook semantics change, regressions may be hidden.
- Restart-heavy tests are susceptible to timing/order issues if daemon lifecycle handling changes.

**Study notes**
- Pair with `bridge_linux_test.go` failure/rollback tests (`TestJoinError`, restore tests) to understand full error-handling coverage from startup to runtime operations.

