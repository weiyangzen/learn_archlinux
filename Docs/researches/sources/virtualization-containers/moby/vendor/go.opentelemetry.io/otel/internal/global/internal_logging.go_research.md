# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go

Source group: `group-034176-16cd4a844420`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/handler.go`
- **Purpose:** Compatibility shim. Re-exports error handler types from `internal/errorhandler` so older `internal/global` callers keep compiling.
- **Important symbols/config:**
  - `type ErrorHandler = errorhandler.ErrorHandler`
  - `type ErrDelegator = errorhandler.ErrDelegator`
- **Dependencies:** `go.opentelemetry.io/otel/internal/errorhandler`.
- **Integration role:** Lets the rest of `internal/global` (and vendored downstream code) use global error-handler abstractions without duplicating logic.
- **Risks:** Minimal runtime risk; main risk is API drift if upstream aliases are removed/changed.
- **Study notes:** This file is intentionally thin; real behavior is in `internal/errorhandler`.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/instruments.go`
- **Purpose:** Defines deferred/delegating metric instrument wrappers used before a real `metric.Meter` is installed.
- **Important symbols/config:**
  - `unwrapper` interface with `unwrap() metric.Observable`.
  - Async wrappers: `af*` (float64) and `ai*` (int64) observable instruments.
  - Sync wrappers: `sf*` (float64) and `si*` (int64) instruments.
  - Each wrapper stores `name`, option slice, and `delegate atomic.Value`.
  - `setDelegate(m metric.Meter)` creates real instrument and stores it.
  - Sync methods (`Add`, `Record`, `Enabled`) no-op/false until delegate exists.
- **Dependencies:** `context`, `sync/atomic`, `otel/metric`, `otel/metric/embedded`, global `GetErrorHandler()`.
- **Integration role:** Backing types used by `meter.go` placeholder meter; enable API calls before SDK setup, then forward after delegation.
- **Risks:**
  - Pre-delegate sync measurements are dropped silently.
  - `atomic.Value` type assertions assume correct stored type; internal mismatch would panic.
  - Instrument-creation failures are logged via global error handler, not returned during delegate swap.
- **Study notes:** Naming convention helps mapping: `a`=async, `s`=sync, `f/i`=float/int.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go`
- **Purpose:** Internal global logger plumbing for OTel internals.
- **Important symbols/config:**
  - `globalLogger` is `atomic.Pointer[logr.Logger]`.
  - Default logger: `stdr.New(log.New(os.Stderr, "", log.LstdFlags|log.Lshortfile))`.
  - Level conventions: `Warn` uses `V(1)`, `Info` uses `V(4)`, `Debug` uses `V(8)`, `Error` uses `Error(...)`.
- **Dependencies:** stdlib `log`, `os`, `sync/atomic`; `github.com/go-logr/logr`, `github.com/go-logr/stdr`.
- **Integration role:** Used by global package for diagnostic output and self-protection warnings.
- **Risks:** If consumers install logger with low verbosity, non-error diagnostics disappear; pointer swap is safe but caller must pass fully configured logger.
- **Study notes:** This is separate from telemetry export; it is internal SDK/API logging only.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/meter.go`
- **Purpose:** Global placeholder `MeterProvider`/`Meter` that caches instruments and callbacks until a real provider is set, then rebinds.
- **Important symbols/config:**
  - `meterProvider` with `meters map[il]*meter`, `delegate metric.MeterProvider`, mutex.
  - `meter` with `instruments map[instID]delegatedInstrument`, callback `registry list.List`, `delegate metric.Meter`.
  - `instID` key fields: `name`, `description`, `kind reflect.Type`, `unit`.
  - `setDelegate(...)` on provider/meter performs one-time migration of cached meters/instruments/registrations.
  - `RegisterCallback` stores `registration` pre-delegate; later `registration.setDelegate` re-registers callback on real meter.
  - Unwrap helpers: `unwrapInstruments`, `unwrapFloat64Observable`, `unwrapInt64Observable`, `unwrapCallback`.
- **Dependencies:** `container/list`, `context`, `reflect`, `sync`, metric API + embedded interfaces, wrappers from `instruments.go`, `GetErrorHandler()`.
- **Integration role:** Central metric bootstrap path used by `state.go` global meter provider; preserves instrument identity by instrumentation scope + stream identity.
- **Risks:**
  - One-time delegation assumption; repeated reconfiguration not fully supported.
  - Measurements/callback effects before delegate are limited (sync dropped; callback registered but not collected until delegate exists).
  - Callback re-registration failure only reported to error handler.
  - Locking is coarse; acceptable for init path but not high-throughput object creation.
- **Study notes:** `reflect.TypeFor[*type]()` in `instID.kind` is key to distinguishing instrument classes with same name/unit/description.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/propagator.go`
- **Purpose:** Delegating global text-map propagator with safe default no-op composite propagator.
- **Important symbols/config:**
  - `textMapPropagator` fields: mutex, `sync.Once`, `delegate`, `noop`.
  - `newTextMapPropagator()` sets noop via `propagation.NewCompositeTextMapPropagator()`.
  - `SetDelegate` is one-shot (`once.Do`), ignores `nil`.
  - `Inject`, `Extract`, `Fields` forward to `effectiveDelegate()`.
- **Dependencies:** `context`, `sync`, `otel/propagation`.
- **Integration role:** Global propagation bootstrap in `state.go`; ensures callers can inject/extract before explicit SDK setup.
- **Risks:** Delegate is immutable after first set; later attempts to replace global behavior must occur by replacing holder in `state.go`, not mutating existing delegator.
- **Study notes:** Behavior is intentionally conservative to avoid races and mid-flight propagator mutation.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/state.go`
- **Purpose:** Owns global singleton state for tracing, metrics, propagation, and error handling.
- **Important symbols/config:**
  - Atomic holders: `globalTracer`, `globalPropagators`, `globalMeterProvider`.
  - One-time delegation guards: `delegateTraceOnce`, `delegateTextMapPropagatorOnce`, `delegateMeterOnce`.
  - Accessors/mutators: `TracerProvider/SetTracerProvider`, `TextMapPropagator/SetTextMapPropagator`, `MeterProvider/SetMeterProvider`.
  - Self-delegation protection: logs error if setting default delegator to itself.
  - Error handler passthrough: `GetErrorHandler`, `SetErrorHandler`.
  - Defaults: delegating providers (`&tracerProvider{}`, `newTextMapPropagator()`, `&meterProvider{}`).
- **Dependencies:** `errors`, `sync`, `sync/atomic`, internal errorhandler, OTel metric/propagation/trace APIs.
- **Integration role:** Entry point used by OTel global API layer; wires deferred providers to real SDK once configured.
- **Risks:**
  - Semantics are “first delegation of previously returned default objects”; late swaps may not retrofit all old references beyond designed path.
  - Misuse (self-set) leads to no delegate configured and only logged warning.
- **Study notes:** Distinguish two effects on `Set*`: delegate prior default object once, then atomically replace global holder for future lookups.

### FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/internal/global/trace.go`
- **Purpose:** Deferred global tracing implementation: returns placeholder tracers/spans before SDK install, then switches tracers to real provider.
- **Important symbols/config:**
  - `tracerProvider` caches tracers by instrumentation library key `il{name, version, schema, attrs}`.
  - `tracer` holds delegate in `atomic.Value`; `Start` forwards if delegate exists.
  - Pre-delegate path: `newSpan(...)` returns `nonRecordingSpan` unless auto instrumentation is enabled.
  - Auto-instrumentation hook:
    - `autoInstEnabled = new(bool)` global pointer.
    - `newSpan` marked `//go:noinline` and takes `autoSpan *bool` parameter for eBPF uprobe stability.
    - If enabled, uses `go.opentelemetry.io/auto/sdk.TracerProvider()`.
  - `nonRecordingSpan` implements `trace.Span` with no-op methods, carries only `SpanContext`.
- **Dependencies:** `context`, `sync`, `sync/atomic`, `go.opentelemetry.io/auto/sdk`, OTel `attribute/codes/trace`.
- **Integration role:** Trace counterpart to `meter.go`; supports early API usage and handoff to real SDK/global provider in `state.go`.
- **Risks:**
  - Spans started pre-delegate remain non-recording permanently (documented behavior).
  - Coarse locking during tracer creation/delegate swap can affect startup concurrency.
  - Auto-instrumentation path depends on external agent correctly toggling `autoInstEnabled`.
- **Study notes:** This file is critical for understanding OTel’s “safe before init” semantics and the explicit tradeoff: startup convenience over pre-init telemetry capture.

