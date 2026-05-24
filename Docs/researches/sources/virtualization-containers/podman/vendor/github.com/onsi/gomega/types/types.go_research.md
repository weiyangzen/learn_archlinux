# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/types/types.go

Source group: `group-035412-c271f1cc9feb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/types/types.go`

### Purpose
Defines the core public type contracts (interfaces and function signatures) for Gomega assertions. This file is API-shaping: it specifies how synchronous/asynchronous assertions, matchers, and failure hooks interoperate without providing implementation.

### Important symbols / configuration surfaces
- `GomegaFailHandler`: callback signature for assertion failures (`message`, optional `callerSkip` stack adjustment).
- `GomegaTestingT`: minimal test adapter interface (`Helper`, `Fatalf`) to integrate with `testing.T`-like runners.
- `Gomega` interface:
  - Sync assertions: `Ω`, `Expect`, `ExpectWithOffset`.
  - Async assertions: `Eventually*`, `Consistently*`.
  - Global async timing controls:
    - `SetDefaultEventuallyTimeout`
    - `SetDefaultEventuallyPollingInterval`
    - `SetDefaultConsistentlyDuration`
    - `SetDefaultConsistentlyPollingInterval`
  - Context-timeout behavior toggles:
    - `EnforceDefaultTimeoutsWhenUsingContexts`
    - `DisableDefaultTimeoutsWhenUsingContext`
- `GomegaMatcher`: required matcher contract (`Match`, `FailureMessage`, `NegatedFailureMessage`).
- `OracleMatcher`: optional extension allowing future-change prediction via `MatchMayChangeInTheFuture`.
- Helper `MatchMayChangeInTheFuture(matcher, value)`: uses `OracleMatcher` when available; defaults to `true` (assume mutable outcome).
- `AsyncAssertion`: fluent async API (`Should/To/...`, `WithTimeout`, `WithPolling`, `WithContext`, `MustPassRepeatedly`, etc.).
- `Assertion`: fluent sync API plus `Error()` mode for error-centric assertions.

### Dependencies
- Standard library only:
  - `context` for context-bound async assertions.
  - `time` for timeout/polling/duration knobs.
- Uses `any` (Go 1.18+) throughout API surface for flexible matcher inputs.

### Integration role in repo
- Vendored under Podman’s dependency tree; acts as foundational contract layer for Gomega-driven tests.
- Other vendored Gomega packages (matchers/assertion engines) must conform to these interfaces.
- Test code in dependent components can rely on this stable surface independent of concrete implementation details.

### Risks / sharp edges
- `any`-typed APIs defer type safety to runtime; matcher misuse appears as runtime errors/failures.
- Global default timeout setters can create hidden cross-test coupling if modified in shared test process.
- Context behavior toggle methods (`Enforce...` vs `Disable...`) can materially change async wait semantics and cause flaky or unexpectedly long/short waits.
- `MatchMayChangeInTheFuture` defaults to `true` for non-oracle matchers, potentially preventing short-circuit optimization.
- `callerSkip`/`WithOffset` usage is error-prone; incorrect offsets degrade failure location clarity.

### Study notes
- Distinguish sync (`Assertion`) vs polling async (`AsyncAssertion`) flow; async adds temporal controls and context propagation.
- `OracleMatcher` is a performance/correctness optimization hook for `Eventually`/`Consistently`.
- The `To/Should/NotTo/ToNot` methods are semantic aliases; useful when reading varied style conventions in tests.
- `Error()` on `Assertion` is a specialized pathway worth tracing in implementation files for error assertion behavior.

