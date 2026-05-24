# Research: sources/virtualization-containers/containerd/internal/failpoint/fail_test.go

Source group: `group-028487-e29465dae05b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/internal/failpoint/fail.go`

### Purpose
Implements a lightweight failpoint engine for containerd internals: parse a rule string, track remaining trigger counts, and execute injected behaviors (`off`, `error`, `panic`, `delay`) in sequence.

### Important symbols and configuration
- `Type` enum: `TypeOff`, `TypeError`, `TypePanic`, `TypeDelay`.
- `Failpoint`:
  - `entries []*failpointEntry`: parsed cascade terms.
  - embedded `sync.Mutex`: protects mutable `count` fields.
  - `NewFailpoint(fnName, terms)`: parses failpoint expression.
  - `Evaluate()`: executes next eligible action immediately.
  - `DelegatedEval() EvalFn`: decrements count under lock, returns callable to run outside lock.
  - `Marshal()`: serializes current state (`count*type(arg)->...`).
- Parsing pipeline:
  - `parseTerms` for `term->term...`
  - `parseTerm` for `count*type[(arg)]`
  - `parseType` for action-specific args
  - `parseInt64` for numeric fields with explicit terminator.
- Grammar behavior is strict:
  - `off` has no argument.
  - `error(...)`, `panic(...)` require non-empty arg.
  - `delay(ms)` requires non-negative integer text (digits only).

### Dependencies
Uses only Go stdlib: `bytes`, `fmt`, `strconv`, `strings`, `sync`, `time`.

### Integration role
Provides deterministic fault injection hooks for internal code paths, useful for testing resilience/error handling by consuming scripted behaviors across repeated calls.

### Risks / edge cases
- `fnName` is stored but unused in this file (possible dead metadata / missed observability hook).
- `TypePanic` intentionally panics; callers must recover where appropriate.
- Very large `delay` values may overflow `time.Duration` conversion semantics.
- `Marshal` and `evaluate` rely on type assertions (`arg.(string)`, `arg.(time.Duration)`); safe for parser-created entries, unsafe for externally mutated state.
- No validation against negative `count` beyond parser format constraints.

### Study notes
- Key design choice: decrement/selection under mutex, execution outside mutex avoids lock-holding during sleep/panic/error creation.
- Cascade semantics are “first entry with `count > 0` wins”; later entries are only reachable after earlier counts are exhausted.

---

## FILE: `sources/virtualization-containers/containerd/internal/failpoint/fail_test.go`

### Purpose
Validates parser strictness/round-trip formatting and runtime behavior sequencing of failpoint execution.

### Important symbols and test coverage
- `TestParseTerms`:
  - Table-driven valid/invalid expressions for all types and cascade syntax.
  - Verifies `NewFailpoint` error expectations.
  - For valid cases, asserts `fp.Marshal()` matches original terms exactly.
- `TestEvaluate`:
  - Uses chain: `error -> off -> delay -> panic`.
  - Asserts call-by-call behavior:
    - first returns expected error
    - second returns nil
    - third sleeps ~1s and returns nil
    - fourth panics with expected payload
  - Confirms post-consumption marshal counts all reach zero.
  - Confirms further calls are no-op (`nil`).

### Dependencies
Go stdlib test packages: `testing`, plus `reflect`, `time`.

### Integration role
Acts as specification for grammar and execution semantics; protects behavior relied on by fault-injection users in containerd internal tests.

### Risks / gaps in tests
- No concurrency test for simultaneous `Evaluate` calls.
- No direct tests for overflow/extreme numeric boundaries.
- No explicit assertions around malformed trailing data beyond listed cases.
- `fnName` not validated/used, consistent with production code’s current behavior.

### Study notes
- Parser tests double as grammar documentation.
- Runtime test confirms consumption order and that panic path still decrements count before executing action.

