# Research: sources/virtualization-containers/moby/integration/network/macvlan/main_windows_test.go

Source group: `group-032739-4c52673df291`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/network/macvlan/macvlan_test.go`

**Purpose**
- Linux-only integration coverage for Docker/macvlan behavior in libnetwork: parent-link lifecycle, passthru constraints, IPAM semantics (including overlap), DNS forwarding rules, routing/gateway defaults, custom endpoint interface names, and regression for parent-down attach.

**Important symbols / configuration**
- Top-level tests: `TestDockerNetworkMacvlanPersistence`, `TestDockerNetworkMacvlan`, `TestMacvlanIPAM`, `TestMacvlanIPAMOverlap`, `TestMACVlanDNS`, `TestPointToPoint`, `TestEndpointWithCustomIfname`, `TestParentDown`.
- Scenario helpers under `TestDockerNetworkMacvlan`: `testMacvlanSubinterface`, overlap variants, nil parent, internal mode, multi-subnet, addressing.
- Frequent network opts:
  - `net.WithMacvlan(parent)` / `net.WithMacvlanPassthru(parent)`
  - `net.WithInternal()`, `net.WithIPv6()`, `net.WithIPv4(bool)`
  - `net.WithIPAM(...)`, `net.WithIPAMConfig(...)`
  - `net.WithOption("macvlan_mode", "bridge")`
- Interface/label specifics:
  - Dummy/VLAN interfaces: `dm-dummy0`, `dm-dummy0.<vlan>`
  - Endpoint custom ifname via `netlabel.Ifname`.
- API-version behavior checks:
  - `1.52` returns `Network.Status.IPAM.Subnets`
  - `1.51` expected `Network.Status == nil`
  - `1.46` ignores `enableIPv4=false` (compat behavior).

**Dependencies**
- Moby integration helpers: `internal/container`, `integration/internal/network`, `integration/network` (host iface setup + network creation wrappers).
- Docker client/API types: `client`, `api/types/network`.
- Test infra: `daemon` harness, `testutil` tracing spans, `gotest.tools` assertions/skip/icmd.
- Linux tooling assumptions: `ip`, `ping/ping6`, `nslookup`, `sysctl`, `tuntap`.

**Integration role**
- Acts as behavior contract between Docker engine, libnetwork/macvlan driver, and API surface:
  - Resource ownership/cleanup of parent/subinterfaces across network create/remove.
  - Connectivity expectations for internal/no-parent vs parent-backed macvlan.
  - IPAM accounting consistency across overlapping macvlan networks.
  - Backward/forward API contract around status fields.

**Risks / fragility**
- Environment-sensitive and privileged: many tests skipped for remote daemon/rootless.
- Potential flakiness from host networking state and command timing (`ping`, `nslookup`, kernel route state).
- Known debt: comment `FIXME(vdemeester) clean network` suggests incomplete cleanup isolation.
- Hardcoded subnet/interface names may conflict if parallelized outside expected isolation.

**Study notes**
- Read together with libnetwork macvlan driver + IPAM allocator code to map each assertion to implementation branch.
- Multi-subnet tests encode subtle gateway policy difference when parent is empty vs set; this is a key semantic.
- `TestMacvlanIPAMOverlap` is especially important for global uniqueness/allocation accounting across networks, not just per-network pools.
- DNS test clarifies that no-parent macvlan behaves effectively like internal for external resolver forwarding.

---

## `sources/virtualization-containers/moby/integration/network/macvlan/main_test.go`

**Purpose**
- Shared integration test bootstrap for macvlan package on Linux: tracing, environment discovery, frozen image guarantee, and cleanup policy.

**Important symbols / configuration**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain`:
  - `testutil.ConfigureTracing()`
  - OpenTelemetry span lifecycle and exit-code attribute.
  - `environment.New(ctx)` + `environment.EnsureFrozenImagesLinux(...)`.
  - `testEnv.Print()` then `m.Run()`, shutdown, `os.Exit(code)`.
- `setupTest(t)`:
  - Starts per-test span, applies `environment.ProtectAll(...)`, and registers `testEnv.Clean(...)`.

**Dependencies**
- `internal/testutil`, `internal/testutil/environment`.
- OpenTelemetry (`otel`, `attribute`, `codes`).

**Integration role**
- Provides consistent, traceable, reproducible harness for all tests in this package; central place that enforces required test images and cleanup protections.

**Risks / fragility**
- Fatal bootstrap failures panic early (environment/tracing/image prep).
- Heavy reliance on `testEnv` global lifecycle correctness across tests.

**Study notes**
- Any new macvlan integration test should use `setupTest(t)` where cleanup isolation is needed, or pattern from existing tests when spinning dedicated daemon instances.

---

## `sources/virtualization-containers/moby/integration/network/macvlan/main_windows_test.go`

**Purpose**
- Windows package stub (`package macvlan`) with no tests.

**Important symbols / configuration**
- No symbols beyond package declaration.

**Dependencies**
- None in file.

**Integration role**
- Keeps package structure valid for Windows builds while Linux tests are gated with `//go:build !windows`.

**Risks / fragility**
- No Windows macvlan coverage here; behavior is effectively untested by this package on Windows.

**Study notes**
- If Windows support is intended in future, this is the insertion point for platform-specific harness/tests.

