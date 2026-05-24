# Research: sources/desktop/gnome-shell/tests/unit/timeLimitsManager.js

Source group: `group-010347-80200b5d5933`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/tests/unit/breakManager.js`

- **Purpose**: Unit-tests `BreakManager` behavior with a deterministic simulated clock/event queue instead of real idle/time sources.
- **Important symbols/config**: `TestHarness`, `mockClock`, `mockIdleMonitor`, `mockSettingsFactory`, `BreakState`; actions `delayBreak()`, `skipBreak()`, `takeBreak()`.
- **Dependencies**: `GLib.MainLoop`, GNOME Shell `misc/breakManager.js`, Jasmine `describe/it/expect`.
- **Integration role**: Verifies state machine transitions (`DISABLED`, `ACTIVE`, `IDLE`, `BREAK_DUE`, `IN_BREAK`) and break scheduling logic against GSettings-driven configuration.
- **Risks**: Harness assumes strict event ordering and single idle/active watches; race-like behavior in real shell/event loop may differ.
- **Study notes**: Good reference for how break timing fields (`currentBreakStartTime`, `lastBreakEndTime`) are expected to mutate across user actions.

## `sources/desktop/gnome-shell/tests/unit/errorUtils.js`

- **Purpose**: Tests `logErrorUnlessCancelled()` logging policy.
- **Important symbols/config**: Spy on `globalThis.logError`; handles plain `Error`, `GLib.Error`, remote DBus-wrapped errors.
- **Dependencies**: `GLib`, `Gio`, `misc/errorUtils.js`.
- **Integration role**: Guards UX/noise policy: cancellation is non-error and should not be logged.
- **Risks**: Depends on exact cancellation classification via `Gio.IOErrorEnum.CANCELLED` and DBus encoding behavior.
- **Study notes**: Confirms API contract returns boolean (`true` logged, `false` suppressed).

## `sources/desktop/gnome-shell/tests/unit/extensionUtils.js`

- **Purpose**: Validates extension metadata parsing and extension object serialization/deserialization.
- **Important symbols/config**: `loadExtensionMetadata`, `serializeExtension`, `deserializeExtension`, `ExtensionType`; fixture directories encode failure modes.
- **Dependencies**: `Gio`, `GLib.Variant`, `misc/extensionUtils.js`, filesystem fixtures.
- **Integration role**: Protects extension loading boundary (metadata schema correctness) and IPC-safe state transport (`a{sv}`).
- **Risks**: Error matching uses regex on message text; brittle if wording changes.
- **Study notes**: `createExtensionObject()` mirrors `ExtensionManager` construction expectations (useful for extension lifecycle understanding).

## `sources/desktop/gnome-shell/tests/unit/fileUtils.js`

- **Purpose**: Tests file utility helpers for data-dir collection and recursive delete/move behavior.
- **Important symbols/config**: `collectFromDatadirs(SUBDIR, includeUser)`, `recursivelyDeleteDir`, `recursivelyMoveDir`, helper `touchFile`.
- **Dependencies**: `GLib`, `Gio`, `misc/fileUtils.js`.
- **Integration role**: Ensures shell file operations behave correctly across user/system datadirs, nested dirs, and symlinks.
- **Risks**: Real filesystem permission/atomicity edge cases are not modeled.
- **Study notes**: Asserts ordering rule: user datadir entries precede system ones when both included.

## `sources/desktop/gnome-shell/tests/unit/highlighter.js`

- **Purpose**: Table-driven tests for search-term highlighting output markup safety and correctness.
- **Important symbols/config**: `Highlighter.highlight()`, term arrays including duplicates/empty/null, entity-heavy inputs.
- **Dependencies**: `Pango.parse_markup`, `misc/util.js`.
- **Integration role**: Protects search UI rendering by ensuring highlights are both accurate and valid Pango markup.
- **Risks**: Cases focus on Latin/ASCII patterns; Unicode grapheme edge cases are not covered.
- **Study notes**: Demonstrates escaping-vs-highlighting precedence (`&`, `<`, `'`) and overlap behavior.

## `sources/desktop/gnome-shell/tests/unit/injectionManager.js`

- **Purpose**: Verifies runtime method override/injection and restoration for plain JS objects and GObject vfuncs.
- **Important symbols/config**: `InjectionManager.overrideMethod()`, `restoreMethod()`, `clear()`, injected method map `INJECTIONS`.
- **Dependencies**: `GObject`, `extensions/extension.js` (`InjectionManager`), shell environment.
- **Integration role**: Critical for extension monkey-patching lifecycle and cleanup safety.
- **Risks**: Heavy dynamic patching can hide signature mismatches; tests mostly happy-path.
- **Study notes**: Confirms cleanup semantics for both prototype-level and instance-level patches, including vfunc restoration.

## `sources/desktop/gnome-shell/tests/unit/insertSorted.js`

- **Purpose**: Tests sorted insertion helper behavior and boundary correctness.
- **Important symbols/config**: `insertSorted(array, value, compareFn?)`; custom comparator and duplicate insertion ordering.
- **Dependencies**: `misc/util.js`.
- **Integration role**: Supports stable ordered collections in shell utilities/UI models.
- **Risks**: No performance assertions for large arrays; only correctness and bounds-safety.
- **Study notes**: Explicitly checks comparator not called for empty array and no out-of-bounds comparisons at edges.

## `sources/desktop/gnome-shell/tests/unit/jsParse.js`

- **Purpose**: Regression suite for parsing helpers used by JS completion/evaluation safety logic.
- **Important symbols/config**: `findMatchingQuote`, `findMatchingBrace`, `getExpressionOffset`, `getDeclaredConstants`, `isUnsafeExpression`; `evalIfSafe()` harness.
- **Dependencies**: `misc/jsParse.js`, shell environment, global `eval`.
- **Integration role**: Defends REPL/completion features from syntax and unsafe-eval pitfalls.
- **Risks**: In “Matching slash search”, test calls `findMatchingQuote()` instead of slash-specific function; may mask real regressions.
- **Study notes**: Safety tests also assert no global-scope pollution pre/post eval attempts.

## `sources/desktop/gnome-shell/tests/unit/markup.js`

- **Purpose**: Validates `fixMarkup()` for safe conversion/escaping of user-visible text with partial markup.
- **Important symbols/config**: `fixMarkup(text, allowMarkup)`, custom matcher `toParseCorrectlyAndMatch`, broad malformed-tag corpus.
- **Dependencies**: `Pango.parse_markup`, `misc/util.js`.
- **Integration role**: Prevents broken/injected markup in message list and notification UI rendering.
- **Risks**: Behavior tied to allowed-tag policy (`b/i/u`, no attributes); policy changes require large test updates.
- **Study notes**: Clear distinction between “converted” mode (preserve known safe tags) and fully escaped mode.

## `sources/desktop/gnome-shell/tests/unit/params.js`

- **Purpose**: Tests parameter parsing/merging helper defaulting and strictness.
- **Important symbols/config**: `Params.parse(params, defaults, allowExtras?)`.
- **Dependencies**: `misc/params.js`.
- **Integration role**: Shared defensive utility for option objects across shell modules.
- **Risks**: Only shallow object behavior covered; nested-structure merge semantics not tested.
- **Study notes**: Default contract is strict schema (reject unknown keys) unless explicitly overridden.

## `sources/desktop/gnome-shell/tests/unit/signalTracker.js`

- **Purpose**: Tests tracked signal connection/disconnection lifecycle for GObject and custom EventEmitter emitters.
- **Important symbols/config**: `connectObject`, `disconnectObject`, `TransientSignalHolder`, `registerDestroyableType`.
- **Dependencies**: `GObject`, `misc/signals.js`, `misc/signalTracker.js`.
- **Integration role**: Central leak-prevention mechanism for automatic signal cleanup on object destruction.
- **Risks**: Minimal concurrency/reentrancy coverage; mainly API-shape and lifecycle correctness.
- **Study notes**: `TransientSignalHolder` is a scoped connection bucket that can be destroyed independently of owner.

## `sources/desktop/gnome-shell/tests/unit/timeLimitsManager.js`

- **Purpose**: Comprehensive simulation-based tests for screen-time limits, history persistence, parental controls integration, and clock anomalies.
- **Important symbols/config**: `TestHarness` with event queue; enums `TimeLimitsState`, `UserState`; mock factories for login manager/user, settings, parental controls manager, timer child proxy; history file temp handling.
- **Dependencies**: `GLib`, `Gio`, `misc/timeLimitsManager.js`, D-Bus-like mock APIs (`logind`, `Malcontent`, timer daemon).
- **Integration role**: Validates multi-source policy engine combining settings, user session state, history, and parental controls estimated times.
- **Risks**: Shutdown check is acknowledged as not fully synchronized (`FIXME`); potential async race blind spot. Also high harness complexity can hide divergence from real D-Bus signal timing.
- **Study notes**: Key coverage areas:
  - GSettings enable/disable and rapid toggling.
  - Daily limit reach/reset across day boundary.
  - History file load/validation/expiry/deletion behavior.
  - Forward/backward wall-clock jumps and suspend/resume handling.
  - Parental controls session-limit changes and usage recording (`RecordUsageAsync`).

## `sources/desktop/gnome-shell/tests/unit/url.js`

- **Purpose**: Table-driven tests for URL extraction in message text.
- **Important symbols/config**: `findUrls()` output `{url, pos}`; cases include scheme/no-scheme, punctuation trimming, invalid pseudo-URLs.
- **Dependencies**: `misc/util.js`.
- **Integration role**: Drives clickable-link detection behavior in message/notification surfaces.
- **Risks**: Pattern-based URL parsing may still have internationalized domain/Unicode edge cases outside this corpus.
- **Study notes**: Tests carefully distinguish trailing punctuation inclusion/exclusion and multiple URL detection in one string.

## `sources/desktop/gnome-shell/tests/unit/versionCompare.js`

- **Purpose**: Tests GNOME version comparator semantics.
- **Important symbols/config**: `GNOMEversionCompare()`, handling of legacy `3.38`, major-only, point releases, and pre-release tags (`alpha`, `beta`, `rc`).
- **Dependencies**: `misc/util.js`.
- **Integration role**: Used for extension compatibility and version-gated behavior decisions.
- **Risks**: Pre-release ordering assumptions are encoded; any policy change needs synchronized updates in compatibility logic/tests.
- **Study notes**: Comparator treats release builds as newer than corresponding pre-release and supports empty-string as lowest value.

