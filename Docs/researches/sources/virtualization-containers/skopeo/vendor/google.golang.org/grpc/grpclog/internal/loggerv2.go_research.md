# Research: sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/internal/loggerv2.go

Source group: `group-037703-c9dd4b1f4efe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/internal/grpclog.go`

- **Purpose**: Defines package-level logger holders used by `grpclog` internals to route logging calls.
- **Important symbols/configuration**:
  - `LoggerV2Impl LoggerV2`: active logger for non-depth logging APIs.
  - `DepthLoggerV2Impl DepthLoggerV2`: active logger for depth-aware logging APIs.
- **Dependencies**: Depends on interfaces defined in sibling files (`LoggerV2`, `DepthLoggerV2`), no imports.
- **Integration role**: Acts as shared mutable state/registry between logger setup code and call sites inside `grpclog`.
- **Risks**:
  - Globals are mutable and have no synchronization here; initialization/order errors elsewhere could lead to nil usage or inconsistent logger selection.
- **Study notes**:
  - This file is intentionally minimal; behavior comes from who sets these vars and when.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/internal/logger.go`

- **Purpose**: Backward-compatibility bridge from deprecated `Logger` shape to newer `LoggerV2`.
- **Important symbols/configuration**:
  - `type Logger`: stdlib-like interface (`Print*`, `Fatal*`), marked deprecated.
  - `type LoggerWrapper struct { Logger }`: adapter that implements `LoggerV2` methods by forwarding to `Logger`.
  - `(*LoggerWrapper).V(int) bool`: always returns `true` (no verbosity filtering).
- **Dependencies**: No imports; relies on embedded `Logger` implementation behavior.
- **Integration role**: Lets older logger implementations be accepted where `LoggerV2` is required.
- **Risks**:
  - Severity collapse: `Info/Warning/Error` all forward to `Print*`; no built-in level differentiation.
  - Verbosity always enabled via `V`; can produce unexpectedly noisy logs.
  - Fatal semantics depend entirely on wrapped logger; may differ from `loggerT` exit behavior.
- **Study notes**:
  - Useful for migration compatibility, not feature parity with structured/severity-aware `LoggerV2`.

## FILE: `sources/virtualization-containers/skopeo/vendor/google.golang.org/grpc/grpclog/internal/loggerv2.go`

- **Purpose**: Defines core logging interfaces (`LoggerV2`, `DepthLoggerV2`) and default implementation (`loggerT`) including writer fan-out, verbosity, JSON/plain formatting, and fatal-exit behavior.
- **Important symbols/configuration**:
  - Interfaces:
    - `LoggerV2`: full severity API + `V(l int) bool`.
    - `DepthLoggerV2`: extends `LoggerV2` with `*Depth` methods (experimental).
  - Severity model:
    - constants `infoLog`, `warningLog`, `errorLog`, `fatalLog`.
    - `severityName` mapping to `INFO/WARNING/ERROR/FATAL`.
  - Test seam variables:
    - `sprintf`, `sprint`, `sprintln`, `exit` are package vars wrapping stdlib funcs.
  - `loggerT` fields:
    - `m []*log.Logger` (one per severity), `v int` (verbosity threshold), `jsonFormat bool`.
  - `LoggerV2Config`:
    - `Verbosity int`, `FormatJSON bool`.
  - Construction:
    - `combineLoggers(lower, higher io.Writer)` avoids `io.MultiWriter` when one side is `io.Discard`.
    - `NewLoggerV2(infoW, warningW, errorW, c)` builds cascaded writers and stdlib loggers.
- **Dependencies**:
  - `encoding/json`, `fmt`, `io`, `log`, `os`.
  - Uses `log.Logger.Output(2, ...)` for caller depth handling and writer output.
- **Integration role**:
  - Primary runtime logger implementation vendored into `skopeo` via gRPC dependency.
  - Controls how severity streams are combined:
    - `warningW` receives warning + info.
    - `errorW` receives error + warning + info.
    - `fatalW` shares `errorW`.
- **Risks**:
  - `json.Marshal` error is ignored in `output`; malformed marshal would silently degrade message.
  - `sprintln` keeps trailing newline semantics; in JSON mode this may place newline in `message`.
  - Fatal paths always call `exit(1)` after logging; embedding applications/tests must override `exit` in tests to avoid process termination.
  - Writer cascade duplicates lower-severity logs into higher-severity sinks by design; may surprise consumers expecting strict separation.
- **Study notes**:
  - Discard short-circuit checks in `print/printf/println` are deliberate perf optimization to skip expensive formatting.
  - JSON mode disables stdlib log flags (`flag=0`), so timestamps come from surrounding log pipeline, not this logger.

