# Research: sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/env/env.go

Source group: `group-034199-d1b0ca65fba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/go.opentelemetry.io/otel/sdk/trace/internal/env/env.go`

**Purpose**
- Provides centralized parsing of OpenTelemetry trace SDK environment variables into `int` values.
- Encodes fallback behavior and key precedence for span/batch processor limits.

**Important symbols / configuration**
- Env key constants define supported knobs:
  - Batch processor timing/queue: `OTEL_BSP_SCHEDULE_DELAY`, `OTEL_BSP_EXPORT_TIMEOUT`, `OTEL_BSP_MAX_QUEUE_SIZE`, `OTEL_BSP_MAX_EXPORT_BATCH_SIZE`.
  - Generic limits: `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`.
  - Span-specific limits: `OTEL_SPAN_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_EVENT_COUNT_LIMIT`, `OTEL_EVENT_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_LINK_COUNT_LIMIT`, `OTEL_LINK_ATTRIBUTE_COUNT_LIMIT`.
- `IntEnvOr(key, defaultValue)`:
  - Reads one env var, returns parsed int or default.
  - Logs invalid numeric values via `global.Info`.
- `firstInt(defaultValue, keys...)`:
  - Priority resolver across multiple keys.
  - Used for span-specific override over generic attribute limits.
- Public accessors wrap semantics per config key, e.g. `BatchSpanProcessorScheduleDelay`, `SpanAttributeCount`.

**Dependencies**
- Standard library:
  - `os.Getenv` for env reads.
  - `strconv.Atoi` for int parsing.
- Internal OTel logging:
  - `go.opentelemetry.io/otel/internal/global` for invalid-value diagnostics.

**Integration role**
- Acts as a low-level config adapter between process environment and SDK trace configuration (especially span processor and span limits).
- Vendor placement indicates Moby consumes upstream OTel SDK behavior unchanged here; this file is part of runtime config behavior, not application logic.

**Risks / edge cases**
- Any non-integer value silently falls back to defaults (with info log only), potentially masking misconfiguration in production.
- No range validation in this file (negative/zero/oversized values may pass through and must be validated downstream).
- `firstInt` returns default immediately on first present-but-invalid key, so later fallback keys are not consulted once an invalid higher-priority key exists.

**Study notes**
- Precedence design is explicit for only two cases:
  - `SpanAttributeValueLength`: span-specific key overrides generic attribute key.
  - `SpanAttributeCount`: span-specific key overrides generic attribute key.
- Other accessors are single-key only; behavior consistency depends on callers supplying safe defaults and performing cross-field constraints (e.g., batch size <= queue size) elsewhere.

