# Research: sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/env/env.go

Source group: `group-029084-4a665ab863ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/go.opentelemetry.io/otel/sdk/trace/internal/env/env.go`

**Purpose**
- Centralizes OpenTelemetry SDK trace-related environment variable keys and integer parsing helpers.
- Provides typed accessors for BatchSpanProcessor and span limit settings with fallback-to-default behavior.

**Important symbols / configuration**
- Constants define supported env vars:
  - BSP tuning: `OTEL_BSP_SCHEDULE_DELAY`, `OTEL_BSP_EXPORT_TIMEOUT`, `OTEL_BSP_MAX_QUEUE_SIZE`, `OTEL_BSP_MAX_EXPORT_BATCH_SIZE`
  - Limits: `OTEL_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_ATTRIBUTE_COUNT_LIMIT`
  - Span-specific limits: `OTEL_SPAN_ATTRIBUTE_VALUE_LENGTH_LIMIT`, `OTEL_SPAN_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_EVENT_COUNT_LIMIT`, `OTEL_EVENT_ATTRIBUTE_COUNT_LIMIT`, `OTEL_SPAN_LINK_COUNT_LIMIT`, `OTEL_LINK_ATTRIBUTE_COUNT_LIMIT`
- `IntEnvOr(key, defaultValue)`:
  - Reads one key, parses `int`, falls back to default on unset/empty/invalid.
- `firstInt(defaultValue, keys...)`:
  - Priority-chain lookup across multiple keys; first non-empty valid integer wins.
  - Used for span-specific-over-generic fallback (`SpanAttributeValueLength`, `SpanAttributeCount`).
- Per-setting getters wrap these helpers and encode semantic precedence.

**Dependencies**
- Standard library:
  - `os.Getenv` for environment reads.
  - `strconv.Atoi` for integer parsing.
- Internal logging:
  - `go.opentelemetry.io/otel/internal/global.Info` logs invalid numeric values.

**Integration role**
- Acts as the low-level config ingestion layer for trace SDK components (notably BatchSpanProcessor and span limit enforcement).
- Ensures config parsing behavior is consistent and reusable across higher-level trace initialization code.

**Risks / edge cases**
- Invalid numeric input silently degrades to default (only info log), which can hide misconfiguration in noisy environments.
- Uses `int`; very large values can overflow parse bounds depending on platform word size.
- No validation of semantic constraints here (e.g., export batch size <= queue size); callers must enforce cross-field rules.
- Empty string treated as unset (cannot intentionally set “empty” to override behavior).

**Study notes**
- Key design pattern: “strict parse + safe fallback + lightweight logging.”
- Precedence model is explicit only for span attribute count/value length via `firstInt`; other settings are single-key only.
- When debugging telemetry tuning issues, check both env var names and logs for “number value expected.”

