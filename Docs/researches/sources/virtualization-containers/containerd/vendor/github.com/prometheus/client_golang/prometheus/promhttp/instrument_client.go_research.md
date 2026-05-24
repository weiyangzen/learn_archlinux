# Research: sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_client.go

Source group: `group-028961-4297ac8746ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/delegator.go`

- **Purpose**: Wraps `http.ResponseWriter` so instrumentation can reliably read HTTP status and bytes written, while preserving optional interfaces (`Flusher`, `Hijacker`, `Pusher`, etc.).
- **Important symbols/config**:
  - `delegator` interface: `Status()` + `Written()` on top of `http.ResponseWriter`.
  - `responseWriterDelegator`: tracks `status`, `written`, `wroteHeader`; runs `observeWriteHeader` callback once.
  - `pickDelegator[32]`: precomputed wrappers for all bitmask combinations of optional interfaces.
  - `newDelegator(...)`: detects supported interfaces and selects matching wrapper.
- **Dependencies**: stdlib `net/http`, `io`, `net`, `bufio`; relies on runtime type assertions against optional HTTP interfaces.
- **Integration role**: Core utility used by server instrumentation middleware (`instrument_server.go`) to capture status/size/timing without breaking behavior expected by upstream handlers.
- **Risks**:
  - Interface matrix is manual and verbose; easy to break when Go adds/changes interfaces.
  - Uses deprecated `http.CloseNotifier` for compatibility.
  - Relies on correct forwarding semantics; subtle bugs would skew metrics.
- **Study notes**:
  - `Unwrap()` is important for `http.ResponseController` interoperability.
  - `Write`/`Flush`/`ReadFrom` force implicit `200` via `WriteHeader` path, matching net/http defaults and enabling timing callback correctness.

## `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/http.go`

- **Purpose**: Implements metrics exposition handlers (`/metrics`) with error handling, compression/content-negotiation, optional timeout, and self-instrumentation.
- **Important symbols/config**:
  - Entry points: `Handler()`, `HandlerFor(...)`, `HandlerForTransactional(...)`.
  - `HandlerOpts`: key controls (`ErrorHandling`, `Registry`, `DisableCompression`, `OfferedCompressions`, `MaxRequestsInFlight`, `Timeout`, OpenMetrics flags, `ProcessStartTime`).
  - `InstrumentMetricHandler(...)`: adds request counter + in-flight gauge for scrape endpoint.
  - `negotiateEncodingWriter(...)`: chooses `identity`/`gzip`/`zstd`; uses pool for gzip writers.
- **Dependencies**:
  - Prometheus packages (`prometheus`, `expfmt`) for gather/encode.
  - Internal helpers: `httputil.NegotiateContentEncoding`, optional `internal.NewZstdWriter`.
  - stdlib `http`, `compress/gzip`, `time`, `sync`, etc.
- **Integration role**: This is the exported façade used by applications (including vendored consumers like containerd) to expose metrics with standardized behavior.
- **Risks**:
  - `TimeoutHandler` does not stop background collector work; expensive collectors may continue after timeout.
  - `ContinueOnError` can hide partial failures unless error counter/logging is monitored.
  - Compression negotiation fallback behavior may surprise operators if offered encodings are misconfigured.
- **Study notes**:
  - Error metric `promhttp_metric_handler_errors_total` is separate from request status metrics.
  - OpenMetrics created-samples option can increase cardinality if scrape pipeline is not prepared.

## `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_client.go`

- **Purpose**: Client-side HTTP instrumentation middleware for `http.RoundTripper`.
- **Important symbols/config**:
  - `RoundTripperFunc`: adapter to compose middleware.
  - `InstrumentRoundTripperInFlight`: gauge for active outbound requests.
  - `InstrumentRoundTripperCounter`: increments by status/method labels.
  - `InstrumentRoundTripperDuration`: observes latency.
  - `InstrumentRoundTripperTrace`: hooks into `httptrace.ClientTrace` phases (DNS, connect, TLS, first byte, etc.).
- **Dependencies**: stdlib `http`, `httptrace`, `tls`, `time`; Prometheus metric interfaces; shared option/label logic from other promhttp files.
- **Integration role**: Lets services instrument outbound HTTP dependencies consistently with server-side labeling and exemplar options.
- **Risks**:
  - No observations on transport error/panic paths (intentional but can undercount failures unless separately tracked).
  - High-cardinality risks if extra labels from context are uncontrolled.
  - Trace hooks are callback-based; user-provided observers must be efficient.
- **Study notes**:
  - Label validation is strict (`code`/`method` plus optional dynamic labels via options path).
  - Exemplar support is opt-in via `WithExemplarFromContext`.

## `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_server.go`

- **Purpose**: Server-side middleware suite to instrument inbound handlers (in-flight, duration, counters, TTFB-to-header, request size, response size).
- **Important symbols/config**:
  - Middleware: `InstrumentHandlerInFlight`, `InstrumentHandlerDuration`, `InstrumentHandlerCounter`, `InstrumentHandlerTimeToWriteHeader`, `InstrumentHandlerRequestSize`, `InstrumentHandlerResponseSize`.
  - Label plumbing: `checkLabels`, `labels`, `sanitizeMethod`, `sanitizeCode`.
  - Exemplar wrappers: `observeWithExemplar`, `addWithExemplar`.
  - Request-size estimator: `computeApproximateRequestSize`.
- **Dependencies**:
  - `delegator.go` for status/body tracking and write-header callback.
  - Prometheus client interfaces and DTO proto (`client_model/go`) for label inspection hack.
- **Integration role**: Foundational observability middleware layer used directly and by higher-level helpers (e.g., `InstrumentMetricHandler`).
- **Risks**:
  - `checkLabels` uses hacky descriptor probing (`magicString`, temporary metric construction); brittle if Prometheus internals change.
  - `sanitizeMethod` collapses unknown methods to `"unknown"` unless explicitly extended.
  - Approximate request size intentionally excludes some runtime factors; not wire-accurate.
- **Study notes**:
  - Status `0` is normalized to `200` to mirror net/http behavior.
  - Middleware measures only successful completion paths (panic paths intentionally unobserved in several functions).

## `sources/virtualization-containers/containerd/vendor/github.com/prometheus/client_golang/prometheus/promhttp/option.go`

- **Purpose**: Shared option system for both handler and round-tripper instrumentation APIs.
- **Important symbols/config**:
  - `Option` interface with internal `apply(*options)`.
  - `options` fields: `extraMethods`, `getExemplarFn`, `extraLabelsFromCtx`.
  - Builders: `WithExtraMethods`, `WithExemplarFromContext`, `WithLabelFromCtx`.
  - `emptyDynamicLabels()` seeds currying/label validation with dynamic label keys.
- **Dependencies**: `context`, Prometheus `Labels`.
- **Integration role**: Cross-cutting configuration channel used by both `instrument_server.go` and `instrument_client.go` for extensibility without API explosion.
- **Risks**:
  - User-provided context label resolvers can create high-cardinality or expensive per-request label generation.
  - `WithExtraMethods` replaces `extraMethods` list in this call path (not additive across repeated calls unless caller handles it).
- **Study notes**:
  - Default exemplar function returns `nil`, making exemplar operations no-op-safe.
  - Dynamic label names are registered up front so metric vec currying/validation succeeds before request-time resolution.

