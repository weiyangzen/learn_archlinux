# Research: sources/virtualization-containers/moby/vendor/google.golang.org/grpc/grpclog/internal/loggerv2.go

Source group: `group-034429-b3903dcf10dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/grpclog/internal/grpclog.go`

**Purpose**
- Holds package-level logger implementation hooks used by `grpclog` internals.

**Important symbols / configuration**
- `var LoggerV2Impl LoggerV2`: global implementation for non-depth logging calls.
- `var DepthLoggerV2Impl DepthLoggerV2`: global implementation for depth-aware logging calls.

**Dependencies**
- Depends only on interfaces defined in the same `internal` package (`LoggerV2`, `DepthLoggerV2`).

**Integration role**
- Acts as shared mutable state bridging higher-level `grpclog` APIs to concrete logger implementations.

**Risks**
- Globals are mutable and unguarded; runtime replacement can create race/consistency concerns if changed after startup.
- Zero-value (`nil`) risk if callers use these before initialization.

**Study notes**
- This file is intentionally minimal; real behavior is defined by whatever assigns these globals.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/grpclog/internal/logger.go`

**Purpose**
- Backward-compatibility adapter from deprecated logger shape to `LoggerV2`.

**Important symbols / configuration**
- `type Logger` (deprecated): mirrors classic Go logger methods (`Print*`, `Fatal*`).
- `type LoggerWrapper struct { Logger }`: wraps old interface and exposes `LoggerV2`-style methods.
- `(*LoggerWrapper).V(int) bool` always returns `true` (no verbosity filtering).

**Dependencies**
- No imports; relies on embedded `Logger` implementation behavior for output/termination.

**Integration role**
- Lets legacy logger implementations plug into newer gRPC logging API without rewriting all method names/severities.

**Risks**
- Severity flattening: `Info`, `Warning`, and `Error` all map to plain `Print*`; no native severity channel separation.
- `V` always true may enable excessive verbose logs compared to newer configurable implementations.
- Fatal semantics depend on wrapped logger; behavior can diverge from default `LoggerV2` expectations.

**Study notes**
- This is compatibility glue, not a feature-complete structured logger.

---

## `sources/virtualization-containers/moby/vendor/google.golang.org/grpc/grpclog/internal/loggerv2.go`

**Purpose**
- Defines core `LoggerV2`/`DepthLoggerV2` interfaces and provides default concrete logger (`loggerT`) plus constructor/config.

**Important symbols / configuration**
- Interfaces:
  - `LoggerV2`: full severity API (`Info*`, `Warning*`, `Error*`, `Fatal*`, `V`).
  - `DepthLoggerV2`: extends `LoggerV2` with `*Depth` methods (experimental).
- Severity model:
  - constants `infoLog`, `warningLog`, `errorLog`, `fatalLog`.
  - `severityName` string mapping.
- Testability seams:
  - vars `sprintf`, `sprint`, `sprintln`, `exit` override stdlib funcs in tests.
- `loggerT` fields:
  - `m []*log.Logger` per severity.
  - `v int` verbosity threshold.
  - `jsonFormat bool` toggles plain vs JSON output.
- `LoggerV2Config`:
  - `Verbosity` for `V(l)` checks.
  - `FormatJSON` to emit `{severity,message}` JSON and disable std log flags.
- Constructor path:
  - `combineLoggers` merges severity writers with `io.Discard` fast paths.
  - `NewLoggerV2(infoW, warningW, errorW, cfg)` wires cascaded sinks and returns `*loggerT`.

**Dependencies**
- Stdlib only: `encoding/json`, `fmt`, `io`, `log`, `os`.

**Integration role**
- This is the default runtime logger implementation used by gRPC logging internals when configured.
- Supports fan-out severity routing where higher-severity logs include lower-severity sinks via writer composition.

**Risks**
- `json.Marshal` error is ignored (`b, _ := ...`), potentially dropping malformed entries silently (though map[string]string is low risk).
- Global `exit` call in fatal methods terminates process (`exit(1)`); misuse in libraries can be disruptive.
- Writer composition (`errorW` includes `warningW`, which includes `infoW`) can duplicate outputs by design; must be understood during sink setup.
- Depth-aware interface exists, but this concrete type does not implement `DepthLoggerV2`.

**Study notes**
- Performance optimization is explicit: discard checks happen before `Sprint/Sprintf` to avoid formatting overhead.
- `log.Logger.Output(2, ...)` fixes call depth for file/line attribution in std logger paths.

