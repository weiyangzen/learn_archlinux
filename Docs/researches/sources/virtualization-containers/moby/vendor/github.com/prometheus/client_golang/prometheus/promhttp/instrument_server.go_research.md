# Research: sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_server.go

Source group: `group-033897-d161f7f6d1f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/delegator.go`

**Purpose**  
Wraps `http.ResponseWriter` so promhttp middleware can safely observe status code, bytes written, and header-write timing while preserving optional interfaces (`Flusher`, `Hijacker`, `ReaderFrom`, `Pusher`, deprecated `CloseNotifier`).

**Important symbols / configuration**  
- `delegator` interface: adds `Status()` and `Written()` to `http.ResponseWriter`.
- `responseWriterDelegator`: tracks `status`, `written`, `wroteHeader`, and optional `observeWriteHeader` callback.
- `WriteHeader`/`Write`: enforce first-header observation and default status `200` behavior.
- `Unwrap()`: supports `http.ResponseController` unwrapping.
- Bitmask flags (`closeNotifier`, `flusher`, `hijacker`, `readerFrom`, `pusher`) + `pickDelegator[32]`: precomputed constructors for all interface combinations.
- `newDelegator`: inspects underlying writer capabilities and returns matching wrapped type.

**Dependencies**  
- Go stdlib: `net/http`, `io`, `net`, `bufio`.
- Used by server instrumentation in `instrument_server.go`.

**Integration role**  
Core plumbing for middleware metrics correctness: status code labels, response size metrics, and “time to write header” measurement all rely on this wrapper preserving writer semantics.

**Risks / edge cases**  
- Maintenance burden: manual 32-entry `pickDelegator` matrix can drift if interfaces evolve.
- Uses deprecated `http.CloseNotifier` for compatibility.
- Assumes type assertions remain valid after capability detection (safe in current flow).
- Header observation only on first `WriteHeader`; repeated calls still delegated (intentional bug transparency).

**Study notes**  
- Key design tradeoff: interface preservation vs metric observability.
- `ReadFrom` and `Flush` paths explicitly trigger implicit `200` handling for consistency.

---

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/http.go`

**Purpose**  
Implements Prometheus metrics exposition HTTP handler (`Handler`, `HandlerFor*`) and default handler instrumentation; handles gather, encoding negotiation, compression, concurrency limits, timeout wrapping, and error policy.

**Important symbols / configuration**  
- `Handler()`: default gatherer + default registerer + metric-handler instrumentation.
- `HandlerFor`, `HandlerForTransactional`: customizable gatherer and `HandlerOpts`.
- `HandlerOpts`: major knobs:
  - `ErrorHandling` (`HTTPErrorOnError`, `ContinueOnError`, `PanicOnError`)
  - `Registry` (register internal error counter)
  - `DisableCompression`, `OfferedCompressions`
  - `MaxRequestsInFlight`, `Timeout`
  - OpenMetrics toggles
  - `ProcessStartTime` response header.
- Compression negotiation:
  - `Compression` enum: `identity`, `gzip`, `zstd`
  - `defaultCompressionFormats()`
  - `negotiateEncodingWriter(...)`
  - `gzipPool` reuse for performance.
- Internal error metric: `promhttp_metric_handler_errors_total{cause="gathering|encoding"}`.
- `InstrumentMetricHandler`: adds scrape counter + in-flight gauge middleware.

**Dependencies**  
- Prometheus libs: `prometheus`, `expfmt`, promhttp `internal` (zstd writer), bundled `httputil` for content-encoding negotiation.
- Go stdlib: `net/http`, `compress/gzip`, `sync`, `time`, etc.
- Server middleware from `instrument_server.go`.

**Integration role**  
Primary exporter endpoint implementation used by applications (and here via vendored moby dependency). Bridges collector gathering to wire format with operational safeguards.

**Risks / edge cases**  
- `TimeoutHandler` doesn’t stop collector work; can waste backend resources on slow collectors.
- Encoding failure after partial write cannot cleanly return HTTP 500.
- `ContinueOnError` may expose partial metrics; monitoring users must understand semantics.
- Compression fallback behavior depends on negotiation + offered list correctness.

**Study notes**  
- `Handler()` is opinionated and globally instrumented; `HandlerFor` is the extension point.
- Process start time header is experimental and format-adjacent, not standard Prometheus text contract.

---

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_client.go`

**Purpose**  
Client-side HTTP instrumentation middleware for `http.RoundTripper`: in-flight gauge, request counter, duration observer, and detailed phase timing via `httptrace`.

**Important symbols / configuration**  
- `RoundTripperFunc`: function adapter to `http.RoundTripper`.
- `InstrumentRoundTripperInFlight`: increments/decrements gauge around request.
- `InstrumentRoundTripperCounter`: counts successful round trips, optional labels (`code`, `method`, context-derived labels, exemplars).
- `InstrumentRoundTripperDuration`: observes latency for successful round trips.
- `InstrumentTrace` struct + `InstrumentRoundTripperTrace`: hook callbacks for DNS/connect/TLS/headers/first byte/write phases.

**Dependencies**  
- Go stdlib: `net/http`, `net/http/httptrace`, `crypto/tls`, `time`.
- Shared label/options helpers from `instrument_server.go` and `option.go`.
- Prometheus client types.

**Integration role**  
Outbound observability layer for HTTP clients; complements server instrumentation to measure both service handling and dependency call behavior.

**Risks / edge cases**  
- Metrics skipped on transport error/panic by design (may hide failure volume unless separately tracked).
- `httptrace` callback coverage depends on underlying transport behavior.
- Label cardinality risk if dynamic labels or extra methods are misused.

**Study notes**  
- Uses same label validation/sanitization conventions as server middleware.
- Exemplar/context plumbing is shared through `Option` API.

---

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/instrument_server.go`

**Purpose**  
Server-side HTTP middleware instrumentation: in-flight, duration, counter, time-to-first-header, request size, response size, plus label-validation/sanitization helpers.

**Important symbols / configuration**  
- Metric wrappers:
  - `InstrumentHandlerInFlight`
  - `InstrumentHandlerDuration`
  - `InstrumentHandlerCounter`
  - `InstrumentHandlerTimeToWriteHeader`
  - `InstrumentHandlerRequestSize`
  - `InstrumentHandlerResponseSize`
- Exemplar helpers: `observeWithExemplar`, `addWithExemplar`.
- Label machinery:
  - `checkLabels` enforces only `code`/`method` dynamic labels.
  - `isLabelCurried` detects already-curried labels.
  - `labels`, `sanitizeMethod`, `sanitizeCode`.
- Size helper: `computeApproximateRequestSize`.
- Uses `newDelegator(...)` extensively for status/bytes/header timing capture.

**Dependencies**  
- Prometheus client + DTO model (`client_model/go`) for label introspection hack.
- Go stdlib: `net/http`, `time`, `strings`, `strconv`, `errors`.
- `option.go` for dynamic methods/labels/exemplars.

**Integration role**  
Core middleware toolkit used directly and by `http.go`’s `InstrumentMetricHandler`; enforces a constrained, stable labeling model for low-cardinality operational metrics.

**Risks / edge cases**  
- `checkLabels` is intentionally “hacky” (magic const metric probing); brittle if collector internals/contracts change.
- Panics on unsupported label setups or unsupported vec types.
- `sanitizeCode` maps unset status (`0`) to `200`, which may mask handlers that forgot explicit status writes.
- Request size is approximate, not exact wire size.

**Study notes**  
- Strong emphasis on guarding metric cardinality and compatibility.
- Delegator integration is essential for correct status/size measurement when handlers omit `WriteHeader`.

---

## `sources/virtualization-containers/moby/vendor/github.com/prometheus/client_golang/prometheus/promhttp/option.go`

**Purpose**  
Defines shared option system for both handler and round-tripper instrumentation, mainly for method allowlist extension, exemplar extraction, and context-derived dynamic labels.

**Important symbols / configuration**  
- `Option` interface + `optionApplyFunc` functional-option pattern.
- Internal `options` struct:
  - `extraMethods`
  - `getExemplarFn`
  - `extraLabelsFromCtx`
- `defaultOptions()` sets exemplar function to noop (`nil` labels).
- `emptyDynamicLabels()` prebuilds empty-label map for currying checks.
- Public options:
  - `WithExtraMethods(...)`
  - `WithExemplarFromContext(fn)`
  - `WithLabelFromCtx(name, fn)`.

**Dependencies**  
- `context` stdlib.
- `prometheus.Labels`.
- Consumed by both `instrument_server.go` and `instrument_client.go`.

**Integration role**  
Cross-cutting customization layer that keeps instrumentation APIs consistent across inbound/outbound HTTP metrics.

**Risks / edge cases**  
- `WithLabelFromCtx` can create high-cardinality labels if resolver returns unbounded values.
- Exemplar function must align with metric support; wrappers handle noop fallback but type expectations still matter in exemplar paths.

**Study notes**  
- Design keeps base APIs simple while enabling advanced correlation (trace IDs, tenant labels, exemplar linking) through context.

