# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/component.go

Source group: `group-037702-4e1ab6e9e820`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/component.go`

**Purpose**
Provides component-scoped loggers (`Component(name)`) that prepend a `[component]` tag and forward to package-level grpclog functions with adjusted call depth.

**Important symbols / configuration**
- `type componentData struct { name string }`: per-component logger state.
- `var cache = map[string]*componentData{}`: singleton cache by component name.
- `Component(componentName string) DepthLoggerV2`: returns cached/new component logger.
- Methods `Info/Warning/Error/Fatal`, `*f`, `*ln`, and `*Depth`: all prepend `"[<name>]"`.
- `V(l int) bool`: delegates verbosity check to global `V`.

**Dependencies**
- `fmt` for formatted variants.
- Package-level functions from same package: `InfoDepth`, `WarningDepth`, etc.

**Integration role**
Acts as a lightweight adapter layer so gRPC subsystems can emit logs with stable component prefixes without each caller manually formatting tags.

**Risks**
- `cache` is a plain map with no synchronization; concurrent `Component()` calls can race.
- `SetLoggerV2` rejects component loggers (panic path in `loggerv2.go`), so misuse at setup is fatal.
- Prefix is positional first arg; formatting behavior depends on downstream logger implementation.

**Study notes**
- Depth is incremented (`depth+1`) in forwarding methods to preserve caller attribution.
- `name` is already `string`; `string(c.name)` is redundant but harmless.

---

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/grpclog.go`

**Purpose**
Defines package-level logging API (`Info`, `Warning`, `Error`, `Fatal`, `V`, depth variants) and installs default logger at init.

**Important symbols / configuration**
- `init() { SetLoggerV2(newLoggerV2()) }`: default logger bootstrap.
- Global forwarders call `internal.LoggerV2Impl`.
- `Fatal*` always call `os.Exit(1)` after logging.
- Deprecated aliases: `Print`, `Printf`, `Println` map to info-level.
- Experimental depth APIs (`InfoDepth`, etc.) prefer `internal.DepthLoggerV2Impl`, fallback to `*ln` methods.

**Dependencies**
- `os` for forced process termination.
- `google.golang.org/grpc/grpclog/internal` for logger implementations and globals.

**Integration role**
Public façade used by gRPC and consumers; centralizes severity behavior and compatibility shims (deprecated API + depth fallback).

**Risks**
- Global mutable logger state in `internal` can be replaced unsafely if changed late.
- `Fatal*` unconditionally exits even if logger already exits, making fatal behavior non-overridable.
- Depth fallbacks use `Infoln/Warningln/...` which may alter formatting compared with depth-capable logger paths.

**Study notes**
- `V(l)` is purely delegated; effective verbosity policy lives in underlying logger.
- The file is API-centric; actual output routing/format logic lives in `loggerv2.go` + `internal`.

---

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/logger.go`

**Purpose**
Legacy compatibility layer for pre-V2 logger interface.

**Important symbols / configuration**
- `type Logger internal.Logger` (deprecated).
- `SetLogger(l Logger)`: wraps legacy logger via `internal.LoggerWrapper` and assigns to `internal.LoggerV2Impl`.

**Dependencies**
- `google.golang.org/grpc/grpclog/internal`.

**Integration role**
Allows older integrations to keep working while internally adapting to V2 logger plumbing.

**Risks**
- Deprecated path may miss newer capabilities (depth logging, structured formatting).
- Comment says call from `init()`; late calls can cause inconsistent logging behavior in concurrent systems.

**Study notes**
- Minimal shim; no local logic beyond assignment/wrapping.

---

## `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/loggerv2.go`

**Purpose**
Defines V2 logger API surface, setter, constructors, and environment-driven default logger creation.

**Important symbols / configuration**
- `type LoggerV2 internal.LoggerV2`.
- `SetLoggerV2(l LoggerV2)`: installs logger globally; panics if `l` is `*componentData`; sets both `LoggerV2Impl` and optional `DepthLoggerV2Impl`.
- `NewLoggerV2(...)`, `NewLoggerV2WithVerbosity(...)`: explicit constructor helpers.
- `newLoggerV2()`: default config from env:
  - `GRPC_GO_LOG_SEVERITY_LEVEL` controls writer activation (`ERROR` default, `WARNING`, `INFO`).
  - `GRPC_GO_LOG_VERBOSITY_LEVEL` parsed as int.
  - `GRPC_GO_LOG_FORMATTER=json` (case-insensitive) enables JSON format.
- `type DepthLoggerV2 internal.DepthLoggerV2` (experimental).

**Dependencies**
- Stdlib: `io`, `os`, `strconv`, `strings`.
- Internal package constructor and config: `internal.NewLoggerV2`, `internal.LoggerV2Config`.

**Integration role**
Primary configuration entrypoint for runtime logging behavior and custom logger injection.

**Risks**
- `SetLoggerV2` explicitly not mutex-protected; calling after gRPC startup can race.
- Severity env handling enables exactly one stream tier to stderr (not cumulative by switch design); behavior may surprise users expecting INFO to include WARNING/ERROR unless internal logger duplicates levels.
- Invalid verbosity env silently falls back to `0`.

**Study notes**
- Default writers start as `io.Discard`; only configured severity channel is attached to `os.Stderr` at this layer.
- JSON formatting is toggled only by exact env value match to `"json"` (case-insensitive).

