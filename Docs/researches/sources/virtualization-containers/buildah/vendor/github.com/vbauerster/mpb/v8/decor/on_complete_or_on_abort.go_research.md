# Research: sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_complete_or_on_abort.go

Source group: `group-027858-71f2cf2b6b2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/any.go`
- **Purpose:** Adapter that turns a plain `DecorFunc` into a full `Decorator`.
- **Important symbols/config:** `Any(fn, wcc...)`, private `any` struct embedding `WC`, `any.Decor()` calls `WC.Format`.
- **Dependencies:** `Decorator`, `DecorFunc`, `Statistics`, `WC`, `initWC` from same package.
- **Integration role:** Core constructor used by most higher-level decorators to avoid custom struct boilerplate.
- **Risks:** If `fn` closes over mutable state and a decorator instance is shared across bars, race risk (also documented in package docs).
- **Study notes:** `var _ Decorator = any{}` is compile-time interface conformance check.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/counters.go`
- **Purpose:** Numeric/size counter decorators for current/total/inverted progress with optional unit scaling.
- **Important symbols/config:** `Counters*`, `Total*`, `Current*`, `InvertedCurrent*`; unit switch on `SizeB1024`, `SizeB1000`, or default integer; default formats (`"% d / % d"`, `"%d"`, etc.).
- **Dependencies:** `fmt.Sprintf`, `Statistics`, `Any`, size formatter types from `size_type.go`.
- **Integration role:** Human-readable progress labels (counts or bytes) for bar append/prepend decorators.
- **Risks:** `unit` is `interface{}` with type-switch semantics; wrong type silently falls to plain integer path.
- **Study notes:** Inverted current uses `s.Total - s.Current`; negative output is possible if caller over-increments.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/decorator.go`
- **Purpose:** Defines the decorator framework contracts, width sync, formatting behavior, and progress `Statistics`.
- **Important symbols/config:** bit flags `DindentRight`, `DextraSpace`, `DSyncWidth*`; interfaces (`Decorator`, `Synchronizer`, `Formatter`, `Wrapper`, `EwmaDecorator`, `AverageDecorator`, `ShutdownListener`); `WC` with `Format/Init/Sync`.
- **Dependencies:** `github.com/mattn/go-runewidth`, `time`, `fmt` for panic message.
- **Integration role:** Shared substrate all decorators rely on for aligned rendering and inter-bar width synchronization.
- **Risks:** `WC.Sync()` panics if sync flag set but `Init()` not called; `Format` can block on sync channels if orchestration is incorrect.
- **Study notes:** `initWC` keeps the last provided `WC` from variadic args, then initializes it.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/doc.go`
- **Purpose:** Package-level usage/concurrency guidance.
- **Important symbols/config:** Advises creating a fresh decorator per `*mpb.Bar` when decorators have closure state.
- **Dependencies:** Documentation-only.
- **Integration role:** Explains safe composition pattern in multi-bar setups.
- **Risks:** Reusing stateful decorators across bars can cause races or mixed output.
- **Study notes:** Explicit “Don’t/Do” snippets are key operational guidance.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/elapsed.go`
- **Purpose:** Elapsed time decorator from start time until completion/abort.
- **Important symbols/config:** `Elapsed(style, ...)`, `NewElapsed(style, start, ...)`, `chooseTimeProducer(style)`.
- **Dependencies:** `time`, `Statistics`, `Any`.
- **Integration role:** Time display companion to throughput/ETA decorators.
- **Risks:** Internal `msg` closure state is mutable; shared instance across bars is unsafe.
- **Study notes:** Once bar is completed/aborted, last elapsed value is retained (no further updates).

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/eta.go`
- **Purpose:** ETA decorators using EWMA or total-average timing, plus output smoothing normalizers.
- **Important symbols/config:** `EwmaETA`, `EwmaNormalizedETA`, `MovingAverageETA`, `AverageETA`, `NewAverageETA`, `TimeNormalizer` and two built-ins (`MaxTolerateTimeNormalizer`, `FixedIntervalTimeNormalizer`), `chooseTimeProducer`.
- **Dependencies:** `github.com/VividCortex/ewma`, `math`, `time`, `fmt`.
- **Integration role:** Predictive time-left rendering; integrates with bar `EwmaIncr...` update paths via `EwmaDecorator`.
- **Risks:** Accuracy depends on correct `EwmaUpdate` usage; closure-based normalizers keep mutable state and are not share-safe across bars.
- **Study notes:** `average == nil` in `MovingAverageETA` defaults to package median average (`NewMedian()`).

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/meta.go`
- **Purpose:** Wrapper to post-process decorator output string (e.g., ANSI styling) without changing width.
- **Important symbols/config:** `Meta(decorator, fn)`, `metaWrapper.Decor`, `Unwrap`.
- **Dependencies:** `Decorator`, `Wrapper`, `Statistics`.
- **Integration role:** Composable visual-layer transformation atop existing decorators.
- **Risks:** `fn` must preserve terminal behavior; adding non-printing codes without width adjustments can visually misalign.
- **Study notes:** Returns `nil` if input decorator is `nil` (safe chain behavior).

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/moving_average.go`
- **Purpose:** Moving-average helpers: thread-safe wrapper and fixed-size median implementation.
- **Important symbols/config:** `threadSafeMovingAverage`, `NewThreadSafeMovingAverage`, `medianWindow` (3-sample), `NewMedian`.
- **Dependencies:** `github.com/VividCortex/ewma`, `sync`, `sort`.
- **Integration role:** Plug-in average engines for ETA/speed decorators.
- **Risks:** `medianWindow` is not synchronized; use wrapper when shared concurrently.
- **Study notes:** Median window shifts last 3 samples and returns middle sorted value, smoothing out spikes.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/name.go`
- **Purpose:** Constant text decorator.
- **Important symbols/config:** `Name(str, wcc...)` implemented via `Any`.
- **Dependencies:** `Any`, `Statistics`.
- **Integration role:** Prefix/label for bar identity.
- **Risks:** Minimal; static output.
- **Study notes:** No runtime mutation path by design.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_abort.go`
- **Purpose:** Conditional wrappers for abort state: replace output with fixed message or apply meta transform.
- **Important symbols/config:** `OnAbort`, `OnAbortMeta`, wrappers with `Decor` and `Unwrap`.
- **Dependencies:** `Decorator`, `Wrapper`, `Statistics`.
- **Integration role:** Lifecycle-specific display customization for aborted bars.
- **Risks:** `OnAbort` formats replacement via wrapper `WC`; width behavior may differ from wrapped decorator’s typical output.
- **Study notes:** `OnAbortMeta` decorates wrapped decorator’s own output only when aborted.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_abort_or_on_complete.go`
- **Purpose:** Convenience combinators applying same behavior for abort and complete events.
- **Important symbols/config:** `OnAbortOrOnComplete`, `OnAbortMetaOrOnCompleteMeta`.
- **Dependencies:** Composition of `OnAbort*` and `OnComplete*`.
- **Integration role:** Reduces call-site boilerplate for terminal-state messaging/styling.
- **Risks:** Behavior ordering follows wrapper nesting; here both states receive same message/function.
- **Study notes:** Pure composition; no new state or logic.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_complete.go`
- **Purpose:** Conditional wrappers for completion state, analogous to abort wrappers.
- **Important symbols/config:** `OnComplete`, `OnCompleteMeta`, wrappers with `Decor` and `Unwrap`.
- **Dependencies:** `Decorator`, `Wrapper`, `Statistics`.
- **Integration role:** Final-state text swap or styling once bar completes.
- **Risks:** Same alignment caveat as other wrappers if replacement/meta changes visible width assumptions.
- **Study notes:** `nil` decorator input returns `nil`, allowing safe optional chaining.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_complete_or_on_abort.go`
- **Purpose:** Alternate convenience combinators (complete-first composition) for complete/abort handling.
- **Important symbols/config:** `OnCompleteOrOnAbort`, `OnCompleteMetaOrOnAbortMeta`.
- **Dependencies:** `OnComplete*`, `OnAbort*`.
- **Integration role:** Same practical role as inverse-order file, exposed as explicit API variant.
- **Risks:** Mostly equivalent with same message/function; order only matters if future wrappers introduce asymmetry.
- **Study notes:** Useful for readability at call sites depending on preferred semantic ordering.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/on_condition.go`
- **Purpose:** Simple conditional decorator selection helpers.
- **Important symbols/config:** `OnCondition`, `OnPredicate`, `Conditional`, `Predicative`.
- **Dependencies:** None external; uses `Decorator` type.
- **Integration role:** Feature flags/runtime gating for optional decorators.
- **Risks:** `Predicative` evaluates predicate once at construction, not per render tick.
- **Study notes:** To get dynamic per-update condition, caller must implement it inside a custom `DecorFunc`.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/percentage.go`
- **Purpose:** Percentage decorator with custom formatter type controlling `%` suffix and spacing.
- **Important symbols/config:** `percentageType` implementing `fmt.Formatter`; `Percentage`/`NewPercentage`.
- **Dependencies:** `fmt`, `strconv`, internal helper `github.com/vbauerster/mpb/v8/internal.Percentage`.
- **Integration role:** Canonical percent progress indicator with configurable precision/format.
- **Risks:** Formatter panics on `st.Write` error (rare but explicit).
- **Study notes:** Unsupported verbs default to integer-like percent (`'f'`, precision `0`).

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/size_type.go`
- **Purpose:** Byte-size formatter types for 1024-based (KiB/MiB...) and 1000-based (KB/MB...) units.
- **Important symbols/config:** `SizeB1024`, `SizeB1000`, `Format` methods, unit constants, `go:generate stringer` directives.
- **Dependencies:** `fmt`, `strconv`; generated `String()` impls in companion files.
- **Integration role:** Shared units used by counters and speed decorators for readable throughput/data totals.
- **Risks:** Formatter panics on writer errors; unit selection does not special-case negative values.
- **Study notes:** Space before unit is controlled by `' '` fmt flag.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1000_string.go`
- **Purpose:** Generated `String()` for `SizeB1000` unit constants.
- **Important symbols/config:** Constant-name tables and exact-value switch cases.
- **Dependencies:** `strconv`; coupled to constants in `size_type.go`.
- **Integration role:** Supplies unit label strings used by `SizeB1000.Format`.
- **Risks:** Must be regenerated if constants change; guard function enforces compile-time mismatch detection.
- **Study notes:** Default branch returns `"SizeB1000(<value>)"` for unknown values.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1024_string.go`
- **Purpose:** Generated `String()` for `SizeB1024` unit constants.
- **Important symbols/config:** Name tables for `b`, `KiB`, `MiB`, `GiB`, `TiB`; value switch.
- **Dependencies:** `strconv`; tied to `size_type.go` constants.
- **Integration role:** Unit suffix provider for `SizeB1024.Format`.
- **Risks:** Same regeneration requirement and compile-time guard pattern as 1000 variant.
- **Study notes:** Fallback textual form preserves raw numeric value.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/speed.go`
- **Purpose:** Speed decorators (EWMA-based and average-since-start) with optional byte-unit scaling.
- **Important symbols/config:** `FmtAsSpeed`, `EwmaSpeed`, `MovingAverageSpeed`, `AverageSpeed`, `NewAverageSpeed`, `chooseSpeedProducer`; structs `movingAverageSpeed`, `averageSpeed`.
- **Dependencies:** `fmt`, `io`, `math`, `time`, `github.com/VividCortex/ewma`, size types.
- **Integration role:** Throughput visualization paired with progress bars and EWMA increment APIs.
- **Risks:** EWMA path depends on correct `EwmaUpdate` calls; shared state (`zDur`, `msg`, averages) is mutable and not inherently safe for cross-bar sharing.
- **Study notes:** `FmtAsSpeed` composes existing formatter output and appends `"/s"`; default no-unit format is `"%f"`.

### `sources/virtualization-containers/buildah/vendor/github.com/vbauerster/mpb/v8/decor/spinner.go`
- **Purpose:** Animated spinner frame decorator.
- **Important symbols/config:** `defaultSpinnerStyle` rune frames, `Spinner(frames, wcc...)` with closure counter.
- **Dependencies:** `Any`, `Statistics`.
- **Integration role:** Activity indicator for indeterminate or ongoing progress display.
- **Risks:** Closure `count` is mutable state; sharing one spinner decorator across bars causes race/interleaved frame progression.
- **Study notes:** Passing `nil`/empty frames automatically uses bundled default style.

