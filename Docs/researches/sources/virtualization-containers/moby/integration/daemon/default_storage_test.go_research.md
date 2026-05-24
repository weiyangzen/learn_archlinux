# Research: sources/virtualization-containers/moby/integration/daemon/default_storage_test.go

Source group: `group-032715-21e4ecc88e6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/daemon/daemon_linux_test.go`

**Purpose**
- Linux-focused integration/regression tests for daemon behavior around bridge IPAM, Swarm firewall backend constraints, and shutdown timing with active `/events` connections.
- Protects nuanced historical behavior and specific regressions (`#45356`, `#32357`).

**Important symbols/config**
- `TestDaemonDefaultBridgeWithFixedCidrButNoBip`: verifies daemon starts with `--fixed-cidr` and no `--bip`.
- `TestDaemonDefaultBridgeIPAM_Docker0` / `TestDaemonDefaultBridgeIPAM_UserBr`: large matrix of bridge/IPAM cases (existing bridge addrs, `--bip*`, `--fixed-cidr*`, link-local IPv6, invalid-ish legacy combos).
- `defaultBridgeIPAMTestCase`: core case schema (`initialBridgeAddrs`, `daemonArgs`, `expStartErr`, `expIPAMConfig`, etc.).
- `testDefaultBridgeIPAM`: reusable harness; runs isolated netns, creates bridge, starts daemon, compares `NetworkInspect(...bridge...)` IPAM config.
- `llGwPlaceholder`: placeholder replaced with runtime kernel-assigned link-local gateway.
- `newHostInL3Seg` / `createBridge`: test isolation + deterministic bridge setup using netlink.
- `TestSwarmNoNftables`: verifies swarm + nftables incompatibility on init/restart.
- `TestDaemonShutsDownQuicklyDespiteEventsConnection`: asserts shutdown under 5s with open events stream.

**Dependencies**
- Internal integration helpers: `internal/testutil`, `internal/testutil/daemon`, `integration/internal/testutils/networking`.
- Linux networking libs: `netlink`, `nlwrap`.
- API/client types: `network`, `swarm`, Docker `client`.
- Assertions/polling/skip: `gotest.tools`.

**Integration role**
- Validates daemon-network initialization logic against real kernel/network namespace behavior, not just unit-level IPAM logic.
- Acts as compatibility guard for historical bridge semantics and startup error paths.

**Risks**
- Timing/network flakiness (`poll.WaitOn`, kernel LL address ordering, 5s shutdown threshold).
- Behavior intentionally preserves legacy inconsistencies (esp. IPv4 fixed-cidr vs subnet mismatch); future refactors can break expected-but-odd outcomes.
- Rootless/remote/Windows exclusions reduce coverage breadth.

**Study notes**
- Key insight: bridge subnet, gateway (`bip`), and alloc range (`fixed-cidr`) are intentionally decoupled in several legacy scenarios.
- IPv6 handling is stricter than IPv4 for invalid fixed-cidr relationships in user-defined bridge cases.
- Netns isolation is essential because iptables/sysctl side effects leak across tests otherwise.

---

## `sources/virtualization-containers/moby/integration/daemon/daemon_test.go`

**Purpose**
- Broad daemon integration suite for config lifecycle, validation, proxy behavior, live-restore semantics, and restart correctness.

**Important symbols/config**
- `TestConfigDaemonID`: `engine-id` precedence/creation persistence across restarts.
- `TestDaemonConfigValidation` and `TestDaemonConfigFeatures`: `dockerd --validate --config-file` output/exit behavior on testdata configs.
- `TestConfigDaemonSeccompProfiles`: seccomp profile resolution via CLI and config file.
- `TestDaemonProxy`: precedence and sanitization across env vars, CLI flags, config file, conflict detection, `SIGHUP` reload; verifies `NoProxy` behavior via failed pulls.
- `TestLiveRestore` + helpers:
  - `testLiveRestoreAutoRemove`: autoremove containers across daemon restart/stop.
  - `testLiveRestoreVolumeReferences`: mount ref restoration for volume/image mounts, including regression `#44422` and bind-mount panic regression `#45898`.
  - `testLiveRestoreUserChainsSetup`: re-insertion of `DOCKER-USER` jump in `FORWARD` after restart.

**Dependencies**
- Docker API client + integration helpers (`container`, `process`, daemon harness).
- `mount`, `containertypes`, `config` packages.
- OS/system tools: `exec.Command`, `iptables` via `icmd`.
- Poll/assert/skip tooling.

**Integration role**
- End-to-end guardrail for daemon operational correctness under restart/reload and real runtime state (containers, mounts, iptables, proxying).
- Ensures security/UX details like credential sanitization in logs and config conflict diagnostics.

**Risks**
- Some tests are environment-sensitive (rootless namespace changes, firewall backend, localhost proxy reachability).
- Parallel subtests + external command usage can create non-determinism.
- Duplicate validation-style coverage (`TestDaemonConfigValidation` and `TestDaemonConfigFeatures`) may drift.

**Study notes**
- Proxy tests are valuable for precedence matrix plus sensitive-data redaction checks.
- Live-restore coverage emphasizes “state continuity” invariants: references, mounts, and network chain ordering after daemon lifecycle events.
- When reading failures, first classify by environment gate (`skip.If`) before assuming product regression.

---

## `sources/virtualization-containers/moby/integration/daemon/default_storage_test.go`

**Purpose**
- Verifies default storage backend selection and backward compatibility during graphdriver/containerd snapshotter transition.

**Important symbols/config**
- `TestDefaultStorageDriver`: with graphdriver env vars cleared, expects default driver-type status `io.containerd.snapshotter.v1`.
- `TestGraphDriverPersistence`: if daemon was started with explicit graphdriver (`overlay2`), restart without explicit setting must remain graphdriver and preserve existing image/container metadata.
- `TestInspectGraphDriverAPIBC`: API compatibility matrix by API version and storage backend:
  - Current API with containerd snapshotter.
  - `v1.51` still exposing expected GraphDriver name (`overlayfs`).
  - Explicit `vfs` graphdriver path.
  - Also validates newer `Storage.RootFS.Snapshot` field behavior.

**Dependencies**
- Docker client APIs (`ImageInspect`, `ContainerInspect`, versioned client).
- `storage` API types and `containertypes`.
- integration daemon harness and assert/skip.

**Integration role**
- Protects migration-era contract: default backend behavior, persistence, and API field compatibility for old/new clients.

**Risks**
- Assertions depend on `DriverStatus[0]` ordering/shape; brittle if status representation changes.
- Uses fixed image/container names (`test-container`) that could conflict in abnormal cleanup scenarios.

**Study notes**
- This file encodes compatibility policy: GraphDriver can be nil for modern snapshotter/current API but still required for older API versions.
- Useful reference when evaluating deprecation impact of graphdriver fields.

---

## `sources/virtualization-containers/moby/integration/daemon/main_test.go`

**Purpose**
- Test suite bootstrap for `integration/daemon`: environment initialization, frozen image prerequisites, shared context setup.

**Important symbols/config**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain` flow:
  1. Starts OTel span.
  2. Builds execution environment via `environment.New`.
  3. Ensures frozen Linux images available via `environment.EnsureFrozenImagesLinux`.
  4. Prints environment details.
  5. Executes tests and reports non-zero status on span.

**Dependencies**
- `internal/testutil/environment`.
- OpenTelemetry (`otel`, `codes`).
- Standard `os`, `testing`, `context`.

**Integration role**
- Centralized preflight used by all daemon integration tests; provides shared `testEnv` feature flags/capabilities and tracing context.

**Risks**
- Uses `panic` on setup failure (hard fail for entire package).
- `os.Exit(code)` bypasses deferred cleanup in `TestMain` scope (intentional but important).
- Span end/status handling is partial on success path (no explicit `span.End()` before `os.Exit`).

**Study notes**
- Any test depending on `testEnv` skips/branches is coupled to this bootstrap correctness.
- Frozen image provisioning is a key hidden dependency for many “StartWithBusybox” style tests.

---

## `sources/virtualization-containers/moby/integration/daemon/migration_test.go`

**Purpose**
- Tests migration from legacy graphdriver storage to containerd snapshotters and validates post-migration image/container usability.

**Important symbols/config**
- `TestMigrateOverlaySnapshotter` / `TestMigrateNativeSnapshotter`: wrapper coverage for (`overlay2`→`overlayfs`) and (`vfs`→`native`).
- `testMigrateSnapshotter`:
  - Sets migration threshold env (`DOCKER_MIGRATE_SNAPSHOTTER_THRESHOLD=200M`) and clears `DOCKER_DRIVER`.
  - Verifies no migration while containers exist.
  - Removes blocking container, restarts with `--feature containerd-migration`, expects driver switch preserving daemon ID/image count.
  - Runs container post-migration to prove operability.
- `TestMigrateSaveLoad`:
  - Migrates, then `ImageSave`→remove images→`ImageLoad`, and runs container to validate roundtrip after migration.

**Dependencies**
- daemon harness, Docker client, integration `container` helper.
- fixtures loader `fixtures/load` for frozen images.
- standard `bytes`/`io`, assert/skip.

**Integration role**
- End-to-end migration safety checks: gating conditions, identity preservation, data usability after backend switch.

**Risks**
- Linux-only; no cross-platform migration confidence.
- Threshold and environment assumptions may diverge from production defaults.
- Migration assertions rely on `Info().Driver` as primary signal; deeper data-plane verification is limited.

**Study notes**
- Explicitly documents migration blocker semantics (active containers prevent migration).
- Good baseline for designing rollback/forward-compat tests around storage backend transitions.

