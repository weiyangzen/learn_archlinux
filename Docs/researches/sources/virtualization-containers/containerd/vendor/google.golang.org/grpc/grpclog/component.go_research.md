# Research: sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/grpclog/component.go

Source group: `group-029212-e924287ff506`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/grpclog/component.go`

**Purpose**
Provides component-scoped loggers (`Component(name)`) that prepend `[component]` to messages while reusing global `grpclog` routing and verbosity behavior.

**Important symbols / config**
- `type componentData`: stores `name` and implements `DepthLoggerV2`-style methods.
- `var cache map[string]*componentData`: singleton cache by component name.
- `Component(componentName string) DepthLoggerV2`: returns cached/new component logger.
- `InfoDepth/WarningDepth/ErrorDepth/FatalDepth`: prepend prefix, then call package-level depth APIs with `depth+1`.
- `SetLoggerV2` incompatibility is enforced elsewhere (`loggerv2.go`) via panic if passed a `*componentData`.

**Dependencies**
- `fmt` for `*f` methods.
- Package-level `InfoDepth`, `WarningDepth`, etc. from `grpclog`.

**Integration role**
Used by gRPC subsystems to attach stable component tags without creating separate logger backends.

**Risks**
- `cache` is a global unsynchronized map: concurrent first-time `Component()` calls can race.
- No eviction: unbounded growth if component names are dynamic.
- Prefixing allocates (`append`/`Sprintf`) on hot paths.

**Study notes**
- Depth incrementing is important to preserve correct caller attribution in depth-aware backends.
- This logger is an adapter, not a standalone backend.

---

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/grpclog/grpclog.go`

**Purpose**
Defines the public logging facade (`Info`, `Warning`, `Error`, `Fatal`, depth variants, deprecated `Print*`) over internal logger implementations.

**Important symbols / config**
- `init() { SetLoggerV2(newLoggerV2()) }`: installs default logger at package load.
- Delegation target: `internal.LoggerV2Impl` and optional `internal.DepthLoggerV2Impl`.
- `Fatal*` and `FatalDepth` always call `os.Exit(1)` after logging attempt.
- `V(l int)` checks verbosity gate via backend.

**Dependencies**
- `os` for forced process exit.
- `google.golang.org/grpc/grpclog/internal` for concrete logger state/impl.

**Integration role**
Primary API surface used across gRPC code; centralizes behavior regardless of configured backend.

**Risks**
- Global mutable logger state; behavior depends on init order and early `SetLoggerV2` calls.
- Fatal paths unconditionally exit even if backend already exits (intentional but strict).
- If depth logger unavailable, depth calls degrade to `*ln` (possible caller metadata loss).

**Study notes**
- This file is mostly API glue; real formatting/output lives in `internal` and setup in `loggerv2.go`.

---

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/grpclog/logger.go`

**Purpose**
Backward-compatibility shim for legacy logger interface (`Logger`, `SetLogger`), now deprecated.

**Important symbols / config**
- `type Logger internal.Logger` (old API alias).
- `SetLogger(l Logger)`: wraps legacy logger with `internal.LoggerWrapper` into `internal.LoggerV2Impl`.

**Dependencies**
- `google.golang.org/grpc/grpclog/internal`.

**Integration role**
Lets old integrations continue working while funneling into V2 backend expectations.

**Risks**
- Deprecated path may not support depth logging features.
- Same global-state/init-order caveats as V2 setters.

**Study notes**
- Migration target is `SetLoggerV2` with a native `LoggerV2` implementation.

---

## `sources/virtualization-containers/containerd/vendor/google.golang.org/grpc/grpclog/loggerv2.go`

**Purpose**
Defines V2 logger API wiring, default logger construction from env vars, and logger installation rules.

**Important symbols / config**
- `type LoggerV2`, `type DepthLoggerV2`: public aliases to internal interfaces.
- `SetLoggerV2(l LoggerV2)`: sets global backend; panics on `*componentData`.
- `NewLoggerV2(...)`, `NewLoggerV2WithVerbosity(...)`: constructors over internal logger.
- `newLoggerV2()` default env-driven setup:
  - `GRPC_GO_LOG_SEVERITY_LEVEL`: `ERROR` (default), `WARNING`, `INFO`.
  - `GRPC_GO_LOG_VERBOSITY_LEVEL`: integer verbosity.
  - `GRPC_GO_LOG_FORMATTER=json`: enables JSON formatting (`EqualFold` check).

**Dependencies**
- `io`, `os`, `strconv`, `strings`.
- `google.golang.org/grpc/grpclog/internal`.

**Integration role**
Bootstraps default runtime logging policy and provides extension points for custom backends.

**Risks**
- `SetLoggerV2` is explicitly not mutex-protected; concurrent reconfiguration is unsafe.
- Env parsing is permissive/silent (`Atoi` failures fall back to `0`), which can mask misconfiguration.
- Severity routing depends on internal fan-out semantics (error/warn/info writer layering).

**Study notes**
- Default behavior is intentionally conservative (`ERROR` to `stderr` when unset).
- JSON mode is toggle-only here; schema/fields are defined in `internal` logger implementation.

