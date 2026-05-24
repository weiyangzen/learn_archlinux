# Research: sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_abort_or_on_complete.go

Source group: `group-037433-c97abb59fb51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/any.go`
- **Purpose:** Adapter that turns a `DecorFunc` callback into a full `Decorator`.
- **Important symbols/config:** `Any(fn, wcc...)`, private `any` struct embedding `WC`, `Decor` calling `d.Format(d.fn(s))`.
- **Dependencies:** Local `Decorator`, `DecorFunc`, `Statistics`, and width config initializer `initWC`.
- **Integration role:** Foundational constructor used by many higher-level decorators to avoid custom struct boilerplate.
- **Risks:** If callback closes over mutable state and shared across bars, race risk remains outside this file.
- **Study notes:** This is the minimal decorator implementation path in the package.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/counters.go`
- **Purpose:** Provides decorators for displaying current/total counters and variants (`Current`, `Total`, inverted current), with optional byte units.
- **Important symbols/config:** `Counters`, `Total`, `Current`, `InvertedCurrent`, plus wrappers like `*NoUnit`, `*KibiByte`, `*KiloByte`; defaults for empty format strings.
- **Dependencies:** `fmt.Sprintf`, unit types `SizeB1024`/`SizeB1000`, `Any`.
- **Integration role:** Common progress text renderers for numeric and byte-sized workloads.
- **Risks:** Uses `unit interface{}` with runtime type switch; unsupported types silently fall back to plain integers.
- **Study notes:** Formatting semantics rely on custom `fmt.Formatter` behavior of size types (space flag controls separator before unit).

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/decorator.go`
- **Purpose:** Core decorator contracts and width-synchronization/formatting infrastructure.
- **Important symbols/config:** `Decorator`, `DecorFunc`, `Statistics`, `WC`, `Sync`, flags (`DindentRight`, `DextraSpace`, `DSyncWidth*`), `TimeStyle`.
- **Dependencies:** `github.com/mattn/go-runewidth` for visual width/padding.
- **Integration role:** Every decorator depends on `WC.Format` and optional sync channels for aligned multi-bar output.
- **Risks:** `WC.Sync()` panics if sync-enabled WC wasn’t initialized via `Init`; channel-based sync can block if orchestration misuses it.
- **Study notes:** `Init` intentionally overwrites `sync` each call so global `WCSync*` presets are reusable safely per decorator instance.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/doc.go`
- **Purpose:** Package-level concurrency guidance and usage examples.
- **Important symbols/config:** Warning about closure state and not sharing one decorator instance across multiple `*mpb.Bar`.
- **Dependencies:** Documentation-only.
- **Integration role:** Explains safe construction pattern for all decorators in this package.
- **Risks:** Ignoring guidance can create data races in stateful decorators.
- **Study notes:** Key rule: create a new decorator object per bar, even if logic/string is “same”.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/elapsed.go`
- **Purpose:** Elapsed-time decorator from start time.
- **Important symbols/config:** `Elapsed`, `NewElapsed`, `chooseTimeProducer(style)`, cached `msg` retained after completion/abort.
- **Dependencies:** `time` package and shared time-style producer from `eta.go`.
- **Integration role:** Shows running elapsed duration in selected formatting mode.
- **Risks:** Captured mutable `msg` means shared instance across bars is unsafe.
- **Study notes:** On completion/abort it stops updating and returns the last computed value.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/eta.go`
- **Purpose:** ETA decorators using EWMA or average duration, plus normalization strategies.
- **Important symbols/config:** `EwmaETA`, `MovingAverageETA`, `AverageETA`, `NewAverageETA`, `TimeNormalizer`, `MaxTolerateTimeNormalizer`, `FixedIntervalTimeNormalizer`, `chooseTimeProducer`.
- **Dependencies:** `github.com/VividCortex/ewma`, `math`, `time`, `fmt`.
- **Integration role:** Consumes progress updates (`s.Total`, `s.Current`) and optional `Bar.EwmaIncr...` timing data to estimate remaining time.
- **Risks:** Output quality depends on caller feeding `EwmaUpdate`; hour formatting uses `% 60` (wraps at 60h), which may under-represent very long jobs.
- **Study notes:** `MovingAverageETA` defaults to a median-of-3 estimator (`NewMedian`) when no average implementation is provided.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/meta.go`
- **Purpose:** Generic wrapper to post-process decorator output (e.g., ANSI styling) without affecting width calculation.
- **Important symbols/config:** `Meta(decorator, fn)`, `metaWrapper.Decor`, `Unwrap`.
- **Dependencies:** Local `Decorator`/`Wrapper`.
- **Integration role:** Composable styling layer around existing decorators.
- **Risks:** If `fn` changes visible width (not just ANSI escapes), returned width may become inconsistent.
- **Study notes:** Returns `nil` when input decorator is `nil`, keeping wrapper composition safe.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/moving_average.go`
- **Purpose:** Moving-average helpers: thread-safe wrapper and median window implementation.
- **Important symbols/config:** `threadSafeMovingAverage`, `NewThreadSafeMovingAverage`, `medianWindow` (fixed 3-sample median), `NewMedian`.
- **Dependencies:** `github.com/VividCortex/ewma`, `sync`, `sort`.
- **Integration role:** Supports ETA/speed decorators with pluggable smoothing behavior.
- **Risks:** Median window is tiny (3 samples), so output can still be noisy for bursty workloads.
- **Study notes:** `NewThreadSafeMovingAverage` is idempotent for already wrapped instances.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/name.go`
- **Purpose:** Static text decorator.
- **Important symbols/config:** `Name(str, wcc...)` via `Any` closure returning constant string.
- **Dependencies:** Local `Any`.
- **Integration role:** Typical prefix/label decorator for bars.
- **Risks:** Minimal; still follows same “don’t share mutable decorators” guidance though this one is effectively immutable.
- **Study notes:** Useful baseline for understanding custom decorator creation.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_abort.go`
- **Purpose:** Conditional wrappers that override or transform output when a bar is aborted.
- **Important symbols/config:** `OnAbort`, `OnAbortMeta`, wrappers with `Unwrap`.
- **Dependencies:** Local decorator interfaces and `WC.Format`.
- **Integration role:** Terminal-state customization for failure/abort paths.
- **Risks:** Comment notes no effect for `bar.Abort(true)` path; behavior depends on upstream abort semantics.
- **Study notes:** `OnAbort` replaces text; `OnAbortMeta` keeps text but decorates it.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_abort_or_on_complete.go`
- **Purpose:** Convenience combinators applying same behavior on abort or complete.
- **Important symbols/config:** `OnAbortOrOnComplete`, `OnAbortMetaOrOnCompleteMeta`.
- **Dependencies:** Built from `OnAbort*` and `OnComplete*`.
- **Integration role:** Reduces call-site boilerplate for symmetric terminal-state handling.
- **Risks:** Wrapper order is fixed; if future wrappers have side effects, order matters.
- **Study notes:** Pure composition file, no new rendering logic.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_complete.go`
- **Purpose:** Conditional wrappers for complete-state output replacement or meta transformation.
- **Important symbols/config:** `OnComplete`, `OnCompleteMeta`, wrappers implementing `Wrapper`.
- **Dependencies:** Local `Decorator`, `WC.Format`.
- **Integration role:** Final success-message or styling overlays.
- **Risks:** Similar width mismatch risk as `Meta` when meta function alters visible width.
- **Study notes:** Symmetric design with abort wrappers keeps API predictable.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_complete_or_on_abort.go`
- **Purpose:** Convenience aliases for complete-first composition order.
- **Important symbols/config:** `OnCompleteOrOnAbort`, `OnCompleteMetaOrOnAbortMeta`.
- **Dependencies:** `OnComplete*`, `OnAbort*`.
- **Integration role:** Alternative wrapper chaining entrypoint for identical combined semantics.
- **Risks:** Mostly readability/intent ambiguity between this and inverse-named twin file.
- **Study notes:** Functionally close to `on_abort_or_on_complete.go`, but composition order differs.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/on_condition.go`
- **Purpose:** Conditional decorator selection utilities.
- **Important symbols/config:** `OnCondition`, `OnPredicate`, `Conditional`, `Predicative`.
- **Dependencies:** None outside local interfaces.
- **Integration role:** Lets callers enable/disable decorations dynamically without external if-else clutter.
- **Risks:** `Predicative` evaluates predicate once at construction, not per render tick.
- **Study notes:** For runtime-changing conditions, this API is insufficient unless caller rebuilds decorator.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/percentage.go`
- **Purpose:** Percentage decorator with custom formatting semantics and `%` suffix handling.
- **Important symbols/config:** `percentageType` implementing `fmt.Formatter`, `Percentage`, `NewPercentage`.
- **Dependencies:** `fmt`, `strconv`, internal helper `github.com/vbauerster/mpb/v8/internal` (`internal.Percentage`).
- **Integration role:** Standard progress completion renderer.
- **Risks:** `Format` panics on writer error (common across this package’s formatter implementations).
- **Study notes:** Space flag produces `"1 %"` vs `"1%"`, mirroring size/speed formatter style.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/size_type.go`
- **Purpose:** Byte-size formatter types for binary (`1024`) and decimal (`1000`) units.
- **Important symbols/config:** `SizeB1024`, `SizeB1000`, constants for unit thresholds, `Format` methods, stringer generation directives.
- **Dependencies:** `fmt`, `strconv`, generated `String()` methods in companion files.
- **Integration role:** Used by counters/speed decorators for human-readable throughput/size values.
- **Risks:** Supports up to TiB/TB only; larger values stay in top unit without escalation.
- **Study notes:** Format verb handling mirrors `fmt` defaults for float-like verbs and supports precision override.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1000_string.go`
- **Purpose:** Generated `String()` for `SizeB1000` units.
- **Important symbols/config:** Constant-name tables and switch cases for exact unit constants.
- **Dependencies:** Generated from `stringer`; uses `strconv`.
- **Integration role:** Supplies unit suffix text used by `SizeB1000.Format`.
- **Risks:** Must be regenerated if unit constants change; guard function enforces compile-time mismatch detection.
- **Study notes:** Non-unit values return `SizeB1000(<n>)`, useful for debugging invalid constants.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/sizeb1024_string.go`
- **Purpose:** Generated `String()` for `SizeB1024` units.
- **Important symbols/config:** Unit names `b`, `KiB`, `MiB`, `GiB`, `TiB`; compile-time index guards.
- **Dependencies:** Generated by `stringer`; uses `strconv`.
- **Integration role:** Supplies binary unit suffixes for `SizeB1024.Format`.
- **Risks:** Same regeneration coupling as decimal version.
- **Study notes:** Distinguishes IEC binary units (`KiB`, `MiB`) from SI decimal units in `SizeB1000`.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/speed.go`
- **Purpose:** Speed decorators (EWMA-based and average-based), with byte/s output formatting.
- **Important symbols/config:** `FmtAsSpeed`, `EwmaSpeed`, `MovingAverageSpeed`, `AverageSpeed`, `NewAverageSpeed`, `chooseSpeedProducer`.
- **Dependencies:** `ewma`, `math`, `time`, `fmt`, `io`, local size formatter types.
- **Integration role:** Reports throughput for long-running transfers/tasks in mpb bars.
- **Risks:** `MovingAverageSpeed` assumes non-nil `average`; unlike ETA path, no nil guard before `Value()`/`Add()`.
- **Study notes:** Uses nanosecond normalization (`*1e9` / `1e9`) to convert duration-based averages into per-second rates.

### `sources/virtualization-containers/skopeo/vendor/github.com/vbauerster/mpb/v8/decor/spinner.go`
- **Purpose:** Frame-based spinner decorator.
- **Important symbols/config:** `defaultSpinnerStyle` braille frames; `Spinner(frames, wcc...)` with closure counter.
- **Dependencies:** Local `Any`.
- **Integration role:** Lightweight activity indicator, especially for indeterminate progress.
- **Risks:** Closure `count` is mutable; shared decorator instance across bars can race and interleave frames.
- **Study notes:** Accepts custom frame sets; falls back to defaults when nil/empty.

