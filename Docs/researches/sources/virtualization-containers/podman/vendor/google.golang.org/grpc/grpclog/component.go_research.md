# Research: sources/virtualization-containers/podman/vendor/google.golang.org/grpc/grpclog/component.go

Source group: `group-035946-fc92213cf679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/grpclog/component.go`

**Purpose**
- Implements component-scoped logging wrappers (`Component(name)`) that prepend `[component]` to log messages while reusing global `grpclog` behavior.

**Important symbols / configuration**
- `type componentData struct { name string }`: per-component logger state.
- `var cache = map[string]*componentData{}`: global component-name cache to return stable logger instances.
- Methods `Info*`, `Warning*`, `Error*`, `Fatal*` and `*Depth`:
  - prepend component prefix.
  - bump call depth (`depth+1`) before delegating to package-level depth loggers.
- `V(l int) bool`: delegates to global verbosity check.
- `Component(componentName string) DepthLoggerV2`:
  - returns existing cached component logger or creates one.
  - comment notes `SetLoggerV2` will panic if called with a component logger.

**Dependencies**
- Standard library: `fmt` (for `*f` formatting).
- Internal package coupling via package-level functions (`InfoDepth`, etc.) and `DepthLoggerV2` type from same package.

**Integration role**
- Used by gRPC internals/subsystems to tag logs by subsystem without changing the global backend logger.
- Sits above core logger implementation; does not write directly to outputs.

**Risks**
- `cache` is a plain map with no synchronization: potential data race if `Component()` is called concurrently during runtime.
- Prefix is prepended as first arg, not structured field; downstream JSON formatter may treat it as text payload, not metadata.
- Repeated `append([]any{...}, args...)` allocates on each log call.

**Study notes**
- Depth adjustment is critical: wrapper frames don’t pollute caller attribution if backend honors depth.
- Design enforces separation: component logger is a facade, not valid as global backend (`SetLoggerV2` guard).

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/grpclog/grpclog.go`

**Purpose**
- Public package-level logging API for gRPC (`Info`, `Warning`, `Error`, `Fatal`, verbosity, depth variants), initialized with a default logger in `init()`.

**Important symbols / configuration**
- `init() { SetLoggerV2(newLoggerV2()) }`: default logger install at package init.
- `V(l int)`: global verbosity gate via `internal.LoggerV2Impl`.
- Standard methods `Info*`, `Warning*`, `Error*`, `Fatal*` forward to `internal.LoggerV2Impl`.
- `Fatal*` and `FatalDepth` explicitly call `os.Exit(1)` after delegating, ensuring process exit.
- Deprecated compatibility methods: `Print`, `Printf`, `Println` map to info-level logs.
- Experimental depth APIs (`InfoDepth`, etc.):
  - prefer `internal.DepthLoggerV2Impl` when available.
  - fallback to `*ln` methods otherwise.

**Dependencies**
- Standard library: `os` (forced exit).
- `google.golang.org/grpc/grpclog/internal` for active logger implementations.

**Integration role**
- Central facade used throughout gRPC code and by consumers relying on package-level logging calls.
- Bridges caller code to whichever logger is currently installed via `SetLoggerV2`/default init.

**Risks**
- Hard `os.Exit(1)` in fatal paths can bypass deferred cleanup in callers/tests if misused.
- If depth logger is absent, fallback to non-depth log methods may reduce caller-location fidelity.
- Global mutable logger state in `internal.*Impl` implies ordering sensitivity during initialization.

**Study notes**
- Important distinction: package owns process-exit semantics, not necessarily backend logger.
- Deprecated `Print*` retained for backward compatibility; behavior now info-level.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/grpclog/logger.go`

**Purpose**
- Backward-compatibility layer for pre-V2 logger interface.

**Important symbols / configuration**
- `type Logger internal.Logger`: legacy interface alias.
- `SetLogger(l Logger)`:
  - wraps legacy logger with `internal.LoggerWrapper`.
  - assigns wrapper to `internal.LoggerV2Impl`.
- Marked deprecated in favor of `LoggerV2`/`SetLoggerV2`.

**Dependencies**
- `google.golang.org/grpc/grpclog/internal` (`Logger`, `LoggerWrapper`).

**Integration role**
- Allows older integrations to still set a logger without immediate migration to V2 APIs.

**Risks**
- Legacy path may not support depth logging or newer formatting/verbosity features fully.
- Same global mutation caveat as V2: should be set during init to avoid races/inconsistent behavior.

**Study notes**
- This file is intentionally minimal; migration pressure is explicit through deprecation comments.

---

### `sources/virtualization-containers/podman/vendor/google.golang.org/grpc/grpclog/loggerv2.go`

**Purpose**
- Defines V2 logger contract and installation path, plus constructors and default logger configuration via environment variables.

**Important symbols / configuration**
- `type LoggerV2 internal.LoggerV2`
- `type DepthLoggerV2 internal.DepthLoggerV2` (experimental)
- `SetLoggerV2(l LoggerV2)`:
  - rejects `*componentData` with panic (`cannot use component logger as grpclog logger`).
  - installs `internal.LoggerV2Impl`.
  - conditionally sets `internal.DepthLoggerV2Impl` if supported.
- Constructors:
  - `NewLoggerV2(infoW, warningW, errorW io.Writer)`
  - `NewLoggerV2WithVerbosity(..., v int)`
- `newLoggerV2()` default behavior:
  - starts with all writers `io.Discard`.
  - `GRPC_GO_LOG_SEVERITY_LEVEL` controls which severity stream maps to `os.Stderr`:
    - unset/`ERROR` -> errors only
    - `WARNING` -> warnings
    - `INFO` -> info
  - `GRPC_GO_LOG_VERBOSITY_LEVEL` parsed as int (invalid -> 0).
  - `GRPC_GO_LOG_FORMATTER=json` (case-insensitive) toggles JSON format.
  - passes config to `internal.NewLoggerV2`.

**Dependencies**
- Standard library: `io`, `os`, `strconv`, `strings`.
- `google.golang.org/grpc/grpclog/internal` for concrete logger creation/config types.

**Integration role**
- Core configuration and extension point for replacing gRPC logging backend.
- Converts environment settings into runtime logger behavior at package init (through `grpclog.go`).

**Risks**
- `SetLoggerV2` is not mutex-protected; late or concurrent calls can race.
- Severity env handling is non-intuitive: selecting `WARNING` or `INFO` sets only one writer to stderr in this setup path.
- Invalid verbosity env is silently ignored (defaults to 0), which may hide misconfiguration.

**Study notes**
- `componentData` panic guard clarifies architecture: component loggers are adapters layered on top of global logger, not standalone sinks.
- JSON formatting support is present but gated entirely by `GRPC_GO_LOG_FORMATTER`.

