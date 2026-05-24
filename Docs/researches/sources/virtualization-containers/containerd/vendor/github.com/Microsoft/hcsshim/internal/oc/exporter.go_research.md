# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/oc/exporter.go

Source group: `group-028672-871a2f282783`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/oc/errors.go`
- **Purpose**: Normalize Go/runtime/containerd errors into gRPC status codes for tracing/telemetry status reporting.
- **Important symbols/config**:
  - `toStatusCode(err error) codes.Code`: primary mapper.
  - `isAny(err, errs...)`: helper using `errors.Is` across multiple sentinels.
  - Uses `errdefs.ToGRPC` + `status.FromError` first, then fallback mapping for `os`, `net`, `io` sentinel errors.
- **Dependencies**:
  - `github.com/containerd/errdefs/pkg/errgrpc` for containerd error-to-gRPC wrapping.
  - `google.golang.org/grpc/{codes,status}` for canonical codes.
  - stdlib `errors`, `io`, `net`, `os`.
- **Integration role**: Called by span status logic (`SetSpanStatus`) to keep trace error codes aligned with gRPC/containerd semantics.
- **Risks/limitations**:
  - Large set of gRPC codes intentionally unmapped (commented placeholders), so many errors collapse to `codes.Unknown`.
  - `todo` notes indicate known cross-package error taxonomy gaps (HCS/GCS-specific errors not fully represented).
- **Study notes**:
  - Mapping order matters: explicit gRPC/containerd interpretation wins before sentinel checks.
  - Good place to extend when adding new platform-specific error types.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/oc/exporter.go`
- **Purpose**: OpenCensus `trace.Exporter` implementation that writes span data to logrus with correlation fields.
- **Important symbols/config**:
  - `LogrusExporter` implements `trace.Exporter`.
  - `ExportSpan(*trace.SpanData)` builds merged log fields from base logger + span attributes.
  - `_errorCodeKey = logrus.ErrorKey + "Code"` (typically `errorCode`).
  - `spanMessage = "Span %s"`.
- **Dependencies**:
  - `go.opencensus.io/trace` for span export contract.
  - `github.com/sirupsen/logrus` for structured logging.
  - Internal `log` and `logfields` for logger context/canonical field keys.
  - `google.golang.org/grpc/codes` for readable status names.
- **Integration role**: Final telemetry sink that turns spans into structured logs for observability/correlation (trace/span IDs, timing, status).
- **Risks/limitations**:
  - Comment states annotations are unsupported; only attributes are emitted.
  - Condition checks `DroppedAnnotationCount > 0` but logs `DroppedAttributeCount`; mismatch may obscure true drop source.
  - Error fields are only injected if absent; conflicting attribute keys can mask exporter-provided error/status fields.
- **Study notes**:
  - Uses direct `entry.Data` construction for perf (avoids `WithFields` overhead).
  - Log timestamp is set to `s.StartTime`, not emit time, which affects log ordering interpretation.

### `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/oc/span.go`
- **Purpose**: Thin tracing helpers around OpenCensus span start/status behavior with logging-context integration.
- **Important symbols/config**:
  - `DefaultSampler = trace.AlwaysSample()`.
  - `SetSpanStatus(span, err)` sets OK on `nil`, else maps via `toStatusCode` and error text.
  - `StartSpan(...)` and `StartSpanWithRemoteParent(...)` wrap OpenCensus constructors.
  - `update(ctx, s)` calls `log.UpdateContext(ctx)` only when `s.IsRecordingEvents()`.
  - `WithServerSpanKind`, `WithClientSpanKind` exported convenience options.
  - `spanKindToString(int)` maps client/server for logging.
- **Dependencies**:
  - `go.opencensus.io/trace`.
  - internal `log` package for context-bound logger enrichment.
  - local `toStatusCode` from `errors.go`.
- **Integration role**: Entry-point utilities used by call sites to ensure spans and logs stay correlated and status-coded consistently.
- **Risks/limitations**:
  - Depends on sampling/recording state; when not recording, context logger enrichment is skipped.
  - Status message uses raw `err.Error()`, which may expose low-level/internal text in logs/telemetry.
- **Study notes**:
  - This file is the glue between tracing lifecycle and logging context propagation.
  - `With*SpanKind` constants simplify consistent caller usage and feed `spanKindToString` in exporter output.

