# Research: sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/oc/exporter.go

Source group: `group-032919-5c3507b18e12`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/oc/errors.go`

**Purpose**
- Maps Go/runtime/containerd-style errors to gRPC status codes for OpenCensus span status reporting and related telemetry.

**Important symbols / configuration**
- `toStatusCode(err error) codes.Code`: central mapper.
- `isAny(err, errs...)`: helper using `errors.Is` across multiple sentinel errors.
- Priority behavior: first normalizes via `errdefs.ToGRPC(err)` and `status.FromError(...)`; only then falls back to local switch mappings.
- TODOs note missing integration with internal HCS/GCS-specific error definitions.

**Dependencies**
- Stdlib sentinels: `os`, `io`, `net`, `errors`.
- gRPC: `google.golang.org/grpc/codes`, `status`.
- containerd error bridge: `github.com/containerd/errdefs/pkg/errgrpc`.

**Integration role**
- Used by span status setting (`SetSpanStatus` in `span.go`) to convert app/runtime errors into canonical gRPC-like telemetry codes.

**Risks**
- Partial mapping coverage: many gRPC codes are commented as unimplemented; unknowns collapse to `codes.Unknown`.
- Internal Windows/HCS error types are intentionally not yet integrated (per TODO), so platform-specific failures may be under-classified.
- Behavior depends on `errors.Is` wrapping quality; non-wrapped custom errors may miss expected mapping.

**Study notes**
- Order matters: containerd/gRPC-native mapping can override local sentinel matching.
- This file is effectively an observability classification layer, not business-logic error handling.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/oc/exporter.go`

**Purpose**
- Implements an OpenCensus `trace.Exporter` (`LogrusExporter`) that emits span data to logrus with consistent correlation fields.

**Important symbols / configuration**
- `LogrusExporter.ExportSpan(s *trace.SpanData)`.
- `spanMessage = "Span"`: fixed log message.
- `_errorCodeKey = logrus.ErrorKey + "Code"` (typically `errorCode`).
- Severity rule: `Info` when `s.Code == 0`, else `Error`; includes error message/code if not already present in attributes.
- Adds standard fields: name, trace/span/parent IDs, start/end/duration, span kind string (`client`/`server`).

**Dependencies**
- Logging: `github.com/sirupsen/logrus`, internal `log` and `logfields`.
- Tracing: `go.opencensus.io/trace`.
- gRPC codes string conversion: `google.golang.org/grpc/codes`.

**Integration role**
- Bridges tracing to structured logs so traces can be correlated in log pipelines even without a dedicated trace backend.

**Risks**
- Potential mismatch in dropped-data warning: condition checks `DroppedAnnotationCount` but emitted `dropped` field uses `DroppedAttributeCount`; may misreport what was dropped.
- High-cardinality span attributes are copied into log fields; can increase log volume/cost and downstream index pressure.
- Error-level span logs rely on `s.Code` semantics from upstream status setting.

**Study notes**
- Optimizes field merge by direct map writes (avoids `WithFields` overhead).
- Preserves preexisting logger context (`entry := log.L.Dup()` then merge), so global/request fields survive.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/Microsoft/hcsshim/internal/oc/span.go`

**Purpose**
- Wrapper utilities around OpenCensus span creation/status to align tracing with internal logging context and error classification.

**Important symbols / configuration**
- `DefaultSampler = trace.AlwaysSample()`: default sampling policy exported for callers.
- `SetSpanStatus(span, err)`: sets `trace.Status` code/message via `toStatusCode`; leaves zero-value status (OK) on `nil`.
- `StartSpan(...)`, `StartSpanWithRemoteParent(...)`: wrappers that call `update(...)`.
- `update(ctx, s)`: if recording events, calls `log.UpdateContext(ctx)` to enrich logging context.
- Exported helpers: `WithServerSpanKind`, `WithClientSpanKind`.
- `spanKindToString(sk int)` maps OC span kind ints to `"client"` / `"server"`.

**Dependencies**
- `go.opencensus.io/trace`.
- Internal logging context helper: `github.com/Microsoft/hcsshim/internal/log`.
- `context` stdlib.

**Integration role**
- Entry point for instrumentation code in this module: ensures spans and logs stay correlated and status codes are standardized.

**Risks**
- `AlwaysSample` can be expensive in high-throughput paths if used broadly.
- Log context enrichment only occurs when `IsRecordingEvents()` is true; behavior varies with sampler/exporter config.
- Status message stores full `err.Error()`; may leak sensitive details if upstream errors include secrets.

**Study notes**
- This file is the glue between tracing lifecycle (`trace.StartSpan*`) and this package’s log exporter conventions.
- `spanKindToString` is shared with exporter for human-readable log output.

