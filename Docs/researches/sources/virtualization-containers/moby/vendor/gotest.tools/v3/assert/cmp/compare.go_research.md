# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/assert/cmp/compare.go

Source group: `group-034531-84ea279c1ca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/assert/cmp/compare.go`

- **Purpose**: Defines the core comparison constructors used by `gotest.tools/v3/assert` (`Comparison func() Result`) for assertions like equality, regexp matching, error checks, nil checks, containment, panic expectation, and length checks.
- **Important symbols/config**:
  - `Comparison`: lazy comparator closure returning `Result`.
  - `DeepEqual(x, y, opts ...cmp.Option)`: wraps `google/go-cmp` with panic handling for unexported fields.
  - `Equal`, `Regexp`, `Len`, `Contains`, `Panics`, `Error`, `ErrorContains`, `Nil`, `ErrorType`, `ErrorIs`.
  - `ResultFailureTemplate(...)` usage enables richer failure messages with source-call formatting.
  - `stdlibErrorNewType` / `stdlibFmtErrorType`: suppresses noisy stdlib error type output in `ErrorIs` failures.
- **Dependencies**:
  - External: `github.com/google/go-cmp/cmp`.
  - Internal: `gotest.tools/v3/internal/format` (diff rendering), `cmp/result.go` result types/template rendering.
  - Stdlib-heavy reflection/error plumbing: `reflect`, `errors`, `regexp`, `strings`, `fmt`.
- **Integration role**:
  - This is the public assertion comparison surface for vendored `gotest.tools` in Moby.
  - Consumed by higher-level assert/check APIs; failure formatting is designed to integrate with AST-aware rendering in `result.go`.
- **Risks / edge cases**:
  - `Contains`: `itemValue.Type()` is called without checking `item` validity; `item == nil` can panic.
  - `Len`: uses `recover` to map invalid length types to failure; type misuse is runtime-detected.
  - `DeepEqual`: only string panics with prefix `"cannot handle unexported field"` are converted to failures; other panics rethrow.
  - `ErrorType`: legacy API with complex accepted input shapes; easy to misuse vs `ErrorIs`.
  - Nil semantics rely on reflect-kind range (`Chan`..`Slice`), so non-nil-able kinds always fail with “can not be nil”.
- **Study notes**:
  - Distinguish failure styles: plain `ResultFailure` vs templated `ResultFailureTemplate`.
  - `ErrorIs` is the modern path; `ErrorType` kept for backward compatibility.
  - Multiline string comparisons switch to unified diff output, improving diagnostics for config/text assertions.

### `sources/virtualization-containers/moby/vendor/gotest.tools/v3/assert/cmp/result.go`

- **Purpose**: Implements result types and failure-message rendering infrastructure for comparisons, including plain string failures and templated, AST-aware failures.
- **Important symbols/config**:
  - `Result` interface: only `Success() bool`.
  - `StringResult`: simple success/failure + verbatim message (`FailureMessage()`).
  - `ResultSuccess`, `ResultFailure`, `ResultFromError`.
  - `templatedResult`: deferred rendering with template text + data map.
  - `FailureMessage(args []ast.Expr)`: renders template using call-site args.
  - `UpdatedExpected(stackIndex int)`: calls `source.UpdateExpectedValue(...)` with `data["x"]`/`data["y"]`.
  - `renderMessage(...)` template funcs: `formatNode`, `callArg`, `notStdlibErrorType`.
- **Dependencies**:
  - Internal: `gotest.tools/v3/internal/source` for AST formatting and expected-value rewrite support.
  - Stdlib: `text/template`, `go/ast`, `reflect`, `bytes`, `fmt`.
  - Implicit coupling to `compare.go` via `stdlibFmtErrorType` and `stdlibErrorNewType`.
- **Integration role**:
  - Central bridge between comparison logic and user-visible assertion output.
  - Enables richer diagnostics tied to source expressions (not just runtime values).
  - Supports “update expected value” workflows in tests via stack-based source rewriting hooks.
- **Risks / edge cases**:
  - `templatedResult` stores untyped `map[string]interface{}`; key mismatches are runtime failures.
  - Cross-file global coupling (`notStdlibErrorType` uses vars defined in `compare.go`) can break if refactored incorrectly.
  - Template parse/execute errors degrade to generic “failed to render failure message”.
- **Study notes**:
  - `Result` intentionally minimal; richer behavior is type-asserted by higher layers.
  - AST-aware formatting is a key differentiator from simpler assert libraries.
  - `UpdatedExpected` indicates tooling-oriented behavior embedded in assertion results, not just pass/fail state.

