# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/bklog/log.go

Source group: `group-033648-97ffbe5fdce6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/util/bklog/log.go`

**Purpose**
- Provides BuildKit-specific logging helpers around `logrus` with context propagation.
- Installs itself as the logger backend for `containerd/log` at package init time.
- Enriches logs with OpenTelemetry trace/span IDs when present.

**Important symbols / configuration**
- `init()`: sets `containerd/log` globals:
  - `log.G = GetLogger`
  - `log.L = L`
- Package globals:
  - `G`: alias to `GetLogger` (compatibility/convenience)
  - `L`: default `*logrus.Entry` from `logrus.StandardLogger()`
- `WithLogger(ctx, entry)`: stores a `*logrus.Entry` in context under private `loggerKey{}`.
- `GetLogger(ctx)` resolution order:
  1. logger from local context key (`loggerKey{}`)
  2. `log.GetLogger(ctx)` fallback
  3. package default `L`
  - then adds `traceID` / `spanID` fields if OTel span context is valid.
- `TraceLevelOnlyStack()`: returns `debug.Stack()` only when global level is `logrus.TraceLevel`, else `""`.

**Dependencies**
- `github.com/sirupsen/logrus`: logger type/levels/fields.
- `github.com/containerd/log`: global logging hooks overridden in `init`.
- `go.opentelemetry.io/otel/trace`: pulls active span context from `context.Context`.
- `runtime/debug`: stack trace generation.

**Integration role**
- Acts as an adapter layer that unifies BuildKit logging with containerd’s logging access points while preserving context-local loggers.
- Ensures distributed-tracing correlation by attaching trace/span IDs automatically for any log call using `GetLogger(ctx)`.

**Risks / edge cases**
- `logger.(*logrus.Entry)` is an unchecked type assertion; malformed context value would panic.
- Global mutation in `init()` (`log.G`, `log.L`) creates process-wide side effects and ordering/coupling sensitivity.
- `TraceLevelOnlyStack` checks global `logrus` level; behavior depends on global logging config, not per-entry settings.

**Study notes**
- Trace field injection is done at retrieval time (`GetLogger`), not when logger is inserted with `WithLogger`.
- Context key type is private (`loggerKey{}`), avoiding cross-package key collisions.
- Performance-conscious pattern: stack traces are lazily computed only when trace logs are enabled.

