# Research: sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go

Source group: `group-027877-e54a4be5e804`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/handler.go`

- **Purpose**: Backward-compatibility shim; re-exports error handler types from `internal/errorhandler` under `internal/global`.
- **Important symbols/config**:
  - `type ErrorHandler = errorhandler.ErrorHandler`
  - `type ErrDelegator = errorhandler.ErrDelegator`
- **Dependencies**: `go.opentelemetry.io/otel/internal/errorhandler`.
- **Integration role**: Lets older internal callers keep using `global.ErrorHandler` names without code changes while actual logic lives in `errorhandler`.
- **Risks**:
  - Alias-only file can hide where behavior is truly implemented.
  - Internal package boundaries mean this is not a stable public API surface.
- **Study notes**: Real behavior is in `errorhandler` package; this file has no runtime logic.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/instruments.go`

- **Purpose**: Defines deferred/delegating metric instrument wrappers used before a real `metric.Meter` is installed.
- **Important symbols/config**:
  - `unwrapper` interface: `unwrap() metric.Observable` for callback registration conversion.
  - Async wrappers: `af*`/`ai*` (`Float64`/`Int64` observable counter/updown/gauge).
  - Sync wrappers: `sf*`/`si*` (`Counter`, `UpDownCounter`, `Histogram`, `Gauge`).
  - Each wrapper stores `name`, original option slice, and `delegate atomic.Value`.
  - `setDelegate(m metric.Meter)` creates real instrument and stores it atomically.
- **Dependencies**:
  - `go.opentelemetry.io/otel/metric`
  - `go.opentelemetry.io/otel/metric/embedded`
  - `context`, `sync/atomic`
  - package-level `GetErrorHandler()`
- **Integration role**: Created by `meter` in `meter.go`, then “activated” when global meter provider delegate is set. Calls are no-op-ish until delegate exists (`Enabled` returns `false`; write methods drop data).
- **Risks**:
  - Pre-delegate measurements are silently dropped for sync instruments.
  - `setDelegate` failures only go to global error handler; instrument remains inactive.
  - Correctness depends on delegate type consistency in `atomic.Value` type assertions.
- **Study notes**: Key pattern is “capture config now, bind implementation later”; very similar across all instrument types.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go`

- **Purpose**: Central internal logger for OTel API/SDK internals, globally replaceable.
- **Important symbols/config**:
  - `globalLogger` is `atomic.Pointer[logr.Logger]`.
  - Default logger: `stdr` wrapping stdlib `log.Logger` to `stderr`, `LstdFlags|Lshortfile`.
  - Verbosity mapping:
    - `Warn` => `V(1)`
    - `Info` => `V(4)`
    - `Debug` => `V(8)`
    - `Error` direct error call
- **Dependencies**: `github.com/go-logr/logr`, `github.com/go-logr/stdr`, std `log`, `os`, `sync/atomic`.
- **Integration role**: Provides internal diagnostics hooks for global subsystem and related OTel internals.
- **Risks**:
  - Default backend usually only surfaces error-level messages, so warning/info/debug can be effectively hidden.
  - Runtime logger replacement is global and affects all internal components.
- **Study notes**: Verbosity thresholds are explicit contract points for custom logger implementations.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/meter.go`

- **Purpose**: Implements deferred global `metric.MeterProvider`/`Meter` that records instrument/callback intent before SDK install, then rebinds once delegate provider exists.
- **Important symbols/config**:
  - `meterProvider`: holds `meters map[il]*meter`, mutex, `delegate`.
  - `meter`: holds instrumentation identity (`name`, options), instrument cache by `instID`, pending callback `registry`, optional delegate meter.
  - `instID`: `{name, description, kind reflect.Type, unit}` controls deduplication.
  - `RegisterCallback`: stores callbacks pre-delegate via `registration`.
  - `unwrapInstruments`, `unwrapCallback`, `unwrapObs`: convert wrapper instruments/observer interactions into underlying delegate observables.
  - `registration.Unregister`: mutex-guarded idempotent unregister handling.
- **Dependencies**:
  - `go.opentelemetry.io/otel/metric`, `metric/embedded`
  - `container/list`, `context`, `reflect`, `sync`
  - wrapper types from `instruments.go`, `GetErrorHandler()`
- **Integration role**:
  - Used by global state (`state.go`) as default meter provider.
  - On `setDelegate`, it rebuilds all cached instruments/callback registrations against the real SDK meter and clears local caches.
- **Risks**:
  - Measurements/callback behavior before delegate may not reflect final SDK behavior.
  - If callback registration fails during rebinding, errors are reported but callback remains unresolved.
  - Locking around all instrument creation/registration can serialize hot paths during startup.
- **Study notes**:
  - Dedup key includes description/unit/type, not only name.
  - Callback wrapping is critical to avoid passing placeholder observables to real SDK observer.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/propagator.go`

- **Purpose**: Deferred global `TextMapPropagator` with one-time delegate swap.
- **Important symbols/config**:
  - `textMapPropagator` fields: `mtx`, `once`, `delegate`, `noop`.
  - `newTextMapPropagator()` initializes `noop` with empty `NewCompositeTextMapPropagator()`.
  - `SetDelegate` ignores nil and only applies first successful set (`sync.Once`).
  - `Inject`, `Extract`, `Fields` forward to `effectiveDelegate()`.
- **Dependencies**: `go.opentelemetry.io/otel/propagation`, `context`, `sync`.
- **Integration role**: Default propagator used by global state until user/SDK sets a concrete propagator.
- **Risks**:
  - Empty default composite means no context propagation until delegate configured.
  - One-time delegate semantics prevent later replacement for already-issued wrapper instance.
- **Study notes**: This wrapper prioritizes safety/immutability over dynamic reconfiguration.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/state.go`

- **Purpose**: Owns global singleton state for tracer provider, meter provider, propagator, and error handler bridging.
- **Important symbols/config**:
  - Atomic holders: `globalTracer`, `globalPropagators`, `globalMeterProvider`.
  - One-time delegation guards: `delegateTraceOnce`, `delegateTextMapPropagatorOnce`, `delegateMeterOnce`.
  - Setters guard against self-delegation of placeholder (`*tracerProvider`, `*meterProvider`, `*textMapPropagator`) and emit `Error(...)`.
  - Defaults:
    - tracer => `&tracerProvider{}`
    - propagator => `newTextMapPropagator()`
    - meter => `&meterProvider{}`
- **Dependencies**:
  - Internal: `errorhandler`
  - OTel APIs: `trace`, `metric`, `propagation`
  - `sync`, `sync/atomic`, `errors`
- **Integration role**: Central entrypoint for global API wiring; coordinates initial placeholders with eventual SDK provider installation.
- **Risks**:
  - Delegation happens only once for already-returned placeholders; later swaps may not update historical wrapper instances beyond that first handoff.
  - Mixed use of old references and newly stored providers can create subtle behavior differences across call sites.
- **Study notes**: Distinguish “store new global provider” vs “retrofit previously returned placeholder objects”; both are handled explicitly here.

---

## `sources/virtualization-containers/buildah/vendor/go.opentelemetry.io/otel/internal/global/trace.go`

- **Purpose**: Deferred global tracing implementation; returns no-op spans before SDK init, then forwards tracers to installed provider. Includes auto-instrumentation hook path.
- **Important symbols/config**:
  - `tracerProvider`: caches `tracers map[il]*tracer` until delegate set.
  - `tracer`: holds name/options/provider and `delegate atomic.Value`.
  - `Start`: delegate path if available; else `newSpan(...)`.
  - `autoInstEnabled *bool`: global flag pointer toggled by auto-instrumentation.
  - `newSpan` is `//go:noinline` to support eBPF uprobe attachment.
  - `nonRecordingSpan`: minimal no-op `trace.Span` preserving context/span context.
- **Dependencies**:
  - OTel: `trace`, `trace/embedded`, `attribute`, `codes`
  - Auto SDK: `go.opentelemetry.io/auto/sdk`
  - `context`, `sync`, `sync/atomic`
- **Integration role**:
  - Default tracer provider in `state.go`.
  - Supports two fallback modes pre-delegate: pure no-op span, or auto-instrumentation-backed span when external auto SDK attaches.
- **Risks**:
  - Spans started before delegate install stay non-recording; no retroactive upgrade.
  - Auto-instrumentation behavior relies on external mutation of `autoInstEnabled`; misconfiguration keeps tracing no-op.
  - Startup lock and tracer swap may add contention if many tracers are created before SDK setup.
- **Study notes**:
  - `il` key includes instrumentation attrs/schema/version, so tracer identity is richer than name.
  - `nonRecordingSpan.TracerProvider()` returns placeholder provider reference, useful for API consistency but may surprise consumers expecting SDK provider early.

