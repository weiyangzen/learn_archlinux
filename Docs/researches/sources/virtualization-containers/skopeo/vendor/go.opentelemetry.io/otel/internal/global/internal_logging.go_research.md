# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go

Source group: `group-037448-a5da0de61f9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/handler.go`

- **Purpose**: Backward-compatibility shim. Re-exports internal error-handler types from `internal/errorhandler` under `internal/global`.
- **Important symbols/config**:
  - `type ErrorHandler = errorhandler.ErrorHandler`
  - `type ErrDelegator = errorhandler.ErrDelegator`
- **Dependencies**: `go.opentelemetry.io/otel/internal/errorhandler`.
- **Integration role**: Lets older `internal/global` callers keep compiling while implementation lives in `internal/errorhandler`.
- **Risks**: Alias-only file; behavior drift risk is in upstream `errorhandler` package, not here.
- **Study notes**: Real semantics (delegation, first-set behavior) are defined in `errorhandler`, not in this file.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/instruments.go`

- **Purpose**: Defines placeholder metric instrument wrappers used before a real global `MeterProvider` is installed; later delegates to SDK instruments.
- **Important symbols/config**:
  - `unwrapper` interface: `unwrap() metric.Observable`.
  - Async wrappers: `af*`/`ai*` (`Float64`/`Int64` observable counter/updowncounter/gauge) with `setDelegate` + `unwrap`.
  - Sync wrappers: `sf*`/`si*` (`Counter`, `UpDownCounter`, `Histogram`, `Gauge`) with `Add/Record/Enabled` forwarding.
  - All wrappers keep `name`, option slices, and `atomic.Value delegate`.
- **Dependencies**:
  - `metric`, `metric/embedded`, `context`, `sync/atomic`.
  - Error path via `GetErrorHandler().Handle(err)`.
- **Integration role**:
  - Created/cached by `meter.go` pre-init.
  - Later activated by `meter.setDelegate(...)` calling each wrapper’s `setDelegate`.
  - Async unwrap path supports callback registration conversion.
- **Risks**:
  - Pre-delegate sync operations are dropped (`Add/Record` no-op when delegate missing).
  - `atomic.Value` type assertions assume only correct types are stored (internal invariant).
  - Delegate creation failures only go to error handler; instrument remains non-functional.
- **Study notes**:
  - `Enabled` returns `false` before delegate, allowing caller short-circuiting.
  - Async wrappers embed `metric.*Observable` marker types for interface compliance.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go`

- **Purpose**: Internal global logging facility for OTel API/SDK internals.
- **Important symbols/config**:
  - `globalLogger`: `atomic.Pointer[logr.Logger]`.
  - Default logger: `stdr.New(log.New(os.Stderr, "", log.LstdFlags|log.Lshortfile))`.
  - Level mapping:
    - `Warn`: `V(1)`
    - `Info`: `V(4)`
    - `Debug`: `V(8)`
    - `Error`: `Logger.Error(...)`
- **Dependencies**: `log`, `os`, `sync/atomic`, `github.com/go-logr/logr`, `github.com/go-logr/stdr`.
- **Integration role**: Shared diagnostics channel for internals like global provider misconfiguration warnings/errors.
- **Risks**:
  - If caller logger does not enable higher V levels, non-error logs are effectively suppressed.
  - Pointer swaps are atomic, but logger behavior/config is externally controlled.
- **Study notes**: `SetLogger` replaces the logger globally at runtime; no per-component logger isolation.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/meter.go`

- **Purpose**: Global `MeterProvider`/`Meter` proxy with delayed SDK binding and replay of created instruments/callback registrations.
- **Important symbols/config**:
  - `meterProvider`: holds `meters map[il]*meter`, `delegate metric.MeterProvider`, mutex.
  - `meter`: caches `instruments map[instID]delegatedInstrument`, pending callback `registry list.List`, and later `delegate metric.Meter`.
  - `instID`: dedupe key `{name, description, kind reflect.Type, unit}`.
  - `RegisterCallback`: stores registrations pre-delegate; rewires via `registration.setDelegate`.
  - `unwrapInstruments`, `unwrapCallback`, `unwrapObs`: convert global placeholders to concrete observables/observer calls.
- **Dependencies**:
  - `metric`, `metric/embedded`, `context`, `container/list`, `reflect`, `sync`.
  - Reuses `il` type from `trace.go` (same package).
- **Integration role**:
  - `state.go` default `MeterProvider()` returns this placeholder.
  - `SetMeterProvider` triggers one-time `setDelegate`, which:
    - creates real meter,
    - delegates all cached instruments,
    - re-registers callbacks,
    - clears caches.
- **Risks**:
  - Metrics emitted before delegate may be lost for sync instruments (wrapper no-op behavior until delegate set).
  - Callback re-registration failure is logged via error handler; callback stays undelegated.
  - Lock-based path prioritizes correctness over high-concurrency performance during setup.
- **Study notes**:
  - Instrument dedupe includes description/unit/kind; same name with different metadata yields separate wrappers.
  - `registration.Unregister` is mutex-protected and idempotent.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/propagator.go`

- **Purpose**: Global `TextMapPropagator` proxy with one-time delegate install and noop fallback.
- **Important symbols/config**:
  - `textMapPropagator` fields: `once`, `delegate`, `noop`, mutex.
  - `newTextMapPropagator()` default noop: empty composite propagator.
  - `SetDelegate(...)` ignores `nil`; first call wins due to `sync.Once`.
  - `effectiveDelegate()` chooses `delegate` or `noop`.
- **Dependencies**: `context`, `sync`, `go.opentelemetry.io/otel/propagation`.
- **Integration role**:
  - Used by `state.go` as default global propagator until user/SDK sets one.
  - Ensures early calls to `Inject/Extract/Fields` are safe no-ops.
- **Risks**:
  - Delegate can only be bound once for already-returned default wrapper; later delegate changes rely on replacing global holder in `state.go`.
  - Mutex per call in `effectiveDelegate()` adds minor overhead.
- **Study notes**: Separation between “default wrapper delegation” and “global pointer replacement” is handled in `state.go`.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/state.go`

- **Purpose**: Central global state management for tracer provider, meter provider, propagator, and error handler wiring.
- **Important symbols/config**:
  - Atomic holders:
    - `globalTracer` (`tracerProviderHolder`)
    - `globalPropagators` (`propagatorsHolder`)
    - `globalMeterProvider` (`meterProviderHolder`)
  - One-time delegation guards:
    - `delegateTraceOnce`
    - `delegateTextMapPropagatorOnce`
    - `delegateMeterOnce`
  - `Set*` methods detect self-delegation attempts and log errors.
  - Default constructors return delegating placeholders:
    - `&tracerProvider{}`
    - `newTextMapPropagator()`
    - `&meterProvider{}`
- **Dependencies**:
  - `sync`, `sync/atomic`, `errors`.
  - OTel packages: `trace`, `metric`, `propagation`, `internal/errorhandler`.
- **Integration role**:
  - Bridge between API-level global setters/getters and placeholder implementations (`trace.go`, `meter.go`, `propagator.go`).
  - Guarantees existing placeholders switch to real SDK exactly once.
- **Risks**:
  - Ordering-sensitive behavior: first delegation of default placeholders is one-shot.
  - Passing the same default delegator instance as delegate is explicitly blocked and logged.
- **Study notes**:
  - After first set, atomics store direct user/SDK providers; future getter calls return those directly.

## FILE: `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/otel/internal/global/trace.go`

- **Purpose**: Global tracing proxy implementation with delayed SDK binding and no-op span fallback; includes auto-instrumentation hook point.
- **Important symbols/config**:
  - `tracerProvider`: caches `tracers map[il]*tracer`, later delegates to real `trace.TracerProvider`.
  - `il` key: instrumentation identity `{name, version, schema, attrs}`.
  - `tracer`: holds `delegate atomic.Value`; `Start(...)` delegates if set, else uses `newSpan(...)`.
  - `autoInstEnabled *bool`: global flag pointer for eBPF/auto SDK attachment.
  - `newSpan` marked `//go:noinline` for stable uprobe target.
  - `nonRecordingSpan`: minimal no-op span carrying only `SpanContext`.
- **Dependencies**:
  - `context`, `sync`, `sync/atomic`.
  - OTel tracing packages plus `go.opentelemetry.io/auto/sdk`.
- **Integration role**:
  - Default global tracer provider from `state.go`.
  - Pre-SDK spans are non-recording unless auto-instrumentation flips `autoInstEnabled`.
  - Existing tracers are rewired on `setDelegate`.
- **Risks**:
  - Spans started before delegate remains no-op (by design, non-retroactive).
  - Auto-instrumentation behavior depends on external runtime mutation of `autoInstEnabled`.
  - Locking in provider creation path can serialize tracer creation during delegate swap.
- **Study notes**:
  - `TracerProvider()` on `nonRecordingSpan` returns originating placeholder provider, preserving API expectations even in no-op mode.

