# Research: sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/polling_signal_error.go

Source group: `group-035404-b2dd5870bcdb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/assertion.go`
- **Purpose:** Core synchronous assertion path for `Expect`/`Ω` style checks, including positive/negative matcher evaluation and failure reporting.
- **Important symbols/config:** `Assertion` (tracks `actuals`, `actualIndex`, `vet`, `offset`, `g`), `NewAssertion`, `Error()` (switches to error-tail semantics), `Should/ShouldNot/To/ToNot/NotTo`, `match`, `vetActuals`, `vetError`, package-level `vetActuals`.
- **Dependencies:** `types.GomegaMatcher` interface, `Gomega.Fail/THelper`, `format.Object` for rich error rendering, `reflect` for zero-value checks.
- **Integration role:** Called from `Gomega.Expect*`; vets multi-return-style inputs (`actual, err`) before matcher execution; enforces Go idiom that non-selected values must be zero/nil.
- **Risks:** `buildDescription` assumes format-string path when first arg is not `func() string`; wrong types can panic. `reflect.DeepEqual` zero checks may surprise for complex comparable semantics.
- **Study notes:** `offset` is central for accurate failure stack frames; `Error()` changes `actualIndex` to last value and uses `vetError` to only enforce zeroing when error is non-nil.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/async_assertion.go`
- **Purpose:** Implements `Eventually`/`Consistently` polling engine, including function invocation, matcher polling, timeout/context handling, and progress/failure messaging.
- **Important symbols/config:** `AsyncAssertion`, `AsyncAssertionType`, `buildActualPoller`, `processReturnValues`, `afterTimeout`, `afterPolling`, `match`, `mustPassRepeatedly`, context-aware progress reporter attach.
- **Dependencies:** `context`, `time`, `sync`, `runtime`, `reflect`, `errors`; internal `PollingSignalError` (`StopTrying`, `TryAgainAfter`); `types.MatchMayChangeInTheFuture`.
- **Integration role:** Constructed by `Gomega.makeAsyncAssertion`; drives retries and early exits; merges function-return errors and matcher errors into one narrative failure.
- **Risks:** Heavy reflection/signature inference can produce runtime errors for ambiguous function shapes. Uses panic/recover for control flow (intentional but subtle). Concurrency around state for progress reporting is mutex-protected but still complex.
- **Study notes:** Supports two async styles: return values or injected `Gomega` parameter assertions. Context defaults differ based on `EnforceDefaultTimeoutsWhenUsingContexts` and assertion type.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/duration_bundle.go`
- **Purpose:** Central default timing configuration for async assertions, with env-var overrides and interval parsing helpers.
- **Important symbols/config:** `DurationBundle`, env var constants (`GOMEGA_DEFAULT_EVENTUALLY_TIMEOUT`, etc.), `FetchDefaultDurationBundle`, `durationFromEnv`, `toDuration`.
- **Dependencies:** `os` env lookup, `time.ParseDuration`, `reflect`-based numeric/string coercion.
- **Integration role:** `Gomega` stores this bundle and async assertions read from it when explicit intervals are absent.
- **Risks:** Invalid env durations panic at startup/config read. `toDuration` accepts broad numeric/string inputs, which is convenient but can hide unit mistakes (numeric treated as seconds).
- **Study notes:** Presence (not value) of `GOMEGA_ENFORCE_DEFAULT_TIMEOUTS_WHEN_USING_CONTEXTS` toggles enforcement.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/gomega.go`
- **Purpose:** Main internal `Gomega` object wiring fail handler/test helper, creating sync and async assertion objects, and exposing default timing mutators.
- **Important symbols/config:** `Gomega` struct (`Fail`, `THelper`, `DurationBundle`), `ConfigureWithFailHandler`, `ConfigureWithT`, `Expect*`, `Eventually*`, `Consistently*`, `makeAsyncAssertion`.
- **Dependencies:** `types.GomegaTestingT`, `types.GomegaFailHandler`, `context`, `time`, internal `toDuration` and `NewAsyncAssertion`.
- **Integration role:** Entry point between test code and assertion internals; parses ambiguous async argument lists (actual/context/intervals) and normalizes into `AsyncAssertion`.
- **Risks:** Argument ambiguity handling around leading context + duration is backward-compat driven and subtle; misordered args can fail late via `Fail`.
- **Study notes:** `baseOffset := 3` in async construction is tuned for user-facing stack traces.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/polling_signal_error.go`
- **Purpose:** Defines structured control-flow errors for async polling loops (`stop now`, `retry after duration`) with optional wrapped causes and attachments.
- **Important symbols/config:** `PollingSignalError` interface, factories `StopTrying`/`TryAgainAfter`, `PollingSignalErrorImpl`, `Successfully`, `Now` (panic), `AsPollingSignalError`.
- **Dependencies:** `errors.As` for unwrapping, `time.Duration`, standard error wrapping style.
- **Integration role:** Consumed heavily by `async_assertion.go` to alter polling behavior without treating signal conditions as ordinary failures.
- **Risks:** `Now()` panic-based signaling requires callers to rely on recover-aware paths; misuse outside async assertion context can crash test flow.
- **Study notes:** `Successfully()` only matters for `Consistently` early-success semantics; attachments feed richer diagnostic output.

### `sources/virtualization-containers/podman/vendor/github.com/onsi/gomega/internal/vetoptdesc.go`
- **Purpose:** Guards optional description arguments to prevent accidental matcher placement in first position.
- **Important symbols/config:** `vetOptionalDescription(assertion string, optionalDescription ...any)`.
- **Dependencies:** `types.GomegaMatcher`, `fmt` panic message with usage hint (`And/Or/SatisfyAll/SatisfyAny`).
- **Integration role:** Called by sync and async assertion entrypoints before match execution.
- **Risks:** Enforced via panic (not returned error), so bad callsites fail hard.
- **Study notes:** Only first optional argument is vetted; matchers can still appear later for formatted descriptions.

