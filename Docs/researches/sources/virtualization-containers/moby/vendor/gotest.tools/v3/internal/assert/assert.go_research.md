# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/assert/assert.go

Source group: `group-034536-8a600ae7564c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/assert/assert.go`

**Purpose**
- Core assertion evaluator for internal `gotest.tools` logic.
- Normalizes multiple assertion input styles (`bool`, `error`, `cmp.Comparison`, legacy funcs) into pass/fail and logging behavior.

**Important symbols / configuration**
- `LogT` and `helperT`: minimal test interfaces; `Helper()` marks call sites correctly in test output.
- `Eval(...) bool`: main dispatcher by dynamic type of `comparison`.
- `failureMessage = "assertion failed: "`: common log prefix.
- `runCompareFunc`: legacy adapter for `func() (bool, string)`.
- `logFailureFromBool`: reconstructs original boolean expression via AST/source lookup.
- `failureMsgFromError`: special-case typed-nil errors (`(*MyErr)(nil)`).
- `boolFailureMessage(ast.Expr)`: converts common AST forms into human-readable failure text.

**Dependencies**
- `gotest.tools/v3/assert/cmp`: modern comparison/result model.
- `gotest.tools/v3/internal/source`: call-site AST extraction and formatting.
- `gotest.tools/v3/internal/format`: merges framework failure text with optional user message.
- Go stdlib: `go/ast`, `go/token`, `reflect`, `fmt`.

**Integration role**
- Sits between public assert/check wrappers and comparison implementations.
- Provides consistent failure formatting across assertion styles.
- Delegates structured comparison execution to `RunComparison` (in `result.go`).

**Risks / edge cases**
- Stack-depth constants (`stackIndex = 3`) are brittle if wrapper layers change.
- `Eval` treats `comparison == nil` as success; can mask accidental nil comparisons.
- AST/source extraction failure degrades message quality and logs extra errors.
- Default `invalid Comparison` path only logs; misuse is runtime-detected, not compile-time.

**Study notes**
- Read this with `result.go` to understand full fail-path behavior.
- Typed-nil handling in `failureMsgFromError` is a subtle but important correctness detail.
- Expression-to-message mapping in `boolFailureMessage` is optimized for quick human diagnosis.

---

## FILE: `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/assert/result.go`

**Purpose**
- Executes `cmp.Comparison` results, handles optional in-source expected-value updates, and builds failure messages with argument context.

**Important symbols / configuration**
- `RunComparison(...) bool`: central execution path for `cmp.Comparison`.
- `source.IsUpdate()`: toggles update mode (auto-rewrite expected values when supported).
- `updateExpected` interface: opt-in mutation hook via `UpdatedExpected(stackIndex int)`.
- Result-shape interfaces:
  - `resultWithComparisonArgs` (`FailureMessage(args []ast.Expr)`)
  - `resultBasic` (`FailureMessage()`)
- Arg selectors:
  - `ArgsAfterT`
  - `ArgsFromComparisonCall`
  - `ArgsAtZeroIndex`
- `filterPrintableExpr` + `isShortPrintableExpr`: keep AST args readable in failure output.

**Dependencies**
- `cmp.Comparison`/`cmp.Result` contract from `gotest.tools/v3/assert/cmp`.
- `internal/source` for update mode and call-argument AST capture.
- `internal/format` for custom message composition.
- `go/ast`, `errors`, `fmt`.

**Integration role**
- Called by `Eval` when assertion input is comparison-based.
- Bridges raw comparison result objects to user-facing test logs.
- Supports richer diagnostics by passing selected source expressions into failure formatting.

**Risks / edge cases**
- Same stack-depth fragility (`stackIndex = 3`) for source lookup and updates.
- Update mode can silently change source files when `source.IsUpdate()` is enabled.
- If result type doesn’t implement expected interfaces, logs “invalid Result type” and loses detailed diagnostics.
- `filterPrintableExpr` intentionally drops many AST forms; may omit useful context for complex expressions.

**Study notes**
- The update pipeline (`IsUpdate` + `updateExpected`) is key for understanding “self-healing” test expectations.
- Arg-selector strategy indicates this package is reused by different public assertion signatures.
- Failure quality depends heavily on AST availability and selector correctness.

