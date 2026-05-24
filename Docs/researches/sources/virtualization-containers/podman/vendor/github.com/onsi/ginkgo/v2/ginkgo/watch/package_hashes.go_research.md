# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/package_hashes.go

Source group: `group-035389-65acf73ad3f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/delta.go`
- **Purpose:** Defines the `Delta` result model for watch polling cycles and ordering logic for changed suites.
- **Important symbols/config:**  
  - `Delta` holds `ModifiedPackages`, `NewSuites`, `RemovedSuites`, and internal `modifiedSuites`.  
  - `DescendingByDelta` implements `sort.Interface` using `Suite.Delta()` descending.
  - `ModifiedSuites()` sorts in place before returning.
- **Dependencies:** Go stdlib `sort`; local `Suite` type.
- **Integration role:** Consumed by watch loop to decide execution order (most changed/urgent first).
- **Risks:** In-place sort mutates shared slice; callers must not assume stable original ordering.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/delta_tracker.go`
- **Purpose:** Maintains long-lived watch state across polling cycles and computes suite-level deltas.
- **Important symbols/config:**  
  - `DeltaTracker` fields: `maxDepth`, `watchRegExp`, `suites`, `packageHashes`.  
  - `Delta(...)` detects modified packages, removed suites, and newly discovered suites.  
  - `WillRun(...)` marks suite run time and refreshes dependency graph.
- **Dependencies:** `regexp`, `fmt`, `internal.TestSuites/TestSuite`, `PackageHashes`, `Suite`.
- **Integration role:** Core coordinator between suite discovery, dependency hashing, and execution scheduling.
- **Risks:**  
  - Removed suites are reported but not explicitly deleted from `d.suites` here.  
  - `WillRun` errors on unknown suite path; watch loop currently ignores returned error.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/dependencies.go`
- **Purpose:** Builds transitive package dependency map up to configured depth for each suite.
- **Important symbols/config:**  
  - `Dependencies.deps map[path]depth`.  
  - `NewDependencies(path, maxDepth)` seeds direct imports/tests, expands BFS-like by depth, early-stops on no growth.  
  - Filters out GOROOT packages and most Ginkgo/Gomega internals (`matchesGinkgoOrGomega`), except integration path.
- **Dependencies:** `go/build`, `strings`.
- **Integration role:** Feeds `Suite.Delta()` weighting and which package hashes should be tracked.
- **Risks:**  
  - Uses `build.Import/ImportDir` (environment-dependent, can fail with modules/workspaces edge cases).  
  - Error handling in deeper traversal is `println`, not structured logging/propagation.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/package_hash.go`
- **Purpose:** Tracks coarse file-state hash and modification times for one package directory.
- **Important symbols/config:**  
  - `PackageHash` stores code/test hash strings, mod times, deletion flag, path, and `watchRegExp`.  
  - `CheckForChanges()` recomputes and updates timestamps when hashes differ or directory disappears.  
  - `computeHashes()` classifies `_test.go` vs watched code files; hidden/underscore-prefixed files ignored.
- **Dependencies:** `os`, `regexp`, `strings`, `time`, `fmt`.
- **Integration role:** Lowest-level change detector used by `PackageHashes` and suite delta calculations.
- **Risks:**  
  - Hash is metadata-based (`name/size/mtime`), not content hash; possible false negatives/positives on odd FS behaviors.  
  - Directory read/info failures are mostly skipped silently.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/package_hashes.go`
- **Purpose:** Shared concurrent registry of `PackageHash` objects plus lifecycle pruning.
- **Important symbols/config:**  
  - `PackageHashes map[string]*PackageHash` guarded by `sync.Mutex`.  
  - `Add/Get` normalize to absolute paths and optionally mark usage.  
  - `StartTrackingUsage` + `StopTrackingUsageAndPrune` removes no-longer-referenced packages.
- **Dependencies:** `path/filepath`, `regexp`, `sync`.
- **Integration role:** Cross-suite cache preventing duplicate hash trackers and enabling pruning as suite set changes.
- **Risks:**  
  - `filepath.Abs` errors ignored.  
  - `Get` can return `nil` if path missing; callers assume presence.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/suite.go`
- **Purpose:** Represents a watchable test suite with runtime state and dependency-aware change scoring.
- **Important symbols/config:**  
  - `Suite` fields: underlying `internal.TestSuite`, last `RunTime`, `Dependencies`, shared hash registry.  
  - `NewSuite` computes deps and registers package hashes for suite + dependencies.  
  - `Delta()` weights direct suite package heavily (`*1000`) and discounts dependency impact by depth (`1/(depth+1)`).  
  - `MarkAsRunAndRecomputedDependencies` resets baseline after run.
- **Dependencies:** `fmt`, `math`, `time`, `internal`.
- **Integration role:** Encapsulates “should run” priority signal used for scheduling.
- **Risks:**  
  - Large direct-package multiplier dominates ordering by design; may starve deeper dependency-only changes.  
  - `dt()` assumes `Get(packagePath)` is non-nil.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/ginkgo/v2/ginkgo/watch/watch_command.go`
- **Purpose:** Implements `ginkgo watch` CLI command, polling loop, and compile/run orchestration.
- **Important symbols/config:**  
  - `BuildWatchCommand()` wires configs/flags and command handler.  
  - `SpecWatcher.WatchSpecs(...)` finds suites, builds `DeltaTracker`, polls every second, reacts to new/modified suites, runs tests, finalizes reports/profiles.  
  - `computeSuccinctMode` auto-toggles succinct reporter mode by suite count unless explicitly set.  
  - `updateSeed` randomizes seed each cycle unless user fixed `--seed`.
- **Dependencies:** Ginkgo internal packages (`command`, `internal`, `types`, `formatter`, `interrupt_handler`), stdlib `fmt/regexp/time`.
- **Integration role:** Entry point tying together suite discovery, change detection, execution, reporting, and interrupt handling.
- **Risks:**  
  - Polling ticker has fixed 1s cadence; can be noisy/heavy on large repos.  
  - `deltaTracker.WillRun(...)` return value ignored.  
  - Newly removed suites are not surfaced to user output here.

### Study notes
- The watch subsystem is stateful across ticks: `DeltaTracker` + shared `PackageHashes` are the key persistence points.
- Change detection is intentionally lightweight (metadata hash) and prioritization is heuristic (`Suite.Delta`), not strict dependency invalidation.
- If debugging unexpected reruns/missed reruns, inspect in order: `watchRegExp` filtering, dependency depth, package hash classification (`_test.go` vs code), and `RunTime` baseline updates in `WillRun()`.

