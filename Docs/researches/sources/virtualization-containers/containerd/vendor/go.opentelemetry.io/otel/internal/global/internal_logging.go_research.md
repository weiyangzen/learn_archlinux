# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go

Source group: `group-029074-acb850b4ee50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `handler.go`
- **Purpose:** Backward-compatibility shim in `internal/global` for error handling types after internals moved to `internal/errorhandler`.
- **Important symbols/configuration:** Type aliases `ErrorHandler` and `ErrDelegator` (not wrappers), so behavior is exactly the target types.
- **Dependencies:** `go.opentelemetry.io/otel/internal/errorhandler`.
- **Integration role:** Lets older callers importing `internal/global` continue compiling without changing type references.
- **Risks:** As aliases, any semantic/API changes in `errorhandler` immediately propagate here; no isolation layer.
- **Study notes:** This file is compatibility glue only; real logic is in `internal/errorhandler`.

## `instruments.go`
- **Purpose:** Defines deferred/delegating metric instrument placeholders used before a real SDK `Meter` is installed.
- **Important symbols/configuration:**  
  - Async wrappers: `af*` (float64 observable), `ai*` (int64 observable), each implements `unwrapper` + relevant `metric.*Observable*`.  
  - Sync wrappers: `sf*`/`si*` instruments implement add/record/enabled methods that no-op until delegate exists.  
  - `delegate atomic.Value` on each instrument for lock-free read after initialization.  
  - `setDelegate` creates real instrument via SDK meter; errors routed to `GetErrorHandler().Handle(err)`.
- **Dependencies:** `context`, `sync/atomic`, `go.opentelemetry.io/otel/metric`, `metric/embedded`, plus global error handler in this package.
- **Integration role:** Works with `meter.go` placeholder meter so user code can create instruments early and continue functioning once SDK is set.
- **Risks:**  
  - Pre-delegate sync calls are dropped (`Add`/`Record` no-op).  
  - `Enabled` returns `false` pre-delegate, which may alter control flow for callers checking it.  
  - Delegate creation failure is only reported via error handler; callers of instrument constructors may already have “successful” placeholder objects.
- **Study notes:** Naming pattern encodes numeric type + sync/async (`a/s` + `f/i`); useful when tracing instrument lifecycle.

## `internal_logging.go`
- **Purpose:** Package-internal global logger facade for OTel internals with adjustable verbosity via `logr`.
- **Important symbols/configuration:**  
  - `globalLogger` is `atomic.Pointer[logr.Logger]`, initialized to `stdr` logger on stderr (`log.LstdFlags|log.Lshortfile`).  
  - Levels: `Warn` uses `V(1)`, `Info` `V(4)`, `Debug` `V(8)`, `Error` always emitted.
- **Dependencies:** stdlib `log`, `os`, `sync/atomic`; `github.com/go-logr/logr`, `github.com/go-logr/stdr`.
- **Integration role:** Shared internal logging path for diagnostics/errors in global bootstrap components.
- **Risks:**  
  - Default logger effectively emphasizes errors; warn/info/debug visibility depends on injected logger verbosity config.  
  - Pointer swap is atomic, but logger behavior/config consistency is caller-managed.
- **Study notes:** `SetLogger` replaces logger wholesale; no merge of prior sink/options.

## `meter.go`
- **Purpose:** Deferred global `MeterProvider`/`Meter` implementation that caches meters, instruments, and callbacks until real SDK provider is installed, then migrates delegation.
- **Important symbols/configuration:**  
  - `meterProvider` with `meters map[il]*meter`, `delegate metric.MeterProvider`, guarded by mutex.  
  - `meter` caches instruments by `instID{name,description,kind,unit}` and callback registrations in `list.List`.  
  - `setDelegate` migrates all cached instruments (`delegatedInstrument.setDelegate`) and callbacks (`registration.setDelegate`), then clears caches.  
  - `RegisterCallback` stores registrations pre-delegate; `unwrapCallback`/`unwrapObs`/`unwrapInstruments` convert placeholder observables to real delegates for observer calls.
- **Dependencies:** `container/list`, `context`, `reflect`, `sync`, OTel metric APIs + embedded interfaces, plus wrappers from `instruments.go`.
- **Integration role:** Core metric side of global bootstrap in `state.go` (`SetMeterProvider` triggers one-time migration).
- **Risks:**  
  - All pre-delegate metric data points are effectively no-op until delegate exists.  
  - Callback registration can succeed pre-delegate but later fail during delegate migration (error handler path).  
  - `instID` includes description/unit/type; slight option differences produce distinct cached instruments.
- **Study notes:** `reflect.TypeFor[*... ]()` is used as the stable instrument-kind discriminator across wrapper types.

## `propagator.go`
- **Purpose:** One-time delegating global `TextMapPropagator` wrapper with no-op default.
- **Important symbols/configuration:**  
  - `textMapPropagator` fields: `once sync.Once`, `delegate`, `noop`.  
  - `newTextMapPropagator()` default is `propagation.NewCompositeTextMapPropagator()` (empty/no-op composite).  
  - `SetDelegate` ignores `nil` and only applies first non-nil delegate.
- **Dependencies:** `context`, `sync`, `go.opentelemetry.io/otel/propagation`.
- **Integration role:** Used by `state.go` as initial global propagator; supports early object references that later forward to real propagator.
- **Risks:**  
  - Subsequent delegate updates are intentionally ignored in this wrapper instance (only first takes effect).  
  - `effectiveDelegate` takes mutex on each call (simple but adds lock per inject/extract/fields).
- **Study notes:** In `state.go`, global holder can still be swapped to a new propagator object; this file’s `once` behavior applies per wrapper instance.

## `state.go`
- **Purpose:** Central global state manager for tracer provider, meter provider, propagator, and error handler wiring.
- **Important symbols/configuration:**  
  - Atomic holders: `globalTracer`, `globalPropagators`, `globalMeterProvider` storing typed wrapper structs.  
  - One-time migration guards: `delegateTraceOnce`, `delegateTextMapPropagatorOnce`, `delegateMeterOnce`.  
  - Defaults: delegating placeholders (`&tracerProvider{}`, `newTextMapPropagator()`, `&meterProvider{}`).
- **Dependencies:** `errors`, `sync`, `sync/atomic`; OTel `trace`, `metric`, `propagation`; `internal/errorhandler`.
- **Integration role:** Entry point for `Set*`/`Get*` semantics used by OTel global API; ensures pre-created placeholder objects can be delegated once.
- **Risks:**  
  - Defensive self-delegation checks log errors but do not panic; misconfiguration can silently leave no delegate path except logs.  
  - Only first delegation updates already-returned placeholder instances; later `Set*` calls replace global holder but do not rewire prior placeholders again.
- **Study notes:** This dual behavior (one-time retroactive delegation + subsequent global replacement) is key to understanding “old references vs new lookups”.

## `trace.go`
- **Purpose:** Deferred global tracer provider/tracer implementation with optional auto-instrumentation hook; pre-SDK spans are non-recording.
- **Important symbols/configuration:**  
  - `tracerProvider` caches tracers by `il{name,version,schema,attrs}` until delegate set.  
  - `tracer` uses `atomic.Value delegate`; `Start` forwards when delegate exists, otherwise calls `newSpan`.  
  - `autoInstEnabled` is `*bool` global hook point; `newSpan` is `//go:noinline` to support eBPF uprobe attachment by auto SDK.  
  - `nonRecordingSpan` implements `trace.Span` no-op methods while preserving `SpanContext` and `TracerProvider()`.
- **Dependencies:** `context`, `sync`, `sync/atomic`; `go.opentelemetry.io/auto/sdk`; OTel `trace`, `attribute`, `codes`, embedded trace interfaces.
- **Integration role:** Trace side counterpart to `meter.go`; used via `state.go` global tracer provider setup and one-time delegation.
- **Risks:**  
  - Spans started before delegate setup remain non-recording permanently (by design).  
  - Auto-instrumentation path depends on external actor flipping `autoInstEnabled`; otherwise fallback is no-op spans.  
  - Delegation swap locks tracer creation during migration; expected infrequent but could affect startup hotspots.
- **Study notes:** This file encodes explicit compatibility with out-of-process auto instrumentation, not just SDK-late-init behavior.

