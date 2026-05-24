# Research: sources/virtualization-containers/moby/integration/network/ipvlan/main_windows_test.go

Source group: `group-032738-783d09a4fc2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/integration/network/ipvlan/ipvlan_test.go`

**Purpose**
- Linux-only integration suite validating Docker/Moby `ipvlan` behavior across lifecycle, connectivity, IPAM accounting, DNS forwarding, route/gateway semantics, and endpoint interface naming.
- Focuses on real daemon + busybox containers, not unit mocks.

**Important symbols / configuration**
- Top-level suites: `TestDockerNetworkIpvlanPersistence`, `TestDockerNetworkIpvlan`, `TestIpvlanIPAM`, `TestIpvlanIPAMOverlap`, `TestIPVlanDNS`, `TestPointToPoint`, `TestEndpointWithCustomIfname`.
- Subtests cover L2/L3/L3s, parent vs no-parent, `--internal`, dual-stack, multi-subnet, explicit gateway/default route behavior.
- Uses helper options from integration network package:
  - `net.WithIPvlan(parent, mode)`, `net.WithIPv6()`, `net.WithIPv4(...)`, `net.WithInternal()`, `net.WithIPAM(...)`, `net.WithIPAMConfig(...)`.
- Uses dummy parent interface orchestration:
  - `n.CreateMasterDummy`, `n.CreateVlanInterface`, `n.DeleteInterface`.
- API-version gating assertions:
  - `NetworkInspect` status expected on `v1.52`, absent on `v1.51`.
- DNS regression test configures daemon resolver to local test DNS (`StartDaftDNS`, `WithResolvConf`).

**Dependencies**
- Docker integration helpers: `internal/container`, `integration/internal/network`, `integration/network` utilities.
- Daemon lifecycle: `internal/testutil/daemon`.
- Assertions: `gotest.tools/v3/assert`, `cmp`/`cmpopts`.
- Engine API types: `api/types/network`, `client`.
- Linux networking primitives reflected through container commands (`ip route`, `ping`, `ping6`, `sysctl`, `nslookup`).

**Integration role**
- Serves as end-to-end contract tests for libnetwork ipvlan driver behavior and API surface.
- Guards regressions in:
  - persistence across daemon restart,
  - parent interface handling and overlap protection,
  - route/gateway programming differences between L2 and L3,
  - cross-network overlapping IPAM accounting,
  - DNS behavior for “implicit internal” no-parent ipvlan networks,
  - endpoint driver option `netlabel.Ifname`.

**Risks / fragile points**
- Environment-sensitive: skipped for remote/rootless in many tests; strong dependency on kernel/network namespace behavior.
- Assertions rely on command output substrings (`ip`, `nslookup`, ping summaries), which can vary with image/tool versions.
- Hard-coded CIDRs/interface names/network names may collide under parallelism or external interference.
- Potential cleanup debt hinted by `FIXME` after subtests.
- DNS test intentionally decouples DNS reachability from external connectivity; misunderstanding this may cause false assumptions when debugging.

**Study notes**
- This file is a strong map of ipvlan expected semantics:
  - No parent often treated effectively as internal for external DNS/routing behavior.
  - L3 ignores next-hop gateway assignments and prefers device-route defaults.
  - Overlapping subnet configuration is allowed at network level, but endpoint IP uniqueness is global and reflected in shared IPAM status pressure.
- Good starting points for deeper follow-up: `libnetwork` ipvlan driver route programming and network status/IPAM accounting implementation paths.

---

### `sources/virtualization-containers/moby/integration/network/ipvlan/main_test.go`

**Purpose**
- Shared integration test bootstrap for ipvlan package on non-Windows platforms.

**Important symbols / configuration**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain` responsibilities:
  - configure tracing (`testutil.ConfigureTracing`),
  - initialize execution environment (`environment.New`),
  - ensure frozen Linux images (`EnsureFrozenImagesLinux`),
  - print environment and run test suite,
  - set trace span error status on failures and shut down tracing.
- `setupTest(t)`:
  - creates per-test tracing span,
  - protects environment state (`ProtectAll`),
  - registers cleanup (`testEnv.Clean`).

**Dependencies**
- Internal integration test framework (`internal/testutil`, `internal/testutil/environment`).
- OpenTelemetry span lifecycle/status (`otel`, `codes`).
- Standard `testing`, `context`, `os`.

**Integration role**
- Provides deterministic test harness and cleanup discipline used by ipvlan tests.
- Standardizes observability and environment safety for network integration scenarios.

**Risks / fragile points**
- `panic` on environment setup failures aborts suite immediately (intentional but hard-fail).
- Correctness depends on shared `testEnv` lifecycle and cleanup reliability.
- If tracing shutdown/order changes, could lose diagnostics on early failures.

**Study notes**
- `setupTest` is the canonical entry for tests needing guarded environment cleanup.
- Useful pattern for other integration packages: trace span + protected env + cleanup hook.

---

### `sources/virtualization-containers/moby/integration/network/ipvlan/main_windows_test.go`

**Purpose**
- Windows package stub file.

**Important symbols / configuration**
- Contains only `package ipvlan`; no tests, helpers, or build logic.

**Dependencies**
- None beyond package declaration.

**Integration role**
- Likely preserves package structure/compilation expectations for Windows test discovery while Linux-only logic is gated elsewhere via build tags.

**Risks / fragile points**
- No Windows coverage for ipvlan behavior in this directory; platform-specific regressions would need separate test locations.

**Study notes**
- Treat as placeholder/compatibility artifact, not a behavior source.

