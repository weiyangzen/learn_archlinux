# Research: sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go

Source group: `group-035544-04ca27574ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/handler.go`
- **Purpose:** Backward-compatibility shim that re-exports error handler types from `internal/errorhandler` under `internal/global`.
- **Important symbols/config:** `type ErrorHandler = errorhandler.ErrorHandler`, `type ErrDelegator = errorhandler.ErrDelegator` are aliases, not wrappers.
- **Dependencies:** `go.opentelemetry.io/otel/internal/errorhandler`.
- **Integration role:** Keeps older internal/global callers compiling while centralizing implementation in `errorhandler`.
- **Risks:** Minimal runtime risk; main risk is confusion over where behavior actually lives.
- **Study notes:** Treat as API-surface compatibility glue only; inspect `internal/errorhandler` for actual semantics.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/instruments.go`
- **Purpose:** Defines deferred/delegating metric instrument placeholders used before a real `metric.Meter` is installed.
- **Important symbols/config:** `unwrapper` interface; async wrappers (`af*`, `ai*`) with `unwrap()`; sync wrappers (`sf*`, `si*`) implementing `Add/Record/Enabled`; each stores `name`, option slice, and `atomic.Value` delegate.
- **Dependencies:** `context`, `sync/atomic`, `go.opentelemetry.io/otel/metric`, `metric/embedded`, global `GetErrorHandler()`.
- **Integration role:** Used by global `meter` placeholder (`meter.go`) so instruments created pre-SDK can be switched to real instruments later via `setDelegate`.
- **Risks:** Pre-delegate sync operations are dropped silently (`Add/Record` no-op, `Enabled=false`); delegate creation errors only go to error handler; many type assertions depend on correct internal pairing.
- **Study notes:** Key pattern is “capture metadata now, instantiate real instrument later”; async instruments additionally support unwrapping for callback registration flow.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/internal_logging.go`
- **Purpose:** Global internal logger plumbing for OTel API/SDK internals.
- **Important symbols/config:** `globalLogger` is `atomic.Pointer[logr.Logger]`; default logger is `stdr` over stdlib `log` to `stderr`; verbosity mapping: Warn `V(1)`, Info `V(4)`, Debug `V(8)`.
- **Dependencies:** stdlib `log`, `os`, `sync/atomic`; `github.com/go-logr/logr`, `github.com/go-logr/stdr`.
- **Integration role:** Central logging helpers (`Info`, `Warn`, `Debug`, `Error`) used across global internals.
- **Risks:** Pointer-to-local logger value is safe due to escape analysis, but design may look odd; low-verbosity defaults can hide non-error diagnostics unless custom logger is configured.
- **Study notes:** Behavior is entirely logger-dependent; severity is encoded via logr verbosity, not distinct logger methods except `Error`.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/meter.go`
- **Purpose:** Implements deferred global `metric.MeterProvider`/`Meter` that caches meters, instruments, and callbacks until a real provider is set.
- **Important symbols/config:** `meterProvider` (`mtx`, `meters map[il]*meter`, `delegate`); `meter` (`instruments map[instID]delegatedInstrument`, callback `registry list.List`, `delegate`); `instID` key uses name/description/unit/type; `registration` handles callback unregistration and migration.
- **Dependencies:** `container/list`, `context`, `reflect`, `sync`, OTel `metric` + `embedded`; instrument wrappers from `instruments.go`; shared `il` type from `trace.go`; `GetErrorHandler`.
- **Integration role:** `state.go` initializes this as default global meter provider, then one-time swaps to SDK provider via `setDelegate`, replaying instruments and callbacks.
- **Risks:** Any sync measurements made pre-delegate are lost; callback migration failure logs error and leaves old registration state; locking is coarse (provider/meter mutex) and could serialize hot paths before delegation.
- **Study notes:** `reflect.TypeFor[*type]()` is used to distinguish instrument kinds in cache keys; callback path uses unwrapping helpers to pass real observables to delegate SDK.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/propagator.go`
- **Purpose:** Deferred global `TextMapPropagator` that forwards to noop composite until real propagator is set.
- **Important symbols/config:** `textMapPropagator` with `sync.Once`-guarded `SetDelegate`; `effectiveDelegate()` returns delegate or noop.
- **Dependencies:** `context`, `sync`, `go.opentelemetry.io/otel/propagation`.
- **Integration role:** Backing type used by `state.go` global propagator initialization and one-time delegation behavior.
- **Risks:** `SetDelegate` is one-shot; later attempts are ignored at this object level; `effectiveDelegate` takes a mutex each call (small overhead).
- **Study notes:** Noop is `propagation.NewCompositeTextMapPropagator()` with no members, so inject/extract are effectively inert until configured.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/state.go`
- **Purpose:** Owns global singleton state and setters/getters for tracer provider, meter provider, propagator, and error handler.
- **Important symbols/config:** atomic holder structs (`tracerProviderHolder`, `propagatorsHolder`, `meterProviderHolder`); defaults from `default*` functions; one-time delegation guards via `sync.Once` (`delegateTraceOnce`, etc.); self-delegation protection emits `Error(...)`.
- **Dependencies:** `errors`, `sync`, `sync/atomic`, OTel `trace`, `metric`, `propagation`, internal `errorhandler`.
- **Integration role:** Central bootstrap point: returns default delegating implementations first, then swaps global pointers and triggers delegate handoff exactly once.
- **Risks:** First delegation is sticky for already-returned placeholder objects; repeated `Set*Provider` changes update global return value but do not rewire previously delegated placeholders; subtle behavior if apps set providers multiple times.
- **Study notes:** Distinguish two layers: global atomic current value can change many times, but “bridge old placeholder to real SDK” is intentionally one-time.

### `sources/virtualization-containers/podman/vendor/go.opentelemetry.io/otel/internal/global/trace.go`
- **Purpose:** Deferred global tracing implementation: no-op spans before SDK setup, with later tracer delegation; includes auto-instrumentation hook path.
- **Important symbols/config:** `tracerProvider` caches `tracers map[il]*tracer`; `tracer` uses `atomic.Value delegate`; `Start` routes to delegate or `newSpan`; `autoInstEnabled` (`*bool`) toggles fallback to `go.opentelemetry.io/auto/sdk` tracer; `nonRecordingSpan` is explicit no-op span.
- **Dependencies:** `context`, `sync`, `sync/atomic`; OTel `trace`, `attribute`, `codes`, `trace/embedded`; `go.opentelemetry.io/auto/sdk`.
- **Integration role:** Default tracer provider in `state.go`; supports late SDK install and eBPF/auto-instrumentation attach semantics without crashing early instrumentation calls.
- **Risks:** Spans started before delegate install remain non-recording forever (by design); reliance on external auto-instrumentation to flip `autoInstEnabled`; map/mutex path can bottleneck early startup if many tracers are created.
- **Study notes:** `newSpan` is marked `//go:noinline` specifically to provide a stable probe point and pointer parameter for auto-instrumentation.

