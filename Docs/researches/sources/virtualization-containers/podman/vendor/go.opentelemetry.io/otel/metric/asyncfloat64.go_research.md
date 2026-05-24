# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/asyncfloat64.go

Source group: `group-035545-03b41fe316c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/LICENSE`
- **Purpose:** Defines redistribution/use terms for vendored `go.opentelemetry.io/otel/metric` code.
- **Important symbols/config:** Full **Apache License 2.0** text plus an additional **Go Authors BSD-3-Clause-style** notice block.
- **Dependencies:** Legal dependency for downstream distribution/compliance, not a runtime/code dependency.
- **Integration role:** Podman vendor tree must retain this file when redistributing source/binaries; packaging/legal scans should treat this as a multi-notice license file.
- **Risks:** Compliance risk if either notice is dropped, modified, or not propagated in binary distribution materials.
- **Study notes:** Confirm repo-wide third-party notice generation handles dual-license-notice files correctly.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/README.md`
- **Purpose:** Minimal package entrypoint pointing to Go package docs for Metric API.
- **Important symbols/config:** `PkgGoDev` badge link to `go.opentelemetry.io/otel/metric`.
- **Dependencies:** Documentation-only.
- **Integration role:** Lightweight discoverability artifact in vendored package.
- **Risks:** Very sparse; local readers must rely on `doc.go`/upstream docs for actual API usage guidance.
- **Study notes:** Treat `doc.go` as canonical in-repo usage/spec narrative.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/asyncfloat64.go`
- **Purpose:** Declares async `float64` metric instrument interfaces, configs, options, and callback registration option plumbing.
- **Important symbols/config:** `Float64Observable*` interfaces, `Float64Observer`, `Float64Callback`, `WithFloat64Callback`, config structs with `description`, `unit`, `callbacks`.
- **Dependencies:** `context` for callback signatures; `metric/embedded` for forward-compatible interface embedding.
- **Integration role:** API surface used by `Meter` implementations and instrumentation authors for async float observations.
- **Risks:** Callback requirements are strict (finite runtime, deadline honoring, uniqueness across callbacks, reentrant/concurrent-safe); misuse can create duplicate metric points or contention issues.
- **Study notes:** Compare with `meter.go` callback registration semantics; verify implementation behavior in SDK for duplicate observations and callback errors.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/asyncint64.go`
- **Purpose:** `int64` mirror of async instrument API definitions and callback option wiring.
- **Important symbols/config:** `Int64Observable*`, `Int64Observer`, `Int64Callback`, `WithInt64Callback`, config/option interfaces analogous to float64 path.
- **Dependencies:** `context`; `metric/embedded`.
- **Integration role:** Typed async API branch for integer-valued telemetry pipelines.
- **Risks:** Same callback safety and uniqueness constraints; type split means instrumentation must pick consistent int64 vs float64 instrument families.
- **Study notes:** Behavior parity with float64 path appears intentional; useful for reviewing generated/exported metric schema consistency.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/config.go`
- **Purpose:** Defines `MeterConfig` and options for instrumentation scope metadata.
- **Important symbols/config:** `WithInstrumentationVersion`, `WithInstrumentationAttributes`, `WithInstrumentationAttributeSet`, `WithSchemaURL`, `noCmp` non-comparable field, `NewMeterConfig`.
- **Dependencies:** `go.opentelemetry.io/otel/attribute`; Go `slices.Clone`.
- **Integration role:** Captures meter-level identity metadata (version/schema/attrs) used when creating scoped `Meter`s.
- **Risks:** Attribute merge order is last-write-wins for duplicate keys; wrong option ordering can silently override prior values.
- **Study notes:** `WithInstrumentationAttributes` clones input before `attribute.NewSet`, reducing mutation hazards but with extra allocation cost.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/doc.go`
- **Purpose:** Canonical package-level specification and usage guidance for Metric API.
- **Important symbols/config:** Instrument taxonomy, naming constraints, sync vs async measurement model, callback registration criteria, and API implementation embedding strategy.
- **Dependencies:** Links to OTel spec/docs and related packages (`sdk/metric`, `metric/embedded`, `metric/noop`, global provider).
- **Integration role:** Acts as design contract for both instrumentation authors and API implementers.
- **Risks:** Explicitly non-standard evolution policy: interfaces may gain methods in minor releases; implementers who embed API interfaces directly risk runtime panics on upgrade.
- **Study notes:** Key takeaway is to embed `metric/embedded` interfaces for compile-time breakage instead of runtime surprises.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/instrument.go`
- **Purpose:** Shared instrument/measurement option framework across sync and async APIs.
- **Important symbols/config:** `InstrumentOption`, `HistogramOption`, `WithDescription`, `WithUnit`, `WithExplicitBucketBoundaries`, measurement configs/options (`AddConfig`, `RecordConfig`, `ObserveConfig`), `WithAttributeSet`, `WithAttributes`, `mergeSets`.
- **Dependencies:** `go.opentelemetry.io/otel/attribute`.
- **Integration role:** Central option plumbing used by all instrument constructors and measurement calls.
- **Risks:** `WithExplicitBucketBoundaries` is advisory and may be ignored by implementations; attribute merges are order-sensitive and overwrite duplicates with later options.
- **Study notes:** `WithAttributes` copies input for concurrency safety but less optimized than `WithAttributeSet`; performance-sensitive code should prebuild sets.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/meter.go`
- **Purpose:** Core API contracts for `MeterProvider`, `Meter`, callback registration, and async observation interfaces.
- **Important symbols/config:** Full instrument factory method set (int64/float64, sync/async), `RegisterCallback`, `Observer`, `Registration.Unregister`.
- **Dependencies:** `context`; `metric/embedded`; instrument/option types from sibling files.
- **Integration role:** Primary integration seam between application instrumentation and concrete metric SDK implementation.
- **Risks:** Interface growth across minor versions; implementations must be concurrency-safe throughout; callback registration misuse (wrong instrument set, non-idempotent unregister) can break collection semantics.
- **Study notes:** Name syntax compliance is caller responsibility per docs; review concrete SDK to see whether/where validation actually happens.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/syncfloat64.go`
- **Purpose:** Defines synchronous `float64` instrument interfaces and constructor config/option types.
- **Important symbols/config:** `Float64Counter`, `Float64UpDownCounter`, `Float64Histogram`, `Float64Gauge`, each with `Enabled(context.Context)`; config structs include `description`, `unit`, and histogram `explicitBucketBoundaries`.
- **Dependencies:** `context`; `metric/embedded`.
- **Integration role:** Typed API path for runtime-recorded float metrics; `Enabled` allows instrumentation-side short-circuiting of expensive metric preparation.
- **Risks:** API implementations must ensure concurrent safety; `Enabled` semantics may differ by backend and can be misinterpreted as global metric availability guarantee.
- **Study notes:** Histogram boundaries are configuration hints only (see advisory note in shared options).

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/metric/syncint64.go`
- **Purpose:** `int64` counterpart to synchronous float API definitions.
- **Important symbols/config:** `Int64Counter`, `Int64UpDownCounter`, `Int64Histogram`, `Int64Gauge`, plus corresponding config/option structs and accessors.
- **Dependencies:** `context`; `metric/embedded`.
- **Integration role:** Integer-valued sync instrumentation path; structurally parallel to float64 for API consistency.
- **Risks:** Same concurrency and forward-compatibility concerns; typed split can cause accidental metric fragmentation if same logical metric is emitted with mixed numeric types.
- **Study notes:** Compare int64/float64 instrument selection rules in `doc.go` when auditing instrumentation correctness.

