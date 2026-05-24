# Research: sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/trace_nongo11.go

Source group: `group-029038-4a1eec87b84b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/basetypes.go`

- **Purpose:** Defines core trace data model primitives (`TraceID`, `SpanID`, `Annotation`, `Attribute`, `Link`, `MessageEvent`, `Status`) used across span creation/export/storage.
- **Important symbols/config:**
  - `TraceID [16]byte`, `SpanID [8]byte` with hex `String()` methods.
  - Attribute constructors: `BoolAttribute`, `Int64Attribute`, `Float64Attribute`, `StringAttribute`.
  - Enums: `LinkType*`, `MessageEventType*`.
- **Dependencies:** `fmt`, `time`; no package-internal imports.
- **Integration role:** Feeds `SpanData` shape in `export.go` and mutating APIs in `trace.go`/`trace_api.go`.
- **Risks:** `Attribute.value` and maps are `interface{}`-typed, so type discipline is convention-based; misuse can surface at exporters/UI layers.
- **Study notes:** This file is the canonical vocabulary for span metadata; understanding these structs clarifies all downstream trace handling.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/config.go`

- **Purpose:** Defines global tracing `Config` and atomic update path via `ApplyConfig`.
- **Important symbols/config:**
  - `DefaultSampler`, `IDGenerator`, per-span caps (`Max*PerSpan`).
  - Defaults: annotations 32, messages 128, attributes 32, links 32.
  - `ApplyConfig` preserves unspecified fields; only positive ints override.
- **Dependencies:** `sync`, `go.opencensus.io/trace/internal`.
- **Integration role:** `trace.go` reads this config when starting spans to choose sampler, ID generation, and capped queues/maps.
- **Risks:** Global mutable config; runtime changes affect all subsequent spans. Zero/negative cap values are ignored in `ApplyConfig`.
- **Study notes:** This is the control plane; behavior differences in production often trace back to `ApplyConfig` timing/values.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/doc.go`

- **Purpose:** Package-level usage docs for tracing/export/sampling/span lifecycle.
- **Important symbols/config:** Calls out `RegisterExporter`, `ApplyConfig`, `AlwaysSample`, `StartSpan`, `span.End`.
- **Dependencies:** None (documentation only).
- **Integration role:** Describes intended API usage in `trace_api.go`.
- **Risks:** Warns explicitly that `AlwaysSample` can be expensive at high traffic.
- **Study notes:** Good high-level orientation before digging into implementation files.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/evictedqueue.go`

- **Purpose:** FIFO queue with hard cap and dropped-count tracking.
- **Important symbols/config:** `evictedQueue{queue, capacity, droppedCount}`, `add` evicts oldest on full.
- **Dependencies:** None.
- **Integration role:** Used by `span` (`annotations`, `messageEvents`, `links`) in `trace.go` to enforce max-per-span limits.
- **Risks:** Not thread-safe by itself; correctness depends on external locking (`span.mu` does this).
- **Study notes:** Eviction semantics are deterministic “drop oldest first,” matching annotation/event/link retention behavior.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/export.go`

- **Purpose:** Exporter registration and exported span payload definition.
- **Important symbols/config:**
  - `Exporter` interface with `ExportSpan(*SpanData)`.
  - Global exporter set stored copy-on-write in `atomic.Value` + `exporterMu`.
  - `SpanData` includes context, timings, attrs/events/links, dropped counters, child count.
- **Dependencies:** `sync`, `sync/atomic`, `time`.
- **Integration role:** `span.End()` in `trace.go` snapshots `SpanData` and fan-outs to registered exporters when sampled.
- **Risks:** Exporters must be fast/concurrency-safe; slow/blocking exporters can backpressure span completion path.
- **Study notes:** `SpanData` is the external contract for observability backends.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/lrumap.go`

- **Purpose:** LRU-backed attribute store with key tracking and eviction count.
- **Important symbols/config:** `lruMap` wraps `groupcache/lru.Cache`, tracks `cacheKeys` and `droppedCount`.
- **Dependencies:** `github.com/golang/groupcache/lru`.
- **Integration role:** Used by `span.lruAttributes` in `trace.go` to cap attributes per span and report dropped count.
- **Risks:** `keys()` iterates map order nondeterministically; exported attribute map ordering is unstable (usually acceptable).
- **Study notes:** `OnEvicted` hook increments dropped metrics, making eviction observable in `SpanData`.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/sampling.go`

- **Purpose:** Sampling policy definitions and built-in samplers.
- **Important symbols/config:**
  - `Sampler func(SamplingParameters) SamplingDecision`.
  - `ProbabilitySampler(fraction)` with parent-sampled propagation.
  - `AlwaysSample`, `NeverSample`.
  - `defaultSamplingProbability = 1e-4`.
- **Dependencies:** `encoding/binary`.
- **Integration role:** `startSpanInternal` in `trace.go` executes sampling logic for new/root/remote-parent spans.
- **Risks:** Fraction sanitization clamps `<0` to 0 and `>=1` to always sample; subtle traffic shifts if misconfigured.
- **Study notes:** Uses top 63 bits of `TraceID` for deterministic probability sampling per trace.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/spanbucket.go`

- **Purpose:** Time/error bucket storage primitive for sampled local span store views.
- **Important symbols/config:**
  - `samplePeriod = 1s` throttles accepted spans per bucket.
  - `defaultLatencies` boundaries.
  - Circular `bucket` with `add`, `size`, `span`, `resize`.
  - `latencyBucket` and `latencyBucketBounds`.
- **Dependencies:** `time`.
- **Integration role:** Used by `spanstore.go` for latency and per-error-code sampling buckets.
- **Risks:** Buckets intentionally drop spans due to both throttling and fixed-size circular overwrite.
- **Study notes:** Two independent sampling effects: temporal gate (`nextTime`) and capacity eviction.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/spanstore.go`

- **Purpose:** In-process span store for active spans and sampled completed spans by error/latency (used by zPages/internal diagnostics).
- **Important symbols/config:**
  - Global `spanStores map[string]*spanStore` guarded by `ssmu`.
  - `spanStore` tracks `active`, `errors map[int32]*bucket`, `latency []bucket`.
  - Size bounds: `defaultBucketSize=10`, `maxBucketSize=100000`.
  - `internalOnly` methods wired in `init()` to `go.opencensus.io/internal.Trace`.
- **Dependencies:** `sync`, `time`, `go.opencensus.io/internal`.
- **Integration role:** `trace.go` registers spans on start (`add`) and finalizes into buckets on end (`finished`) when local span store enabled.
- **Risks:** Memory growth per distinct span name (new stores created lazily). Reporting APIs lock per store during iteration.
- **Study notes:** This is separate from exporter pipeline; even unsampled spans may be retained when `internal.LocalSpanStoreEnabled` is true.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/status_codes.go`

- **Purpose:** Defines canonical status code constants matching Google RPC/gRPC code space.
- **Important symbols/config:** `StatusCodeOK` through `StatusCodeUnauthenticated` (0-16).
- **Dependencies:** None.
- **Integration role:** Intended values for `Span.SetStatus(Status{Code: ...})`; used by `spanstore` error bucketing (`code != 0`).
- **Risks:** Raw ints; caller can still set non-standard codes.
- **Study notes:** Keeps error semantics interoperable with common RPC status taxonomies.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/trace.go`

- **Purpose:** Core tracing engine: span lifecycle, sampling, ID generation, in-span data mutation, export/store on end.
- **Important symbols/config:**
  - Internal `span` implementation with mutexed mutable state.
  - `SpanContext`, `TraceOptions` sampled bit, `StartOptions` (`Sampler`, `SpanKind`).
  - `startSpanInternal` decides sampling and recording, initializes capped stores.
  - `End()` finalizes once (`sync.Once`), computes monotonic end time, writes span store/exporters.
  - Global `config atomic.Value` default-initialized here.
  - `defaultIDGenerator` lazily seeds CSPRNG-derived sequences for trace/span IDs.
- **Dependencies:** `context`, `crypto/rand`, `encoding/binary`, `math/rand`, `sync`, `sync/atomic`, `time`, `go.opencensus.io/internal`, `go.opencensus.io/trace/tracestate`.
- **Integration role:** Main implementation behind public wrappers in `trace_api.go`; consumes `config.go`, `sampling.go`, `evictedqueue.go`, `lrumap.go`, `export.go`, `spanstore.go`.
- **Risks:**
  - `Exporter.ExportSpan` runs inline during `End`; slow exporters can affect request path.
  - Event recording disabled for unsampled spans unless local span store enabled, so instrumentation expecting annotations everywhere may be surprised.
  - Type assertions in conversion helpers assume queue contents are consistent.
- **Study notes:** Key behavior pivot is `if !internal.LocalSpanStoreEnabled && !sampled { return carrier-only span }`.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/trace_api.go`

- **Purpose:** Public API surface and abstraction layer (`Tracer`, `SpanInterface`, `Span` wrapper) used by callers.
- **Important symbols/config:**
  - `DefaultTracer` global.
  - Package-level functions delegate to `DefaultTracer`.
  - `Span` wrapper guards nil and forwards methods to `internal SpanInterface`.
- **Dependencies:** `context`.
- **Integration role:** Stabilizes API while allowing alternate `SpanInterface` implementations and test substitution.
- **Risks:** `FromContext` comment says “or a Span that is not recording events,” but implementation simply delegates; behavior depends on tracer implementation.
- **Study notes:** Wrapper design avoids nil-interface pitfalls and preserves extensibility.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/trace_go11.go`

- **Purpose:** Go 1.11+ integration with `runtime/trace` tasks.
- **Important symbols/config:** `startExecutionTracerTask` creates `runtime/trace` task only when tracing enabled.
- **Dependencies:** `context`, `runtime/trace`.
- **Integration role:** `trace.go` calls this at span start and stores returned end-func for `End()`.
- **Risks:** Minimal; guarded by `t.IsEnabled()` to avoid overhead when runtime tracing off.
- **Study notes:** This links OpenCensus spans to Go execution tracing for cross-tool debugging correlation.

## FILE: `sources/virtualization-containers/containerd/vendor/go.opencensus.io/trace/trace_nongo11.go`

- **Purpose:** Build-tag fallback implementation for pre-Go-1.11.
- **Important symbols/config:** Same `startExecutionTracerTask` signature, no-op behavior.
- **Dependencies:** `context`.
- **Integration role:** Keeps `trace.go` callsites portable without conditional logic.
- **Risks:** None beyond absence of runtime trace task correlation on old toolchains.
- **Study notes:** Standard compatibility shim via build tags (`!go1.11`).

