# Research: sources/virtualization-containers/moby/daemon/logdrivers_windows.go

Source group: `group-032387-bffbe9808b08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/info_unix.go`
- **Purpose:** Populate Unix daemon/system info and version metadata (`docker info`, `docker version`) including runtime/cgroup capability warnings.
- **Important symbols/config:** `fillPlatformInfo`, `fillPlatformVersion`, `runtimeStatus`, `parseInitVersion`, `parseRuntimeVersion`, `parseDefaultRuntimeVersion`, `ociRuntimeFeaturesKey`.
- **Dependencies:** `sysinfo`, daemon `configStore`, containerd client, runtime binaries via `exec.Command`, RootlessKit API client, env vars (`ROOTLESSKIT_STATE_DIR`, `DOCKER_INSECURE_NO_IPTABLES_RAW`).
- **Integration role:** Central data path for platform diagnostics and warning surfacing in API responses; also emits runtime feature JSON in status map.
- **Risks:** External command output parsing is format-sensitive; version calls can fail silently into warnings; rootless/cgroup warnings are policy-sensitive; runtime feature marshal failures are logged only.
- **Study notes:** Distinguish fatal vs non-fatal: context cancellation/deadline is propagated, many probe failures are downgraded to warnings.

### `sources/virtualization-containers/moby/daemon/info_unix_test.go`
- **Purpose:** Unit coverage for parsing helpers of init/runtime `--version` outputs.
- **Important symbols/config:** `TestParseInitVersion`, `TestParseRuntimeVersion`.
- **Dependencies:** `gotest.tools` assertions.
- **Integration role:** Guards parsing tolerance for partial/legacy outputs.
- **Risks:** Tests assert very loose error content (`ErrorContains(err, "")`), so they validate presence of error, not quality.
- **Study notes:** Edge cases include commit-only outputs and malformed prefixes.

### `sources/virtualization-containers/moby/daemon/info_windows.go`
- **Purpose:** Windows stubs for info/version platform hooks.
- **Important symbols/config:** `fillPlatformInfo`, `fillPlatformVersion`, `Rootless`, `noNewPrivileges` return no-op/false.
- **Dependencies:** system/config/sysinfo types.
- **Integration role:** Satisfies daemon interface parity on Windows while Unix handles real logic.
- **Risks:** Any feature added to shared callers must tolerate these no-op implementations.
- **Study notes:** Good marker for platform divergence boundary.

### `sources/virtualization-containers/moby/daemon/inspect.go`
- **Purpose:** Build container and exec inspect responses.
- **Important symbols/config:** `ContainerInspect`, `containerInspect`, `getInspectData`, `ContainerExecInspect`.
- **Dependencies:** container store, image service layer sizing, link index, snapshotter mode, network settings types.
- **Integration role:** API backend for `docker inspect` (container/exec), including compatibility handling (MAC migration).
- **Risks:** Locking and shallow/deep copy choices can race if missed; RWLayer nil treated as system error unless dead; snapshotter/non-snapshotter storage shape differs.
- **Study notes:** Carefully separates data collection under lock from size calculation outside lock.

### `sources/virtualization-containers/moby/daemon/inspect_test.go`
- **Purpose:** Regression tests for inspect behavior around missing RW layer and basic inspect data path.
- **Important symbols/config:** `TestGetInspectData`, `TestContainerInspect`.
- **Dependencies:** minimal fake daemon/container wiring.
- **Integration role:** Ensures dead container tolerates missing graphdriver metadata.
- **Risks:** Coverage is narrow; snapshotter path skipped.
- **Study notes:** Encodes expected error string for nil `RWLayer`.

### `sources/virtualization-containers/moby/daemon/keys.go`
- **Purpose:** Linux keyring sysctl tuning for root key limits.
- **Important symbols/config:** `modifyRootKeyLimit`, `setRootKeyLimit`, constants for `/proc/sys/kernel/keys/*`.
- **Dependencies:** procfs writable sysctls.
- **Integration role:** Startup/system prep hardening to prevent key exhaustion issues.
- **Risks:** Requires permissions and mutable procfs; write failures bubble up.
- **Study notes:** Enforces 1,000,000 keys and `maxbytes = keys * 25`.

### `sources/virtualization-containers/moby/daemon/keys_unsupported.go`
- **Purpose:** Non-Linux no-op for key limit modification.
- **Important symbols/config:** `modifyRootKeyLimit` returns nil.
- **Dependencies:** none.
- **Integration role:** Platform compatibility stub.
- **Risks:** Callers may assume behavior occurred; on non-Linux it never does.
- **Study notes:** Build-tag separation keeps Linux-only sysctl logic isolated.

### `sources/virtualization-containers/moby/daemon/kill.go`
- **Purpose:** Container signal handling (`kill`, graceful signal, forced termination fallback).
- **Important symbols/config:** `ContainerKill`, `killWithSignal`, `Kill`, `killPossiblyDeadProcess`, `errNoSuchProcess`.
- **Dependencies:** container task API, restart/paused state flags, container wait channels, event logging.
- **Integration role:** Core lifecycle control and manual-stop bookkeeping.
- **Risks:** Async cleanup goroutine on NotFound path is race-sensitive; pause/unpause logic tied to StopSignal semantics; windows wait timeout special-cased.
- **Study notes:** `SIGKILL` path is stronger (kill + wait + direct process kill fallback).

### `sources/virtualization-containers/moby/daemon/licensing.go`
- **Purpose:** Populate product license in system info.
- **Important symbols/config:** `fillLicense`, `dockerversion.DefaultProductLicense`.
- **Dependencies:** `dockerversion`.
- **Integration role:** API metadata field population.
- **Risks:** None significant; static assignment.
- **Study notes:** Minimal shim, useful for edition branding/tests.

### `sources/virtualization-containers/moby/daemon/licensing_test.go`
- **Purpose:** Validate license field is set from default.
- **Important symbols/config:** `TestFillLicense`.
- **Dependencies:** `dockerversion`.
- **Integration role:** Prevents accidental unset/override regressions.
- **Risks:** Single-assert, low complexity.
- **Study notes:** Uses concrete daemon struct instantiation only.

### `sources/virtualization-containers/moby/daemon/links.go`
- **Purpose:** Maintain legacy container link graph (parent/alias/child and reverse index).
- **Important symbols/config:** `linkIndex`, `link`, `unlink`, `children`, `parents`, `delete`.
- **Dependencies:** container pointers as map keys, mutex synchronization.
- **Integration role:** Supports inspect/link alias exposure and legacy linking semantics.
- **Risks:** `children()` returns internal map without copying (external mutation/race hazard if misused); pointer identity ties lifecycle correctness.
- **Study notes:** Reverse index tracks alias sets per parent-child for parent lookup.

### `sources/virtualization-containers/moby/daemon/list.go`
- **Purpose:** Implement container listing/filtering (`docker ps`) with scalable concurrent summary enrichment.
- **Important symbols/config:** `Containers`, `foldFilter`, `includeContainerInList`, `filterByNameIDMatches`, `populateImageFilterByParents`.
- **Dependencies:** filter args API, container snapshot DB, image service, errgroup, network/port parsing.
- **Integration role:** Main list backend with semantics for name/id/status/health/volume/network/ancestor/publish/expose/is-task/before/since.
- **Risks:** Many filter interactions; ordering/index logic depends on mutable `filter.idx`; recursive ancestor traversal could be expensive on deep graphs.
- **Study notes:** Worker count is `max(log2(n),1)`; refreshes displayed image ref to stable image ID when tag moved.

### `sources/virtualization-containers/moby/daemon/list_test.go`
- **Purpose:** Coverage for list behavior: ordering, filters, limit handling, invalid filters.
- **Important symbols/config:** `setupContainerWithName`, `TestContainerList*`.
- **Dependencies:** temp filesystem, view DB, UUID/digest generation.
- **Integration role:** Guards user-visible `ps` behavior and regression around name regex with `/` prefix.
- **Risks:** Focuses on subset of filters; relies on timestamp spacing for deterministic sorting.
- **Study notes:** Explicitly validates both `name` and `/name` forms.

### `sources/virtualization-containers/moby/daemon/list_unix.go`
- **Purpose:** Unix isolation-filter helper no-op.
- **Important symbols/config:** `excludeByIsolation` returns include.
- **Dependencies:** none beyond snapshot type.
- **Integration role:** Keeps shared list pipeline platform-neutral.
- **Risks:** None.
- **Study notes:** Isolation filtering is Windows-only concept.

### `sources/virtualization-containers/moby/daemon/list_windows.go`
- **Purpose:** Windows-specific `isolation` filter evaluation for list.
- **Important symbols/config:** `excludeByIsolation`.
- **Dependencies:** `container.HostConfig.Isolation`.
- **Integration role:** Enables `docker ps --filter isolation=...` on Windows.
- **Risks:** Defaults empty isolation to `"default"`; mismatched casing handled by lowercasing.
- **Study notes:** Hook is called from shared `includeContainerInList`.

### `sources/virtualization-containers/moby/daemon/logdrivers_linux.go`
- **Purpose:** Side-effect imports to register Linux log drivers.
- **Important symbols/config:** blank imports (`awslogs`, `journald`, `local`, etc.).
- **Dependencies:** init registration in logger packages.
- **Integration role:** Ensures driver availability in factory without explicit runtime references.
- **Risks:** Build-tag/packaging omissions silently remove drivers.
- **Study notes:** `cache` loggerutils included for read/caching behavior.

### `sources/virtualization-containers/moby/daemon/logdrivers_windows.go`
- **Purpose:** Side-effect imports to register Windows log drivers.
- **Important symbols/config:** includes `etwlogs`; excludes `journald/local`.
- **Dependencies:** logger package init.
- **Integration role:** Platform-specific driver matrix.
- **Risks:** Same as Linux variant.
- **Study notes:** Driver set differs by OS capabilities.

### `sources/virtualization-containers/moby/daemon/logs.go`
- **Purpose:** Stream container logs, manage logger lifecycle, merge/validate logging config.
- **Important symbols/config:** `ContainerLogs`, `getLogger`, `mergeAndVerifyLogConfig`, `defaultLogConfig`.
- **Dependencies:** tracing, logger interfaces (`LogReader`), container state/host log config.
- **Integration role:** API backend for `docker logs` and config normalization for create/start flows.
- **Risks:** Goroutine/channel behavior must avoid blocking; follow mode disabled when logger is newly created; parse of `Tail` falls back to `-1`.
- **Study notes:** Returns no further errors after stream starts; errors are sent as `LogMessage.Err`.

### `sources/virtualization-containers/moby/daemon/logs_test.go`
- **Purpose:** Smoke test that nil/empty log config map merges without panic/error.
- **Important symbols/config:** `TestMergeAndVerifyLogConfigNilConfig`.
- **Dependencies:** daemon default log config.
- **Integration role:** Regression for nil map handling.
- **Risks:** Very narrow coverage.
- **Study notes:** Validates path where container uses daemon default type.

### `sources/virtualization-containers/moby/daemon/migration.go`
- **Purpose:** Migrate/deduce container platform metadata during upgrade/load.
- **Important symbols/config:** `migrateContainerOS`, `deduceContainerPlatform`, `daemonPlatformReader`.
- **Dependencies:** image service, containerd content store, OCI manifest/config JSON, multierror join.
- **Integration role:** Bridges old `ctr.OS`/missing platform data to `ImagePlatform`.
- **Risks:** Deduction may choose host-preferred manifest when multi-platform image ID is ambiguous; malformed platform data aggregates errors.
- **Study notes:** Priority: manifest platform > manifest config > image lookup > fallback to deprecated `ctr.OS` in caller.

### `sources/virtualization-containers/moby/daemon/migration_test.go`
- **Purpose:** Validate platform migration precedence and fallback scenarios.
- **Important symbols/config:** `mockPlatformReader`, `TestContainerMigrateOS`.
- **Dependencies:** fake platform mapping keyed by image IDs/digests.
- **Integration role:** Encodes expected migration semantics across graphdriver/containerd cases.
- **Risks:** Mock behavior simplifies real image store selection quirks.
- **Study notes:** Explicitly documents surprising multiplatform fallback behavior.

### `sources/virtualization-containers/moby/daemon/monitor.go`
- **Purpose:** Handle containerd lifecycle events (start/exit/oom/pause/resume), restart policy, metrics/events, auto-remove.
- **Important symbols/config:** `ProcessEvent`, `handleContainerExit`, `shouldIgnoreExitEventWithLock`, `autoRemove`, `setStateCounter`.
- **Dependencies:** container state/task APIs, restart manager, health monitor, metrics, event system, containerd status.
- **Integration role:** Core runtime reconciliation loop between containerd events and daemon state machine.
- **Risks:** High concurrency complexity; duplicate exit detection correctness is critical; async restart path can fail and must checkpoint state carefully.
- **Study notes:** Duplicate exit handling relies on task status, not event timestamps (clock skew rationale documented).

### `sources/virtualization-containers/moby/daemon/mounts.go`
- **Purpose:** Restore/remove container mount points and related volume/image-layer resources.
- **Important symbols/config:** `prepareMountPoints`, `removeMountPoints`.
- **Dependencies:** volume service, image service layer APIs, mount point metadata.
- **Integration role:** Lifecycle cleanup and live-restore path for mounted assets.
- **Risks:** Aggregates partial failures; image layer missing yields explicit errors; in-use volume removal intentionally ignored.
- **Study notes:** For live containers, volume `LiveRestore` is attempted per mount.

### `sources/virtualization-containers/moby/daemon/names.go`
- **Purpose:** Generate/reserve/release container names and IDs; enforce naming rules.
- **Important symbols/config:** `registerName`, `generateIDAndName`, `reserveName`, `generateAndReserveName`.
- **Dependencies:** name regex from `daemon/names`, replica DB name reservation, random name generator.
- **Integration role:** Identity allocation during create/load, conflict reporting.
- **Risks:** Name conflict lookup path assumes reservation DB consistency; ID-prefix conflict TODO remains.
- **Study notes:** Auto-name retries random names up to 6 attempts, then falls back to truncated ID.

### `sources/virtualization-containers/moby/daemon/network.go`
- **Purpose:** Network CRUD, ingress orchestration, network listing/inspection, endpoint option construction, IPAM validation, plugin refcounting.
- **Important symbols/config:** `FindNetwork`, `createNetwork`, `deleteNetwork`, `validateIpamConfig`, `buildCreateEndpointOptions`, `buildPortsRelatedCreateEndpointOptions`, `buildNetworkResource`.
- **Dependencies:** libnetwork controller, cluster provider, plugin store, IPAM/driver APIs, network/filter types.
- **Integration role:** Central daemon networking control plane for local + swarm-managed networks.
- **Risks:** Large surface area with many mode branches (agent/overlay/default opts/IPv4/IPv6); ingress job globals serialize operations and can become bottleneck; IPAM validation compatibility exceptions for agent networks are nuanced.
- **Study notes:** `createNetwork` merges daemon default network opts unless `ConfigFrom` used; explicit fields remove conflicting default opts for inspect clarity.

### `sources/virtualization-containers/moby/daemon/network_test.go`
- **Purpose:** Validate IPAM config validation error composition and IPv6-disabled behavior.
- **Important symbols/config:** `TestValidateIPAM`.
- **Dependencies:** `netip` parsing and error containment assertions.
- **Integration role:** Regression protection for network creation input checks.
- **Risks:** Asserts string fragments, so message text changes can break tests.
- **Study notes:** Includes regression case where IPv6 subnet is ignored when IPv6 disabled.

### `sources/virtualization-containers/moby/daemon/network_windows.go`
- **Purpose:** Windows endpoint lookup helper by container name.
- **Important symbols/config:** `getEndpointInNetwork`.
- **Dependencies:** libnetwork endpoint naming conventions.
- **Integration role:** Used in Windows OCI spec building to attach HNS endpoints.
- **Risks:** Depends on trimmed `/name` matching endpoint naming.
- **Study notes:** Thin adapter for platform naming differences.

### `sources/virtualization-containers/moby/daemon/oci_linux.go`
- **Purpose:** Build Linux OCI runtime spec with namespaces, mounts, devices, cgroups, security labels/profiles, resources, sysctls, user, rootless modes.
- **Important symbols/config:** `createSpec`, `WithNamespaces`, `withMounts`, `withCgroups`, `WithDevices`, `WithResources`, `WithCapabilities`, `withCommonOptions`, `mergeUlimits`.
- **Dependencies:** containerd OCI opt framework, runtime-spec types, user/group lookup, mountinfo/mount flags, apparmor/selinux/seccomp helpers, daemon/image/network state.
- **Integration role:** Core translation from Docker HostConfig/Config into runtime-executable OCI spec.
- **Risks:** Very high complexity and privilege-sensitive behavior; mount propagation and read-only recursion compatibility paths are subtle; namespace-sharing can overwrite userns path silently (known FIXME).
- **Study notes:** Option ordering matters (e.g., `WithUser` before CDI device injection); rootless/rootful-in-rootless paths are explicitly separated.

### `sources/virtualization-containers/moby/daemon/oci_linux_test.go`
- **Purpose:** Regression/behavior tests around OCI spec creation details (CDI gids, shm mount semantics, sysctl precedence, resource defaults).
- **Important symbols/config:** `setupFakeDaemon`, `TestCreateSpecPreservesCDIAdditionalGIDs`, `TestSysctlOverride`, `TestIpcPrivateVsReadonly`.
- **Dependencies:** real/root-required operations for some tests, fake image service, libnetwork controller.
- **Integration role:** Guards fragile spec-building edge cases.
- **Risks:** Some tests require root and can be skipped; hacky cleanup hints prior mount-leak issues.
- **Study notes:** Confirms explicit HostConfig sysctls override implicit defaults.

### `sources/virtualization-containers/moby/daemon/oci_opts.go`
- **Purpose:** Small OCI option helper for console size.
- **Important symbols/config:** `WithConsoleSize`.
- **Dependencies:** container HostConfig dimensions, runtime-spec `Box`.
- **Integration role:** Reusable spec option used by Linux/Windows spec builders.
- **Risks:** Assumes `ConsoleSize` indexed array exists.
- **Study notes:** Only sets field when either dimension > 0.

### `sources/virtualization-containers/moby/daemon/oci_utils.go`
- **Purpose:** Set Linux domain name via sysctl in OCI spec.
- **Important symbols/config:** `setLinuxDomainname`.
- **Dependencies:** runtime-spec Linux sysctl map.
- **Integration role:** Shared utility invoked during spec build.
- **Risks:** Relies on kernel sysctl path rather than dedicated OCI field.
- **Study notes:** Initializes `s.Linux` and map defensively.

### `sources/virtualization-containers/moby/daemon/oci_windows.go`
- **Purpose:** Build Windows OCI spec, including networking endpoints, layer paths, credential spec loading, Windows resource limits, device mappings.
- **Important symbols/config:** `createSpec`, `createSpecWindowsFields`, `setWindowsCredentialSpec`, `setupWindowsDevices`, `setResourcesInSpec`, `readCredentialSpecFile/Registry`.
- **Dependencies:** HCS shim, Windows registry APIs, libnetwork endpoint metadata, image service, security options parsing.
- **Integration role:** Windows counterpart to Linux spec generation and container setup.
- **Risks:** Credential spec parsing must prevent path traversal/invalid schemes; depends on libnetwork driver info keys (`hnsid`, `GW_INFO`); containerd mount backing-device discovery is implementation-fragile.
- **Study notes:** Supports `credentialspec=` schemes: `file`, `registry`, `config` (swarm-only), `raw`.

### `sources/virtualization-containers/moby/daemon/oci_windows_test.go`
- **Purpose:** Extensive tests for credential-spec parsing/validation and Windows device mapping parsing.
- **Important symbols/config:** `TestSetWindowsCredentialSpecInSpec`, `TestSetupWindowsDevices`, mock `registryOpenKeyFunc`.
- **Dependencies:** temp dirs/files, dummy registry key, swarm dependency manager for `config://`.
- **Integration role:** Hardens security-option input handling and Windows device syntax behavior.
- **Risks:** String-based error assertions; mock-based coverage may miss OS-specific runtime nuances.
- **Study notes:** Includes checks for absolute path rejection and directory escape rejection on `file://`.

### `sources/virtualization-containers/moby/daemon/pause.go`
- **Purpose:** Pause container task and checkpoint state.
- **Important symbols/config:** `ContainerPause`, `containerPause`.
- **Dependencies:** running task API, health monitor update, events, state checkpoint.
- **Integration role:** Lifecycle state transition for pause action.
- **Risks:** Must hold lock and validate non-restarting/non-paused states to avoid invalid transitions.
- **Study notes:** Checkpoint failures are warning-only after successful pause.

### `sources/virtualization-containers/moby/daemon/prune.go`
- **Purpose:** Implement container and network prune flows with filter validation and cancellation awareness.
- **Important symbols/config:** `ContainerPrune`, `NetworkPrune`, `clusterNetworkPrune`, `localNetworkPrune`, `getUntilFromPruneFilters`, `matchLabels`.
- **Dependencies:** filter args, timestamp parser, cluster APIs, net controller, prune-running atomic guard.
- **Integration role:** Garbage-collection endpoints for unused resources.
- **Risks:** Single global prune lock means container/network prune are mutually exclusive; cluster network in-use detection depends on regex parsing error text.
- **Study notes:** Container prune includes optional layer-size accounting (informational, tolerant of failures).

### `sources/virtualization-containers/moby/daemon/reload.go`
- **Purpose:** Transactional daemon config reload with two-phase commit/rollback hooks.
- **Important symbols/config:** `Reload`, `reloadTxn`, `reload*` functions (debug, concurrency, registry, features, NRI, etc.), `marshalAttributeSlice`.
- **Dependencies:** `copystructure` deep copy, registry service replace config callback, image service update, net controller diagnostics, NRI prepare reload.
- **Integration role:** Live config mutation path with side-effect staging and event attribution.
- **Risks:** `reloadTxn.OnRollback` appears buggy (`append` target is `onCommit`), likely rollback callbacks not registered correctly; stale `copystructure` dependency required custom copier for `netip.Addr`.
- **Study notes:** Reload applies all fallible steps to copied config before atomic store swap.

### `sources/virtualization-containers/moby/daemon/reload_test.go`
- **Purpose:** Validate reload behavior for labels, mirrors, insecure registries, diagnostic port toggling, and DNS/netip copy correctness.
- **Important symbols/config:** `TestCopystructureNetipAddr`, `TestDaemonReload*`.
- **Dependencies:** image/registry services, optional root for diagnostic-port test, net controller init.
- **Integration role:** Regression safety for live reload semantics and config preservation.
- **Risks:** Some tests are integration-heavy and environment-sensitive (root, networking).
- **Study notes:** Confirms DNS/HostGatewayIPs survive reload due to netip custom copier.

### `sources/virtualization-containers/moby/daemon/reload_unix.go`
- **Purpose:** Unix-specific reload of runtime/shm/ipc/cgroupns settings and runtime setup.
- **Important symbols/config:** `reloadPlatform`, `setupRuntimes`, attributes population.
- **Dependencies:** daemon `config.Config`, runtime setup path.
- **Integration role:** Platform extension hook invoked by generic reload pipeline.
- **Risks:** Runtime reconfiguration failures abort entire reload transaction.
- **Study notes:** Applies explicit conf values and rebuilds runtime registry in `newCfg`.

### `sources/virtualization-containers/moby/daemon/reload_windows.go`
- **Purpose:** Windows platform reload stub.
- **Important symbols/config:** `reloadPlatform` returns nil.
- **Dependencies:** config type only.
- **Integration role:** Placeholder to satisfy shared reload flow.
- **Risks:** Windows runtime-specific reload knobs currently absent.
- **Study notes:** Any future Windows reload fields should land here.

