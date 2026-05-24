# Research: sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/internallog/internal/internal.go

Source group: `group-033468-5f237852366c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/googleapis/gax-go/v2/internallog/internal/internal.go`

**Purpose**
- Provides shared internal logging primitives for gax-go internallog subpackages.
- Enables logging only when an explicit env var is set, otherwise returns a no-op logger.
- Produces JSON logs aligned with Google Cloud Logging field conventions.

**Important Symbols / Configuration**
- `LoggingLevelEnvVar = "GOOGLE_SDK_GO_LOGGING_LEVEL"`: feature gate + level source.
- `NewLoggerWithWriter(w io.Writer) *slog.Logger`:
  - Calls `checkLoggingLevel()`.
  - Returns `slog.New(noOpHandler{})` when disabled.
  - Returns JSON logger via `newGCPSlogHandler` when enabled.
- `checkLoggingLevel() (slog.Leveler, bool)`:
  - Accepts only `debug|info|warn|error` (case-insensitive).
  - Any other value disables logging entirely.
- Cloud Logging key remap constants:
  - `googLvlKey = "severity"`, `googMsgKey = "message"`, `googSourceKey = "sourceLocation"`, `googTimeKey = "timestamp"`.
- `replaceAttr(groups []string, a slog.Attr) slog.Attr`:
  - Remaps top-level slog keys (`level`, `msg`, `source`, `time`) to GCP keys.
  - Formats time as RFC3339 string for `timestamp`.
- `noOpHandler`:
  - `Enabled` always false, `Handle` no-op, `WithAttrs`/`WithGroup` return self.

**Dependencies**
- Standard library only: `context`, `io`, `log/slog`, `os`, `strings`, `time`.

**Integration Role**
- Vendor utility layer for Google SDK logging behavior in Moby’s vendored gax-go tree.
- Centralizes logger creation policy (opt-in via env var) and output schema expected by Cloud Logging pipelines.
- Designed to be reused by higher-level internallog packages rather than direct application code.

**Risks / Edge Cases**
- Silent disable behavior on invalid env var values can hide misconfiguration.
- `replaceAttr` only remaps when `groups == nil`; grouped attrs keep default keys.
- Timestamp converted to string RFC3339 (not native JSON time object), which may affect downstream parsers expecting different precision/format.
- No-op handler intentionally drops all logs when disabled; debugging can be harder without env var awareness.

**Study Notes**
- This file is policy + adapter code, not transport/export logic.
- Key behavior to remember: logging is strictly opt-in and schema normalization is done via `slog.HandlerOptions.ReplaceAttr`.
- Good checkpoint when tracing “why no logs appear” in Google SDK paths: verify `GOOGLE_SDK_GO_LOGGING_LEVEL` first.

