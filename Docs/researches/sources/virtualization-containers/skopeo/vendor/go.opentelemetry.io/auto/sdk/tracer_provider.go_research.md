# Research: sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go

Source group: `group-037435-1a45f8c2ba62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/CONTRIBUTING.md`
- **Purpose:** Defines design priorities for `go.opentelemetry.io/auto/sdk` contributions.
- **Important symbols/configuration:** Priority order is explicit: OpenTelemetry API compliance first, auto-instrumentation compatibility second (via OTLP JSON-serializable telemetry), then lightweight deps/perf, then user-friendliness.
- **Dependencies:** Points to `go.opentelemetry.io/otel` API surface as the required compatibility target; references `go.opentelemetry.io/auto` instrumentation expectations.
- **Integration role:** Acts as architectural guardrails for all SDK changes so vendor behavior stays compatible with auto-instrumentation workflows.
- **Risks:** “Simplicity” changes that add dependencies or reduce OTLP JSON fidelity would violate top priorities.
- **Study notes:** Use this doc as a decision rubric when reviewing code diffs: compliance and serialization correctness outweigh ergonomics.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/LICENSE`
- **Purpose:** Apache License 2.0 legal terms for use, modification, redistribution, patent grant, and liability limits.
- **Important symbols/configuration:** Key redistribution duties: include license text, mark modified files, preserve notices, carry `NOTICE` attributions when applicable.
- **Dependencies:** Legal dependency for downstream distribution/compliance, not runtime code.
- **Integration role:** Governs how this vendored SDK can be redistributed inside `skopeo`.
- **Risks:** Compliance risk if redistributed binaries/sources omit required notices or modification markings.
- **Study notes:** Check repository packaging/release process includes third-party license and notice handling.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/VERSIONING.md`
- **Purpose:** Declares module versioning policy.
- **Important symbols/configuration:** Go modules semantic import versioning; SemVer 2.0; `v2+` requires `/vN` in module/import path; GitHub releases for all releases.
- **Dependencies:** Depends on Go module/version semantics and release process conventions.
- **Integration role:** Signals expected upgrade mechanics for vendored or direct consumers.
- **Risks:** Major-version upgrades can break imports if `/vN` path handling is missed.
- **Study notes:** When updating vendor version, verify import path conventions and release tags align with policy.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/doc.go`
- **Purpose:** Package-level behavior contract for `sdk`.
- **Important symbols/configuration:** States SDK is auto-instrumentable; telemetry is processed when `go.opentelemetry.io/auto.Instrumentation` targets process; default behavior is effectively no telemetry without instrumentation.
- **Dependencies:** References `go.opentelemetry.io/auto` and OTel concepts.
- **Integration role:** Clarifies this SDK is a bridge for external instrumentation rather than a standalone exporter pipeline.
- **Risks:** Operators may expect telemetry by default and see none if instrumentation is absent.
- **Study notes:** Validate deployment assumptions: this SDK alone does not imply active export.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/limit.go`
- **Purpose:** Defines and initializes span-related limits from environment variables.
- **Important symbols/configuration:** `maxSpan` global resolved at startup via `newSpanLimits()`. Env keys include `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_EVENT_COUNT_LIMIT`, etc. `firstEnv` parses first non-empty key and falls back to defaults.
- **Dependencies:** `os.Getenv`, `strconv.Atoi`, `log/slog` warning for invalid values.
- **Integration role:** Central limit config consumed by span/tracer logic for attribute/event/link capping and truncation behavior.
- **Risks:** Limits are read once into global state; runtime env changes won’t apply. Invalid env values silently fall back (warn-only), potentially hiding misconfiguration.
- **Study notes:** Verify production env values early in process lifecycle; check logs for “invalid limit environment variable”.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/span.go`
- **Purpose:** Implements runtime span behavior and conversion to internal telemetry model.
- **Important symbols/configuration:**  
  - `span` struct holds immutable `spanContext`, atomic sampled flag, mutex, and telemetry pointers.  
  - `SetStatus`, `SetAttributes`, `AddEvent`, `AddLink`, `SetName`, `RecordError`, `End`.  
  - Conversion helpers: `convAttrValue`, `convAttrs`, `convCappedAttrs`, `convLink(s)`, `truncate`.  
  - `End` serializes `s.traces` as JSON and calls hook `ended(buf)` (designed for eBPF interception).
- **Dependencies:** OTel trace/attribute/codes APIs, semconv exception fields, internal telemetry model, JSON encoding, sync/atomic, UTF-8 utilities.
- **Integration role:** Core data-shaping layer that enforces limits and emits OTLP-like JSON payload for auto-instrumentation consumer.
- **Risks:**  
  - `json.Marshal` error is ignored (`TODO`), so serialization failures are currently silent.  
  - Event/link cap behavior drops oldest entries at capacity (head-drop), which may surprise consumers expecting first-in retention.  
  - `truncate` prioritizes speed and may preserve invalid UTF-8 if string length does not exceed limit.
- **Study notes:** Focus review on sampling gates (`sampled.Load/Swap`), lock boundaries, and dropped-count accounting for correctness under concurrency/high volume.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/tracer.go`
- **Purpose:** Implements tracer start path and initial trace/span construction.
- **Important symbols/configuration:**  
  - `tracer.Start` delegates sampling/context decision to `t.start(...)` hook (expected eBPF impl), then builds telemetry only when sampled.  
  - `traces(...)` constructs `telemetry.Traces -> ResourceSpans -> ScopeSpans -> Span` tree.  
  - Link limiting keeps most recent subset when over limit (`links = links[n:]`) and increments `DroppedLinks`.  
  - `spanKind` maps OTel `trace.SpanKind` to internal enum.
- **Dependencies:** OTel trace APIs/noop tracer, internal telemetry model, `time.Now`, math bounds for safe uint32 conversion.
- **Integration role:** Entry point that bridges API-level span start to instrumentable telemetry payload state.
- **Risks:**  
  - Correctness depends on external `start` hook behavior; default test stub is no-op.  
  - Sampling false path returns span in context but without telemetry backing (intentional, but important for expectations).
- **Study notes:** Verify how eBPF hook is wired in build/runtime; confirm parent/child context propagation and dropped-link semantics match intended policy.

## `sources/virtualization-containers/skopeo/vendor/go.opentelemetry.io/auto/sdk/tracer_provider.go`
- **Purpose:** Exposes singleton auto-instrumentable `trace.TracerProvider`.
- **Important symbols/configuration:** `TracerProvider()` returns `tracerProviderInstance`; `Tracer(...)` captures name/version/schemaURL from OTel tracer config into `tracer`.
- **Dependencies:** OTel `trace` + `noop` provider.
- **Integration role:** Global provider entrypoint used by callers; aligns with package docs stating no-op telemetry unless instrumentation is present.
- **Risks:** Global singleton limits provider customization surface; behavior relies on instrumentation sidecar/hook path.
- **Study notes:** Confirm callers use this provider where auto-instrumentation is expected; verify instrumentation metadata (name/version/schemaURL) is correctly set by upstream code.

