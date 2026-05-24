# Research: sources/virtualization-containers/runc/libcontainer/intelrdt/monitoring_test.go

Source group: `group-037039-30767017c14f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/cmt.go`
- Purpose: exposes CMT (cache monitoring technology) enablement and reads per-NUMA `llc_occupancy` counters.
- Important symbols/config:
  - `cmtEnabled` global flag.
  - `IsCMTEnabled()` triggers lazy feature detection via `featuresInit()`.
  - `getCMTNumaNodeStats(numaPath)` conditionally reads `llc_occupancy` if `enabledMonFeatures.llcOccupancy` is set.
- Dependencies: `featuresInit`, `enabledMonFeatures`, `getIntelRdtParamUint`, `CMTNumaNodeStats`.
- Integration role: used by monitoring aggregation (`getMonitoringStats`) and eventually `Manager.GetStats`.
- Risks:
  - Global feature flags are process-global mutable state (test coupling, race potential if changed outside init path).
  - Any missing/invalid `llc_occupancy` file fails the whole stats read.
- Study notes: behavior is intentionally feature-gated; no fallback/default sampling when feature file is absent.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/cmt_test.go`
- Purpose: validates CMT per-NUMA read path and value mapping.
- Important symbols/config:
  - `mockResctrlL3_MON` test fixture creates `mon_data/mon_l3_*` directories/files.
  - Test toggles `enabledMonFeatures.llcOccupancy = true` to activate reads.
  - `checkCMTStatCorrection` validates exact `LLCOccupancy`.
- Dependencies: fixture from `monitoring_test.go`, `getCMTNumaNodeStats`.
- Integration role: unit coverage for CMT leaf reader, independent from full `Manager.GetStats`.
- Risks:
  - Mutates global feature state without reset, potentially affecting other tests if ordering changes.
- Study notes: test title says “Gather mbm” though testing CMT; minor naming inconsistency.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/intelrdt.go`
- Purpose: core Intel RDT manager for discovery, apply/set/destroy lifecycle, and stats collection from `resctrl`.
- Important symbols/config:
  - `Manager` fields: config/id/path/mutex/cleanup flag.
  - Global feature flags: `catEnabled`, `mbaEnabled`, `mbmEnabled`, `cmtEnabled`.
  - Lazy singletons:
    - `root` (`sync.OnceValues`) resolves mountpoint (`/sys/fs/resctrl` or discovered `resctrl` mount).
    - `featuresInit` (`sync.OnceFunc`) probes `info/L3`, `info/MB`, `info/L3_MON` and `mon_features`.
  - I/O helpers: `getIntelRdtParamUint`, `getIntelRdtParamString`.
  - Lifecycle:
    - `NewManager` chooses CLOS path (default `id` or `ClosID`) via `securejoin`.
    - `Apply` creates CLOS, writes `tasks`, optionally creates MON group and writes MON `tasks`.
    - `Set` writes composed schemata from `L3CacheSchema`, `MemBwSchema`, `Schemata`.
    - `Destroy` cleanup depends on `ClosID` ownership and `shouldCleanupDir`.
    - `GetStats` reads root/container schemata, feature-specific info, and monitoring stats.
- Dependencies:
  - External: `github.com/cyphar/filepath-securejoin`, `github.com/moby/sys/mountinfo`, `golang.org/x/sys/unix`, `github.com/opencontainers/cgroups/fscommon`, `configs`.
  - Internal: monitoring, mbm/cmt readers, stats structs.
- Integration role: boundary between OCI config (`configs.IntelRdt`) and Linux `resctrl` filesystem behavior.
- Risks:
  - Extensive global state + once-caching can make dynamic environment changes invisible after first probe.
  - `GetStats` string matching uses `strings.Contains("L3"/"MB")`, which could overmatch noncanonical schemata labels.
  - `Destroy` requires directories to be empty; lingering `tasks`/files cause remove failures.
  - Error wrapping with `last_cmd_status` depends on resctrl support and readable status file.
- Study notes:
  - Good security posture for path construction (`SecureJoin`) when auto-building path.
  - Explicit TODO exists for validating requested schemata against pre-existing `ClosID`.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/intelrdt_test.go`
- Purpose: verifies schemata writing, apply semantics, and destroy ownership rules.
- Important symbols/config:
  - `TestIntelRdtSet`: table-driven coverage for combinations of `L3CacheSchema`, `MemBwSchema`, `Schemata`; checks line order.
  - `TestApply`: validates pre-existing CLOS requirement when only `ClosID` is used, CLOS creation when schema provided, monitoring group creation.
  - `TestDestroy`: validates cleanup behavior for per-container vs pre-existing CLOS, and MON subgroup cleanup.
- Dependencies: `fakeRoot`, file helper functions, `configs.IntelRdt`.
- Integration role: regression net for lifecycle logic in `Manager`.
- Risks:
  - Assertions depend on test-managed fake fs semantics, not kernel resctrl constraints.
  - Some global vars (`root`) are overridden in tests; safe only with cleanup discipline.
- Study notes: tests encode critical ownership policy: explicit `ClosID` means “externally managed,” avoid deleting base CLOS.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/mbm.go`
- Purpose: exposes MBM enablement and reads per-NUMA MBM counters.
- Important symbols/config:
  - `mbmEnabled` global flag.
  - `IsMBMEnabled()` triggers `featuresInit`.
  - `getMBMNumaNodeStats` conditionally reads `mbm_total_bytes` and `mbm_local_bytes` per enabled monitor feature bits.
- Dependencies: `featuresInit`, `enabledMonFeatures`, `getIntelRdtParamUint`, `MBMNumaNodeStats`.
- Integration role: called by monitoring aggregation in `getMonitoringStats`.
- Risks:
  - Same global mutable-state/testing concerns as CMT.
  - Missing one MBM file causes whole stats path to error.
- Study notes: selective field population allows partial feature support (e.g., only total bytes).

## `sources/virtualization-containers/runc/libcontainer/intelrdt/mbm_test.go`
- Purpose: validates MBM per-NUMA stats extraction.
- Important symbols/config:
  - Enables both MBM feature flags.
  - Uses shared `mockResctrlL3_MON` fixture.
  - `checkMBMStatCorrection` checks total/local counters exactly.
- Dependencies: `getMBMNumaNodeStats`, monitoring test fixture.
- Integration role: unit coverage for MBM leaf parser.
- Risks:
  - Global feature flags modified without reset.
- Study notes: mirrors CMT test structure, helping consistency across monitoring feature readers.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/monitoring.go`
- Purpose: parses monitoring capabilities and aggregates per-NUMA monitoring data.
- Important symbols/config:
  - `enabledMonFeatures` global struct (`mbmTotalBytes`, `mbmLocalBytes`, `llcOccupancy`).
  - `getMonFeatures(root)` reads `info/L3_MON/mon_features`.
  - `parseMonFeatures(reader)` sets known flags; unknown lines emit `logrus.Warnf`.
  - `getMonitoringStats(containerPath, stats)` reads `mon_data/*` directories and appends MBM/CMT stats if enabled.
- Dependencies: filesystem (`os`, `filepath`), logging (`logrus`), MBM/CMT helper readers.
- Integration role: glue between feature detection and `Stats` payload assembly in `Manager.GetStats`.
- Risks:
  - Directory iteration order from `os.ReadDir` can vary; output slice ordering is not normalized.
  - `stats.MBMStats` / `stats.CMTStats` are always set (possibly empty), which affects downstream JSON expectations.
  - Unknown monitor features are only logged, never exposed structurally.
- Study notes: feature parsing is line-based exact match, so any formatting change in kernel file would matter.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/monitoring_test.go`
- Purpose: tests monitor feature parsing, fixture creation, and integrated monitoring stats collection.
- Important symbols/config:
  - `TestParseMonFeatures` covers full and empty feature lists.
  - `mockResctrlL3_MON` builds temp `mon_data/mon_l3_*` with numeric files.
  - `TestGetMonitoringStats` sets global enable flags and verifies MBM+CMT outputs across nodes.
- Dependencies: `parseMonFeatures`, `getMonitoringStats`, MBM/CMT check helpers.
- Integration role: validates the feature-to-stats pipeline independent of `Manager`.
- Risks:
  - Heavy reliance on global flags; no cleanup/reset may leak state between tests.
- Study notes: fixture helper is reused by MBM/CMT unit tests, making it a central test utility.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/stats.go`
- Purpose: defines exported stats/info data model for Intel RDT.
- Important symbols/config:
  - `L3CacheInfo`, `MemBwInfo`: read-only hardware/control metadata.
  - `MBMNumaNodeStats`, `CMTNumaNodeStats`: per-NUMA counters.
  - `Stats`: combined schema strings, info blocks, and monitoring slices (as pointers).
  - `newStats()` returns empty struct pointer.
- Dependencies: consumed by manager and monitoring code; JSON tags define API shape.
- Integration role: serialization boundary for runtime/container metrics consumers.
- Risks:
  - Pointer-to-slice fields can create subtle nil vs empty semantics for clients.
- Study notes: includes both legacy schema fields (`L3CacheSchema`, `MemBwSchema`) and full `Schemata` list for richer reporting.

## `sources/virtualization-containers/runc/libcontainer/intelrdt/util_test.go`
- Purpose: test utility to override resctrl root resolution.
- Important symbols/config:
  - `fakeRoot(t)` creates temp `resctrl` dir and replaces package-global `root` function.
  - `t.Cleanup` restores original `root`.
- Dependencies: used by multiple tests needing deterministic filesystem root.
- Integration role: isolates tests from host mount state and avoids real `resctrl` interaction.
- Risks:
  - Overriding global function is powerful; parallel tests in same package could interfere if not carefully scoped.
- Study notes: comment clarifies behavior: once fake set, `Root()` effectively points to test path during that test’s lifetime.

