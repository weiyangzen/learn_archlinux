# Research: sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_complete_or_on_abort.go

Source group: `group-035519-af26411598be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/any.go`
- **Purpose:** Minimal adapter that turns a `DecorFunc` callback into a full `Decorator`.
- **Key symbols:** `Any(fn, wcc...)`, private `any` struct (`WC` + `fn`), `Decor(s)` calling `d.Format(d.fn(s))`.
- **Dependencies:** `WC` initialization via `initWC`; `DecorFunc`/`Statistics`/`Decorator` from `decorator.go`.
- **Integration role:** Foundation utility used by many higher-level decorators to avoid custom struct boilerplate.
- **Risks:** Callback closures can carry mutable state; sharing one decorator instance across bars can race.
- **Study notes:** Treat `Any` as the canonical path for custom decorators unless sync/listener behavior is needed.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/counters.go`
- **Purpose:** Numeric progress decorators for `current/total`, `total`, `current`, and inverted current; supports raw, base-1024, base-1000 units.
- **Key symbols:** `Counters*`, `Total*`, `Current*`, `InvertedCurrent*`; all route through `fmt.Sprintf` producers and `Any(...)`.
- **Dependencies:** `SizeB1024`, `SizeB1000` formatters and `Statistics` fields (`Current`, `Total`).
- **Integration role:** Common textual progress labels beside bars; unit-aware byte display.
- **Risks:** `unit` is `interface{}` with type-switch, so wrong type silently falls back to raw integers; `s.Total-s.Current` can show negative values if current exceeds total.
- **Study notes:** Default formats differ by unit (`"% d"` style spacing for sized units vs `"%d"` raw).

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/decorator.go`
- **Purpose:** Core contracts and width/synchronization machinery for all decorators.
- **Key symbols:** `Decorator`, `DecorFunc`, `Statistics`, `WC`, `Sync`, flag bits (`DindentRight`, `DextraSpace`, `DSyncWidth`, shortcuts), auxiliary interfaces (`Wrapper`, `EwmaDecorator`, `AverageDecorator`, `ShutdownListener`).
- **Dependencies:** `github.com/mattn/go-runewidth` for visual width and fill behavior.
- **Integration role:** Every decorator embeds/uses `WC`; mpb runtime relies on `Sync()` and `Format()` semantics for aligned multi-bar rendering.
- **Risks:** `Sync()` panics if sync-configured `WC` wasn’t initialized; `Format()` with `DSyncWidth` uses channel send/recv and can block if orchestration is broken.
- **Study notes:** `initWC` takes the last provided `WC` only; globals (`WCSync*`) are reusable because `Init()` recreates `sync`.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/doc.go`
- **Purpose:** Package-level behavior note about concurrency and decorator instance sharing.
- **Key symbols:** Guidance: create separate decorator instances per `*mpb.Bar`.
- **Dependencies:** Conceptual dependency on mpb bar lifecycle/concurrency model.
- **Integration role:** Documents safe usage pattern for closure/stateful decorators.
- **Risks:** Reusing one decorator across bars can introduce data races.
- **Study notes:** This warning explains why many decorators keep internal mutable fields (`msg`, counters, timestamps).

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/elapsed.go`
- **Purpose:** Elapsed-time decorator from start time until completion/abort.
- **Key symbols:** `Elapsed(style, ...)`, `NewElapsed(style, start, ...)`, cached `msg`, `chooseTimeProducer`.
- **Dependencies:** `time.Now`, `time.Since`, `Statistics.Completed/Aborted`.
- **Integration role:** Displays live elapsed duration and freezes final value once bar ends.
- **Risks:** Closure holds mutable `msg`; shared use across bars is unsafe.
- **Study notes:** Uses same time-style producer as ETA logic.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/eta.go`
- **Purpose:** ETA decorators using EWMA-based or average-since-start estimates, plus output normalizers.
- **Key symbols:** `EwmaETA`, `EwmaNormalizedETA`, `MovingAverageETA`, `AverageETA`, `NewAverageETA`, `TimeNormalizer`, `MaxTolerateTimeNormalizer`, `FixedIntervalTimeNormalizer`, `chooseTimeProducer`.
- **Dependencies:** `github.com/VividCortex/ewma`, `math`, `time`.
- **Integration role:** Works with bar update APIs that feed iteration durations (`EwmaDecorator`), or with elapsed/current ratio (`AverageDecorator`).
- **Risks:** Time-style producers compute hours as `% 60`, so displays wrap after 59h; stateful normalizers/averages are not safe to share across bars without protection.
- **Study notes:** `MovingAverageETA` defaults to `NewMedian()` if average is nil, giving a robust short-window estimate.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/meta.go`
- **Purpose:** Generic wrapper to post-process decorator output text (e.g., ANSI styling) without changing width.
- **Key symbols:** `Meta(decorator, fn)`, `metaWrapper.Decor`, `Unwrap`.
- **Dependencies:** Wrapped `Decorator`; `Wrapper` interface contract.
- **Integration role:** Styling/composition layer preserving original view width accounting.
- **Risks:** `fn` mutates rendered text only; if it adds visible glyphs not accounted by original width, alignment can drift.
- **Study notes:** `nil` decorator yields `nil` (safe optional composition).

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/moving_average.go`
- **Purpose:** Moving-average helpers: mutex-protected wrapper and a fixed-size median implementation.
- **Key symbols:** `threadSafeMovingAverage`, `NewThreadSafeMovingAverage`, `medianWindow` (`Add/Value/Set`), `NewMedian`.
- **Dependencies:** `ewma.MovingAverage`, `sort`, `sync`.
- **Integration role:** Plug-in averages for ETA/speed decorators; median reduces outlier sensitivity.
- **Risks:** `NewThreadSafeMovingAverage` wraps but doesn’t deep-copy state; concurrent callers must consistently use the wrapped reference.
- **Study notes:** `medianWindow` tracks last 3 samples; `Value()` sorts a copy and returns median sample.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/name.go`
- **Purpose:** Static label decorator.
- **Key symbols:** `Name(str, wcc...)` returning `Any(func(...) string { return str }, ...)`.
- **Dependencies:** `Any`/`WC`.
- **Integration role:** Prefix/suffix text like task names in progress output.
- **Risks:** None significant beyond normal width-format behavior.
- **Study notes:** Immutable by design during decorator lifetime.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_abort.go`
- **Purpose:** Conditional wrappers that alter output when bar aborts.
- **Key symbols:** `OnAbort`, `onAbortWrapper`, `OnAbortMeta`, `onAbortMetaWrapper`, `Unwrap`.
- **Dependencies:** `Statistics.Aborted`, wrapped `Decorator`.
- **Integration role:** Abort-specific message or abort-only styling.
- **Risks:** Comment notes `bar.Abort(true)` bypasses effect; callers may misexpect behavior.
- **Study notes:** Message wrapper uses `d.Format(d.msg)` to preserve width behavior.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_abort_or_on_complete.go`
- **Purpose:** Convenience combinators for same behavior on abort or completion.
- **Key symbols:** `OnAbortOrOnComplete`, `OnAbortMetaOrOnCompleteMeta`.
- **Dependencies:** Composes `OnAbort*` and `OnComplete*`.
- **Integration role:** Reduces caller boilerplate for “terminal state” formatting.
- **Risks:** Wrapper order determines which branch executes first if both flags are true; here abort wrapper is outermost in first helper.
- **Study notes:** Pure composition file, no new state.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_complete.go`
- **Purpose:** Conditional wrappers for completion state.
- **Key symbols:** `OnComplete`, `onCompleteWrapper`, `OnCompleteMeta`, `onCompleteMetaWrapper`, `Unwrap`.
- **Dependencies:** `Statistics.Completed`, wrapped `Decorator`.
- **Integration role:** Final completion message/styling.
- **Risks:** Meta function can inject escape sequences that may not match width assumptions.
- **Study notes:** Mirrors `on_abort.go` pattern closely.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_complete_or_on_abort.go`
- **Purpose:** Alternate combinators with completion wrapper outermost.
- **Key symbols:** `OnCompleteOrOnAbort`, `OnCompleteMetaOrOnAbortMeta`.
- **Dependencies:** `OnComplete*`, `OnAbort*`.
- **Integration role:** Same terminal-state convenience as sibling file, but opposite composition order.
- **Risks:** If both complete and aborted are true, output precedence differs from `on_abort_or_on_complete.go`.
- **Study notes:** Useful to verify bar state invariants in caller/runtime.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/on_condition.go`
- **Purpose:** Conditional decorator selection helpers.
- **Key symbols:** `OnCondition`, `OnPredicate`, `Conditional`, `Predicative`.
- **Dependencies:** None beyond `Decorator` type.
- **Integration role:** Enables runtime toggles for appending decorators.
- **Risks:** `Predicative` evaluates predicate immediately, not lazily per render call.
- **Study notes:** Can return `nil` decorator branches; callers must handle nil where used.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/percentage.go`
- **Purpose:** Percentage decorator with custom formatter behavior and `%` suffix.
- **Key symbols:** `percentageType` implementing `fmt.Formatter`, `Percentage`, `NewPercentage`.
- **Dependencies:** `internal.Percentage(...)` from mpb internal package, `fmt`, `strconv`.
- **Integration role:** Standard percent progress display with flexible precision/spacing.
- **Risks:** `Format` panics on `st.Write` error (rare but hard-fail).
- **Study notes:** Unsupported verbs fallback to integer-like `f` with zero precision.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/size_type.go`
- **Purpose:** Byte-size formatting types for 1024-based and 1000-based units.
- **Key symbols:** `SizeB1024`, `SizeB1000`, their `Format` methods; unit constants; `go:generate stringer` directives.
- **Dependencies:** Generated `String()` methods (`sizeb1024_string.go`, `sizeb1000_string.go`), `fmt`, `strconv`.
- **Integration role:** Reusable typed formatter used by counters/speed decorators.
- **Risks:** Panic on write error; unit choice is magnitude-based and may surprise callers expecting fixed unit output.
- **Study notes:** `' '` format flag inserts a space before unit (`"1 MiB"` vs `"1MiB"`).

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1000_string.go`
- **Purpose:** Generated `String()` mapping for `SizeB1000` unit constants.
- **Key symbols:** `String()` switch for `_b/_KB/_MB/_GB/_TB`, compile-time constant-check helper.
- **Dependencies:** Generated from stringer; used by `SizeB1000.Format`.
- **Integration role:** Supplies unit suffix tokens (`b`, `KB`, `MB`, `GB`, `TB`).
- **Risks:** If constants change without regeneration, suffix mapping breaks (guard hints this).
- **Study notes:** File is generated; manual edits should be avoided.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1024_string.go`
- **Purpose:** Generated `String()` mapping for `SizeB1024` unit constants.
- **Key symbols:** `String()` switch for `_ib/_iKiB/_iMiB/_iGiB/_iTiB`, compile-time constant-check helper.
- **Dependencies:** Generated from stringer; used by `SizeB1024.Format`.
- **Integration role:** Supplies IEC suffix tokens (`b`, `KiB`, `MiB`, `GiB`, `TiB`).
- **Risks:** Same regeneration coupling risk as other generated string file.
- **Study notes:** `-trimprefix=_i` explains constant names in generated code.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/speed.go`
- **Purpose:** Throughput decorators (`/s`) using EWMA or average-from-start estimation.
- **Key symbols:** `FmtAsSpeed`, `speedFormatter`, `EwmaSpeed`, `MovingAverageSpeed`, `AverageSpeed`, `NewAverageSpeed`, `chooseSpeedProducer`.
- **Dependencies:** `ewma`, `math`, `time`, size types.
- **Integration role:** Live transfer/processing speed display for progress bars.
- **Risks:** Stateful fields (`zDur`, `msg`, `start`) are mutable; sharing decorators can race; default raw-unit format is `%f` (can be noisy).
- **Study notes:** EWMA path expects caller to feed per-update durations via bar EWMA increment APIs.

### `sources/virtualization-containers/podman/vendor/github.com/vbauerster/mpb/v8/decor/spinner.go`
- **Purpose:** Animated spinner decorator cycling through rune frames.
- **Key symbols:** `defaultSpinnerStyle` (Braille frames), `Spinner(frames, wcc...)`, closure-local `count`.
- **Dependencies:** `Any`/`Statistics`.
- **Integration role:** Visual activity indicator, especially when bar semantics are indefinite or slow-updating.
- **Risks:** Mutable `count` in closure means shared instance across bars/goroutines is race-prone.
- **Study notes:** Empty/nil `frames` falls back to default style; every `Decor` call advances frame.

