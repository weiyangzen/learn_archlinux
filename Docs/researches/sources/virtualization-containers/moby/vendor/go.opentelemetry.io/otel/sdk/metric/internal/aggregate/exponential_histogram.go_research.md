# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/exponential_histogram.go

Source group: `group-034193-984afcdcf4a1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/aggregate.go`
- **Purpose:** Central factory layer for metric aggregation pipelines. Defines generic `Measure` and `ComputeAggregation` function contracts and `Builder` options, then wires temporality-specific implementations (`delta` vs `cumulative`) for last value, sum, and histogram aggregations.
- **Important symbols/config:**
  - `Builder[N]`: carries `Temporality`, attribute `Filter`, exemplar `ReservoirFunc`, and `AggregationLimit`.
  - `filter(...)`: wraps every `Measure` to apply attribute filtering and pass dropped attrs to exemplar paths.
  - `resFunc()`: default exemplar reservoir is `dropReservoir` when not configured.
  - `reset[T]`: reusable slice-capacity helper used across collectors.
- **Dependencies:** `context`, `time`, OTEL `attribute`, `metricdata`; concrete aggregators are in sibling files (`lastvalue.go`, `sum.go`, `histogram.go`, `exponential_histogram.go`).
- **Integration role:** This is the package’s public internal entrypoint: instrument/view setup uses `Builder` to obtain measure+collect closures matched to aggregation type and temporality.
- **Risks:** Wrong temporality choice changes semantics; default drop reservoir silently disables exemplars unless explicitly configured.
- **Study notes:** Start here, then follow each `Builder` method to concrete type constructors for behavior details.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/atomic.go`
- **Purpose:** Concurrency primitives used by high-throughput aggregators.
- **Important symbols/config:**
  - `atomicCounter[N]`: split int/frac storage for efficient adds (especially whole-number updates).
  - `atomicN[N]`: generic atomic load/store/CAS for `int64|float64`.
  - `atomicMinMax[N]`: lock-assisted initialization + lock-free min/max updates.
  - `hotColdWaitGroup`: lockless writer / snapshot reader synchronization via hot/cold index flipping.
  - `limitedSyncMap`: sync map with cardinality enforcement and overflow-series behavior.
- **Dependencies:** `sync`, `sync/atomic`, `runtime`, `math`, OTEL `attribute`.
- **Integration role:** Backbone for `sum`, `histogram`, `lastvalue`, and exponential histogram concurrency/cardinality behavior.
- **Risks:** `hotColdWaitGroup.swapHotAndWait()` is single-reader only; misuse can spin-wait. `limitedSyncMap` cardinality edge rules (`aggLimit-1`) are subtle.
- **Study notes:** Understand this file before reading aggregator collect paths; it explains most lock-avoidance patterns.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/doc.go`
- **Purpose:** Package-level intent: internal-only aggregate/state-cycling logic for SDK metrics.
- **Important symbols/config:** None.
- **Dependencies:** None beyond package declaration.
- **Integration role:** Documentation anchor clarifying non-public API status.
- **Risks:** None in runtime; risk is misuse by external consumers if vendored internals are relied on.
- **Study notes:** Treat all APIs in this package as implementation detail.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/drop.go`
- **Purpose:** No-op exemplar reservoir implementation.
- **Important symbols/config:**
  - `dropReservoir`: default reservoir factory.
  - `dropRes.Offer`: drops all measurements.
  - `dropRes.Collect`: clears destination slice.
- **Dependencies:** `context`, OTEL `attribute`, `exemplar`.
- **Integration role:** Safe fallback when exemplars are not enabled/configured.
- **Risks:** Silent exemplar loss if caller expects exemplar output without overriding `ReservoirFunc`.
- **Study notes:** Cross-check with `Builder.resFunc()` to understand default exemplar behavior.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/exemplar.go`
- **Purpose:** Bridge and copy path from generic exemplar reservoir output (`exemplar.Exemplar`) into typed `metricdata.Exemplar[N]`.
- **Important symbols/config:**
  - `exemplarPool` (`sync.Pool`) for temporary exemplar slice reuse.
  - `collectExemplars`: resets/reuses buffers and converts value types (`int64`/`float64`) into generic `N`.
- **Dependencies:** `sync`, OTEL `exemplar`, `metricdata`.
- **Integration role:** Shared exemplar collection utility used by all aggregate collectors.
- **Risks:** Type conversion correctness depends on `exemplar.Value.Type()`; any new value type would need explicit handling.
- **Study notes:** Key for memory reuse patterns during periodic collections.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/exponential_histogram.go`
- **Purpose:** Exponential histogram aggregation with dynamic scaling, per-attribute series, optional min/max and sum, and delta/cumulative export.
- **Important symbols/config:**
  - Scale bounds/constants: `expoMaxScale`, `expoMinScale`.
  - `expoHistogramDataPoint`: per-series state (buckets, count, min/max, sum, exemplars, start time).
  - `record`, `getBin`, `scaleChange`, `expoBuckets.downscale`: core binning/rescaling logic.
  - `expoHistogram.measure`, `.delta`, `.cumulative`: ingestion/export flows.
  - `x.PerSeriesStartTimestamps.Enabled()`: controls per-series start timestamps in cumulative mode.
- **Dependencies:** `math`, `sync`, `atomic`, `time`, OTEL `attribute`, `metricdata`, `otel.Handle`, internal `x`.
- **Integration role:** Concrete implementation for `Builder.ExponentialBucketHistogram(...)`.
- **Risks:**
  - Underflow at very low scales logs handled error and drops the measurement path.
  - Cumulative mode retains series indefinitely (explicit TODO on stale-series memory growth).
  - Rescaling complexity is correctness-sensitive; bucket shift math is nontrivial.
- **Study notes:** Validate against OTEL exponential histogram spec expectations (scale/bin mapping, zero bucket handling, negative buckets).

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/filtered_reservoir.go`
- **Purpose:** Adds filtering and optional locking around exemplar reservoir interactions.
- **Important symbols/config:**
  - `FilteredExemplarReservoir` interface (`Offer`, `Collect`).
  - `NewFilteredExemplarReservoir`: detects `reservoir.ConcurrentSafe` to avoid mutex overhead.
  - `Offer`: evaluates filter first, only timestamps sampled measurements.
- **Dependencies:** `context`, `sync`, `time`, OTEL `attribute`, `exemplar`, internal `reservoir`.
- **Integration role:** Standard adapter used by aggregators to capture exemplars without embedding filter logic everywhere.
- **Risks:** Uses `time.Now()` directly (not package `now` test hook), so tests requiring deterministic exemplar timestamps need separate handling.
- **Study notes:** Performance behavior changes depending on reservoir concurrency-safety marker interface.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/histogram.go`
- **Purpose:** Explicit-boundary histogram aggregators for both delta and cumulative temporalities.
- **Important symbols/config:**
  - Data structs: `histogramPoint`, `hotColdHistogramPoint`, `histogramPointCounters`.
  - `newDeltaHistogram` / `newCumulativeHistogram`: clone+sort boundaries and set cardinality limit.
  - `deltaHistogram`: two-map hot/cold swap model; clears inactive map each collect.
  - `cumulativeHistogram`: per-series hot/cold counters merged back after each read.
  - `sort.SearchFloat64s`: bucket index mapping; `len(bounds)+1` buckets.
- **Dependencies:** `sort`, `slices`, `atomic`, `time`, OTEL `attribute`, `metricdata`, internal `x`, shared atomics/map helpers.
- **Integration role:** Concrete implementation for `Builder.ExplicitBucketHistogram(...)`.
- **Risks:**
  - Cumulative mode has explicit stale-series memory growth TODO.
  - Counts copying is allocation-heavy (noted TODO).
  - Concurrency design depends on correct `hotColdWaitGroup` usage.
- **Study notes:** Compare delta vs cumulative collect paths to understand state-reset versus state-preserving semantics.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/lastvalue.go`
- **Purpose:** Last-value aggregators for standard and precomputed observation flows.
- **Important symbols/config:**
  - `lastValuePoint`: atomic value + attrs + exemplars + per-series start time.
  - `deltaLastValue`: hot/cold map + reset-on-collect.
  - `cumulativeLastValue`: persistent map; optional per-series start timestamps via feature flag.
  - `precomputedLastValue`: wraps delta engine; `cumulative()` returns previous-cycle values (not continuously accumulated).
- **Dependencies:** `time`, OTEL `attribute`, `metricdata`, internal `x`, shared concurrency helpers.
- **Integration role:** Used by `Builder.LastValue()` and `Builder.PrecomputedLastValue()`.
- **Risks:** Cumulative variant also has stale-series memory growth TODO; semantics of precomputed cumulative can surprise if interpreted as ordinary cumulative gauge behavior.
- **Study notes:** Distinguish “last observed in cycle” vs “current retained last value” behaviors across variants.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/limit.go`
- **Purpose:** Cardinality overflow policy helpers.
- **Important symbols/config:**
  - `overflowSet`: canonical attr set `otel.metric.overflow=true`.
  - `limiter[V].Attributes(...)`: redirects new distinct attrs to overflow when limit exceeded.
- **Dependencies:** OTEL `attribute`.
- **Integration role:** Used where map-based per-attribute series are created (e.g., exponential histogram and similar paths).
- **Risks:** Off-by-one behavior (`aggLimit-1`) is intentional but easy to misread; tests should lock this contract.
- **Study notes:** Compare with `limitedSyncMap.LoadOrStoreAttr` to see two parallel cardinality-enforcement mechanisms in package.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/internal/aggregate/sum.go`
- **Purpose:** Sum aggregation implementations: delta, cumulative, and precomputed sum modes.
- **Important symbols/config:**
  - `sumValue` + `sumValueMap`: per-series atomic counter, exemplar reservoir, attrs/start time.
  - `deltaSum`: hot/cold map reset each cycle.
  - `cumulativeSum`: persistent map + optional per-series start timestamps.
  - `precomputedSum`: stores previous reported values per key to emit deltas from cumulative-style inputs.
- **Dependencies:** `time`, OTEL `attribute`, `metricdata`, internal `x`, shared atomic/hot-cold/map/exemplar utilities.
- **Integration role:** Backing implementation for `Builder.Sum(...)` and `Builder.PrecomputedSum(...)`.
- **Risks:**
  - Accepted race: exemplar may reflect measurement observed after counter update in cumulative mode (documented tradeoff).
  - `precomputedSum.reported` keyed by map key identity (`any`) requires stable key usage from underlying map.
  - Cumulative mode has stale-series memory growth TODO.
- **Study notes:** Precomputed semantics differ from raw measurement sums; important when integrating asynchronous instruments.

