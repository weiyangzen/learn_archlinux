# Research: sources/virtualization-containers/containerd/internal/cri/store/stats/timed_store_test.go

Source group: `group-028480-e5aa9e4edf8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/containerd/internal/cri/store/stats/stats.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/store/stats/stats.go)
- **Purpose:** Defines the minimal container CPU stats payload used by this package.
- **Important symbols/config:**
  - `ContainerStats`
  - `Timestamp time.Time`: sample collection time.
  - `UsageCoreNanoSeconds uint64`: cumulative CPU time across cores since container start.
- **Dependencies:** only Go `time`.
- **Integration role:** foundational data shape for higher-level CRI/containerd stats handling in the same module.
- **Risks/constraints:** only cumulative CPU is modeled here; no memory/network fields in this struct, so callers needing broader metrics must combine other sources.
- **Study notes:** track where `ContainerStats` is produced/consumed to understand end-to-end stats reporting and conversion boundaries.

## FILE: [sources/virtualization-containers/containerd/internal/cri/store/stats/timed_store.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/store/stats/timed_store.go)
- **Purpose:** Thread-safe rolling time buffer for CPU samples with derived instantaneous CPU rate (`UsageNanoCores`).
- **Important symbols/config:**
  - `CPUSample`: timestamp, cumulative usage, derived `UsageNanoCores`.
  - `TimedStore`: `buffer`, `age` retention window, `maxItems` cap, guarded by `sync.RWMutex`.
  - `NewTimedStore(age, maxItems)`: `maxItems=-1` means unlimited count; age eviction still applies.
  - `Add(...)`: ordered insert (fast append for in-order data; binary-search insert for out-of-order), local recalculation of affected rates, then age and size eviction.
  - `GetLatest()`, `GetLatestUsageNanoCores()`, `Size()`.
  - `calculateUsageNanoCores(prev, cur)`: returns `0` for non-positive time delta or decreasing cumulative usage.
- **Dependencies:** `sort`, `sync`, `time`; relies on Go built-in `max` (newer Go toolchain).
- **Integration role:** provides efficient recent CPU history and latest rate for CRI stats consumers without external locking.
- **Risks/constraints:**
  - Eviction keeps samples strictly `After(evictTime)`, so boundary timestamp is dropped by design.
  - Float-based rate calculation may introduce rounding/truncation for some intervals.
  - Out-of-order inserts only recalc local neighbors, which is correct for pairwise derivative but worth keeping in mind.
  - Compatibility risk if building with older Go versions lacking features used here.
- **Study notes:** verify call sites’ expectations for eviction boundary semantics and whether `0` rate on reset/reorder is acceptable for downstream autoscaling/monitoring logic.

## FILE: [sources/virtualization-containers/containerd/internal/cri/store/stats/timed_store_test.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/containerd/internal/cri/store/stats/timed_store_test.go)
- **Purpose:** Validates store correctness for empty state, rate math, retention policies, ordering, and concurrency safety behavior.
- **Important coverage areas:**
  - Basic empty behavior: `Size`, `GetLatest`, `GetLatestUsageNanoCores`.
  - Rate derivation: 1-core and 0.5-core examples.
  - `maxItems` eviction and age-based eviction semantics (strictly-after cutoff).
  - Concurrent readers/writers to ensure no panic/race-prone behavior at API level.
  - Direct unit table for `calculateUsageNanoCores` edge cases (zero/negative delta, counter decrease).
- **Dependencies:** `testing`, `time`; tests use modern loop forms like `for i := range 5`.
- **Integration role:** acts as executable specification for store semantics, especially around edge handling and eviction policy.
- **Risks/constraints:**
  - Concurrency test checks “no panic + bounded size,” but does not assert exact ordering/content under races.
  - Heavy use of `time.Now()` can make tests less deterministic than fixed timestamps, though key logic mostly uses relative deltas.
  - Toolchain compatibility can matter due to modern Go syntax in loops.
- **Study notes:** if behavior changes are planned, update tests first for eviction boundary, out-of-order insertion effects, and expected handling of counter resets.

