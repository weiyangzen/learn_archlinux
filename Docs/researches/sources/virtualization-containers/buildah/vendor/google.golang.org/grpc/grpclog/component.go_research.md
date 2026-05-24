# Research: sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/grpclog/component.go

Source group: `group-028168-9dcf068d2f0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/grpclog/component.go`

- **Purpose:** Adds component-scoped logging wrappers that prepend a `[componentName]` tag and forward to package-level `grpclog` functions with adjusted call depth.
- **Important symbols/config:**
  - `type componentData struct { name string }`: holds component identity.
  - `var cache = map[string]*componentData{}`: singleton-per-name cache.
  - `Component(componentName string) DepthLoggerV2`: returns cached/new component logger.
  - Methods `Info/Warning/Error/Fatal` and `*Depth`, `*f`, `*ln`: prepend `"[name]"`.
  - `V(l int) bool`: delegates to global `V`.
- **Dependencies:** `fmt` for `Sprintf`; package-level `InfoDepth/WarningDepth/...` and `V` from same package.
- **Integration role:** Provides tagged loggers for internal gRPC subcomponents while still using global logger backend (`internal.LoggerV2Impl` via package functions).
- **Risks/constraints:**
  - `cache` is a plain map with no synchronization; concurrent first-time `Component()` calls can race.
  - `SetLoggerV2` explicitly panics if passed a `*componentData` logger, preventing misuse as global logger.
  - Depth forwarding uses `depth+1`; incorrect depth handling in callers can still misattribute source locations.
- **Study notes:** This file is a thin adapter; real sink behavior and formatting are controlled by `SetLoggerV2`/`internal.NewLoggerV2`.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/grpclog/grpclog.go`

- **Purpose:** Public logging facade for gRPC Go; initializes default logger and exposes top-level logging APIs.
- **Important symbols/config:**
  - `init() { SetLoggerV2(newLoggerV2()) }`: default logger bootstrap.
  - Global functions `Info/Warning/Error/Fatal` + `f`/`ln` variants delegate to `internal.LoggerV2Impl`.
  - `Fatal*` and `FatalDepth` enforce `os.Exit(1)` after logging.
  - Deprecated `Print*` aliases map to `Info*`.
  - Experimental `InfoDepth/WarningDepth/ErrorDepth/FatalDepth` use `internal.DepthLoggerV2Impl` if available, fallback to line-based methods otherwise.
- **Dependencies:** `os`; `google.golang.org/grpc/grpclog/internal`.
- **Integration role:** Central entrypoint used by gRPC code and by `componentData`; bridges stable public API to mutable internal logger implementation.
- **Risks/constraints:**
  - Fatal functions always terminate process; misuse in library paths can be disruptive.
  - If logger doesn’t implement depth interface, depth-aware calls degrade to non-depth `*ln`.
  - Global singleton logger state means process-wide behavior changes with `SetLoggerV2`.
- **Study notes:** Key control flow is “API call -> `internal.LoggerV2Impl`”; depth support is optional and runtime-detected.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/grpclog/logger.go`

- **Purpose:** Legacy compatibility layer for pre-V2 logger API.
- **Important symbols/config:**
  - `type Logger internal.Logger` (deprecated).
  - `SetLogger(l Logger)`: wraps legacy logger into `internal.LoggerWrapper` and assigns `internal.LoggerV2Impl`.
- **Dependencies:** `google.golang.org/grpc/grpclog/internal`.
- **Integration role:** Allows older integrations to keep working while internally normalizing to V2 logger path.
- **Risks/constraints:**
  - Deprecated API surface; may miss newer features (verbosity/depth/json formatting nuances).
  - No mutex protection; same global-state caveats as V2 setter.
- **Study notes:** Minimal shim; migration target is `SetLoggerV2`.

## `sources/virtualization-containers/buildah/vendor/google.golang.org/grpc/grpclog/loggerv2.go`

- **Purpose:** Defines V2 logger types, logger installation, constructors, and default logger configuration from environment variables.
- **Important symbols/config:**
  - `type LoggerV2 internal.LoggerV2`, `type DepthLoggerV2 internal.DepthLoggerV2` (experimental).
  - `SetLoggerV2(l LoggerV2)`: sets global `internal.LoggerV2Impl` and optional `internal.DepthLoggerV2Impl`; panics for `*componentData`.
  - `NewLoggerV2(...)`, `NewLoggerV2WithVerbosity(...)`: constructor helpers into `internal.NewLoggerV2`.
  - `newLoggerV2()` env parsing:
    - `GRPC_GO_LOG_SEVERITY_LEVEL`: `ERROR` (default), `WARNING`, `INFO` controls which stream gets `os.Stderr`.
    - `GRPC_GO_LOG_VERBOSITY_LEVEL`: integer verbosity.
    - `GRPC_GO_LOG_FORMATTER=json`: enables JSON formatting via `FormatJSON`.
- **Dependencies:** `io`, `os`, `strconv`, `strings`, and internal logger package.
- **Integration role:** Configuration and wiring hub that determines runtime logging behavior used by all `grpclog` entrypoints.
- **Risks/constraints:**
  - Not mutex-protected; intended before any gRPC use.
  - Environment parsing is permissive/silent: invalid verbosity falls back to `0`.
  - Severity routing here relies on internal logger fan-out semantics documented in comments.
- **Study notes:** This is the main place to inspect when debugging “why logs appear/disappear” in vendored gRPC builds.

