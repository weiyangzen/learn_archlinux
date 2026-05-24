# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/detect/recorder.go

Source group: `group-033703-ba3731f1092a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/detect/detect.go`

- **Purpose**: Central registry and selection logic for OpenTelemetry trace/metric exporters. Supports explicit env-based selection and auto-detection fallback by detector priority.
- **Important symbols/config**:
  - `ExporterDetector` interface with `DetectTraceExporter` and `DetectMetricExporter`.
  - Global `detectors` map + `Register(name, detector, priority)`.
  - Generic `detectExporter[T]` drives both trace and metric selection.
  - `NewSpanExporter` uses `OTEL_TRACES_EXPORTER`; `NewMetricExporter` uses `OTEL_METRICS_EXPORTER`.
  - Built-in `"none"` detector (priority `1000`) returns no-op exporters (`noneSpanExporter`, `noneMetricExporter`), with `IsNone*` helpers.
- **Dependencies**: Go stdlib (`os`, `slices`, `strconv`), `github.com/pkg/errors`, OpenTelemetry SDK trace/metric packages.
- **Integration role**: Shared detection layer used by concrete detector modules (like OTLP) registered via `init()`.
- **Risks/quirks**:
  - `ignoreErrors` appears broken: `strconv.ParseBool("OTEL_IGNORE_ERROR")` parses the literal string, not `os.Getenv(...)`; effect is likely always `false`.
  - Global registry is unsynchronized; safe in normal init-time registration, unsafe for concurrent runtime mutation.
  - Priority sort is ascending (`lower number = higher precedence`), which affects detector override behavior.
- **Study notes**: This file is the extension point. Adding new backends means implementing `ExporterDetector` and calling `Register`.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/detect/otlp.go`

- **Purpose**: Implements OTLP exporter auto-detection/creation for traces and metrics, and registers it as detector `"otlp"` with priority `10`.
- **Important symbols/config**:
  - `otlpExporterDetector` with `DetectTraceExporter` and `DetectMetricExporter`.
  - Activation env checks:
    - Traces: `OTEL_TRACES_EXPORTER=otlp` or OTLP trace/global endpoint vars.
    - Metrics: `OTEL_METRICS_EXPORTER=otlp` or OTLP metric/global endpoint vars.
  - Protocol resolution:
    - Trace: `OTEL_EXPORTER_OTLP_TRACES_PROTOCOL` → `OTEL_EXPORTER_OTLP_PROTOCOL` → default `grpc`.
    - Metric: `OTEL_EXPORTER_OTLP_METRICS_PROTOCOL` → `OTEL_EXPORTER_OTLP_PROTOCOL` → default `grpc`.
  - Supported protocols: `grpc`, `http/protobuf`; others error.
  - Metrics force `DeltaTemporality` via `deltaTemporality`.
- **Dependencies**: OTEL OTLP trace/metric exporters (`grpc` and `http` variants), OTEL SDK metric/trace, `github.com/pkg/errors`.
- **Integration role**: Primary real exporter candidate in detector registry; chosen before `"none"` because of lower priority number.
- **Risks/quirks**:
  - Uses `context.Background()` internally; caller context is ignored during exporter construction.
  - Unsupported protocol strings fail hard with explicit error.
  - No explicit local option wiring (TLS/auth/retry); relies on OTEL env-driven defaults in exporter libs.
- **Study notes**: OTLP detection is “presence-based” (env vars imply enabled), not capability-probing.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/detect/recorder.go`

- **Purpose**: In-memory trace span recorder/exporter for capturing spans per trace ID and retrieving them later (likely for diagnostics/tests/debug flows).
- **Important symbols/config**:
  - Global `Recorder *TraceRecorder`.
  - `TraceRecorder` fields:
    - `sem` (`semaphore.Weighted`) as context-aware mutex.
    - `m map[trace.TraceID]*stubs` stores spans + last-update time.
    - `listeners map[trace.TraceID]int` reference-counts active readers.
    - GC lifecycle (`gcLoop`, `shutdownGC`, `done`).
  - `Record(ctx)` registers listener for current trace and returns one-shot closure yielding collected `[]tracetest.SpanStub`.
  - `ExportSpans` implements span exporter behavior by appending incoming spans.
  - GC removes traces older than 1 minute when no listeners exist.
- **Dependencies**: OTEL SDK trace + `tracetest`, OTEL trace context, `golang.org/x/sync/semaphore`, `github.com/pkg/errors`.
- **Integration role**: Acts like a custom `SpanExporter` and retrieval API around active trace context.
- **Risks/quirks**:
  - Memory can grow if traces are high-volume or listener closures are never called (listener count blocks GC cleanup).
  - `Record`’s returned closure acquires semaphore with `context.Background()`; if semaphore is contended pathologically, it cannot be canceled.
  - Global pointer (`Recorder`) has no synchronization policy shown here.
- **Study notes**: Design favors cancelable lock acquisition in request paths (`Record`, `ExportSpans`) over `sync.Mutex`, then uses periodic GC to bound retention.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/tracing/detect/resource.go`

- **Purpose**: Builds and caches OpenTelemetry `resource.Resource` metadata (service name + SDK identity), with optional one-time override.
- **Important symbols/config**:
  - Globals: `ServiceName`, `detectedResource`, `detectedResourceOnce`.
  - `Resource()` initializes once using:
    - `serviceNameDetector{}` (service name from `ServiceName` or `filepath.Base(os.Args[0])`),
    - `resource.WithFromEnv()` (OTEL resource env vars),
    - `telemetrySDK{}` (`telemetry.sdk.*` attrs, version via `sdk.Version()`).
  - `OverrideResource(res)` sets cached resource only if called before first `Resource()`.
  - Semantic convention constants: schema URL `https://opentelemetry.io/schemas/1.37.0`, keys for `service.name` and telemetry SDK attrs.
- **Dependencies**: OTEL core (`otel`, `attribute`), OTEL SDK/resource, stdlib (`os`, `filepath`, `sync`, `context`).
- **Integration role**: Common resource provider for tracing/metrics initialization; ensures stable process-wide metadata.
- **Risks/quirks**:
  - One-time cache means later env/global changes are ignored.
  - `OverrideResource` silently becomes no-op after first `Resource()` call.
  - If `resource.New(...)` errors, it is reported via `otel.Handle(err)`; callers still get whatever `res` returned (potentially partial/empty).
- **Study notes**: This is a process-level singleton configuration point; initialization order matters (`ServiceName`/`OverrideResource` must be set early).

