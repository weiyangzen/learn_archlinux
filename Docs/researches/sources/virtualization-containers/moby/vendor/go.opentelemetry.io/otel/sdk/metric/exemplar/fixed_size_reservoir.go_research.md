# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/fixed_size_reservoir.go

Source group: `group-034191-17d0c2c63098`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/README.md`
- **Purpose:** Minimal package landing page for Metric SDK exemplars with Go package badge.
- **Important symbols/config:** None in this file.
- **Dependencies:** External badge/docs link to `pkg.go.dev`.
- **Integration role:** Documentation entry point only; no runtime behavior.
- **Risks:** No technical risk; very sparse docs may force readers to inspect source directly.
- **Study notes:** Treat as metadata, not design documentation.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/doc.go`
- **Purpose:** Declares package intent: implementation of OpenTelemetry exemplar reservoirs for metric pipelines.
- **Important symbols/config:** Package declaration `exemplar`.
- **Dependencies:** None beyond package import path comment.
- **Integration role:** Canonical package-level doc for generated docs.
- **Risks:** No behavior; only potential risk is limited explanatory detail.
- **Study notes:** Use as scope statement for reading other files.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/exemplar.go`
- **Purpose:** Defines exemplar data model captured from metric measurements.
- **Important symbols/config:**
  - `type Exemplar` with `FilteredAttributes`, `Time`, `Value`, `SpanID`, `TraceID`.
  - `SpanID`/`TraceID` are optional (`json:",omitempty"`).
- **Dependencies:** `time`, `go.opentelemetry.io/otel/attribute`, internal `Value`.
- **Integration role:** Shared payload exchanged between reservoir implementations and metric collection/export layers.
- **Risks:** `SpanID`/`TraceID` stored as `[]byte`; consumers must handle empty slices correctly.
- **Study notes:** `FilteredAttributes` are explicitly attributes dropped from aggregation keys, not full measurement attributes.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/filter.go`
- **Purpose:** Provides exemplar-offer filtering contract and stock filter implementations.
- **Important symbols/config:**
  - `type Filter func(context.Context) bool`
  - `TraceBasedFilter`, `AlwaysOnFilter`, `AlwaysOffFilter`.
- **Dependencies:** `context`, `go.opentelemetry.io/otel/trace`.
- **Integration role:** Pre-reservoir gating hook in metric pipeline; allows sampling policies based on span context.
- **Risks:** Correctness depends on measurement context carrying active span/baggage; missing context disables trace-based selection.
- **Study notes:** `TraceBasedFilter` keys off `SpanContext.IsSampled()` only.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/fixed_size_reservoir.go`
- **Purpose:** Implements bounded-size exemplar reservoir using probabilistic reservoir sampling (Algorithm L).
- **Important symbols/config:**
  - `FixedSizeReservoirProvider(k int)`, `NewFixedSizeReservoir(k int)`.
  - `type FixedSizeReservoir` embeds `storage` + `nextTracker` + `reservoir.ConcurrentSafe`.
  - `Offer` handles initial fill, replacement at computed `next`, then `advance`.
  - `Collect` copies exemplars then `reset()` to favor new cycle data.
  - `nextTracker` packs `count`/`next` into `atomic.Uint64`; `w` guarded by `wMu`.
- **Dependencies:** `math`, `math/rand/v2`, `sync`, `sync/atomic`, `time`, OTel `attribute`, internal `reservoir`.
- **Integration role:** Default-style generic exemplar sampling strategy where memory bound is `k`.
- **Risks:**
  - Concurrency complexity (race handling around collect/reset and offer/advance).
  - Statistical behavior depends on RNG quality and `randomFloat64` rejection loop.
  - `k` clamped to `[0, MaxInt32]`; `k=0` effectively disables storage.
- **Study notes:** Comments document algorithm rationale and complexity; key to understanding fairness across long collection windows.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/histogram_reservoir.go`
- **Purpose:** Implements bucket-aware reservoir retaining the latest exemplar per histogram bucket.
- **Important symbols/config:**
  - `HistogramReservoirProvider(bounds []float64)` clones + sorts bounds.
  - `NewHistogramReservoir(bounds []float64)` allocates `len(bounds)+1` slots.
  - `Offer` converts `Value` to float, finds bucket via `sort.SearchFloat64s`, stores at bucket index.
- **Dependencies:** `slices`, `sort`, `time`, OTel `attribute`, internal `reservoir`.
- **Integration role:** Tailored exemplar strategy for histogram instruments, preserving bucket coverage.
- **Risks:**
  - `Offer` panics on unknown `ValueType`.
  - Last-write-wins semantics per bucket can hide earlier bucket events.
- **Study notes:** Provider defensively sorts bounds; direct constructor expects pre-sorted input.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/reservoir.go`
- **Purpose:** Defines core abstraction for exemplar sampling and collection.
- **Important symbols/config:**
  - `type Reservoir` with `Offer(...)` and `Collect(dest *[]Exemplar)`.
  - `type ReservoirProvider func(attr attribute.Set) Reservoir`.
- **Dependencies:** `context`, `time`, OTel `attribute`.
- **Integration role:** Interface boundary between metric SDK aggregators and concrete exemplar reservoirs.
- **Risks:** Contract says state preserved after collect; implementations must enforce this consistently.
- **Study notes:** Provider receives aggregation-kept attributes; `Offer` receives filtered/dropped attributes, together forming full measurement attributes.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/storage.go`
- **Purpose:** Shared concurrent storage utilities for reservoir implementations.
- **Important symbols/config:**
  - `type storage` with fixed `[]measurement`.
  - `store(...)` writes slot under per-measurement mutex.
  - `Collect(dest)` iterates slots, emits valid exemplars.
  - `measurement.exemplar` extracts trace/span IDs from stored `Ctx`.
  - Generic `reset[T]` reuses destination slice capacity.
- **Dependencies:** `context`, `sync`, `time`, OTel `attribute`, `trace`.
- **Integration role:** Central hot-path data container used by both fixed-size and histogram reservoirs.
- **Risks:**
  - Stores `context.Context` per measurement; retaining contexts can prolong object lifetimes.
  - Per-slot lock granularity avoids global lock but still serializes writes per index.
- **Study notes:** Trace/span IDs are copied from `SpanContext`; absent IDs clear destination slices to empty.

### `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/metric/exemplar/value.go`
- **Purpose:** Compact tagged-union value representation for exemplar numeric payloads.
- **Important symbols/config:**
  - `ValueType` enum: `Unknown`, `Int64`, `Float64`.
  - `type Value { t ValueType; val uint64 }`.
  - `NewValue[N int64 | float64]`, plus typed accessors `Type`, `Int64`, `Float64`.
- **Dependencies:** `math` for float bit conversion.
- **Integration role:** Type-erased numeric carrier used by reservoirs/storage/exemplar struct.
- **Risks:**
  - Wrong-type accessor returns `0` silently.
  - `int64` stored via `uint64` cast relies on matching decode path.
- **Study notes:** Generic constructor only accepts `int64|float64`; other numeric types require explicit conversion before call.

