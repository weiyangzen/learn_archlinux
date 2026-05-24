# Research: sources/input/libxkbcommon/test/data/keymaps/symbols-multi-keysyms-empty.xkb

Source group: `group-022779-7932f5d207c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/symbols-multi-keysyms-empty.xkb`
- **Purpose**: Negative/edge test map for symbol/action arrays containing mostly `NoSymbol` (including multi-level types), to verify parser and keymap compiler behavior when levels are present but empty.
- **Important symbols/config**: Minimal `xkb_keycodes`; rich `xkb_types` set (`TWO_LEVEL`, `FOUR_LEVEL_SEMIALPHABETIC`, etc.); compatibility `interpret` rules for keysyms `1..4`; keys `<12>/<13>` with `NoSymbol` + explicit `SetMods`; keys `<34>/<35>/<38>/<39>` with all-`NoAction()` action arrays.
- **Dependencies**: Depends on XKB grammar support for per-level `symbols[]`, `actions[]`, `repeat=No`, virtual modifiers (`NumLock`, `Alt`, `LevelThree`), and preserve rules in types.
- **Integration role**: Feeds libxkbcommon tests that validate handling of empty symbol slots and explicit actions without crashing or mis-resolving levels/modifiers.
- **Risks**: Easy to misread as redundant because many pairs are duplicated; subtle expectation differences between implicit default actions and explicit `NoAction()`.
- **Study notes**: Compare with `symbols-multi-keysyms.xkb` to isolate behavior differences between populated multi-keysyms and empty/missing symbol levels.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/symbols-multi-keysyms.xkb`
- **Purpose**: Positive syntax/semantics test for multi-keysym entries (`{ a, b }`) within symbol levels.
- **Important symbols/config**: Key definitions exercise single keysyms, `NoSymbol`, and brace-form multi-keysyms at different positions and levels (`<09>`..`<15>`); includes standard type/compat blocks and LED indicators.
- **Dependencies**: Requires parser support for multi-keysym list syntax inside a level and type resolution for mixed one/two/four-level keys.
- **Integration role**: Regression target for “multi keysym per level” handling in the keymap loader and symbol interpreter.
- **Risks**: Multi-keysym syntax is uncommon; parser/tokenizer regressions likely show up here first.
- **Study notes**: Focus on keys `<09>`-`<15>`; they are the real payload, everything else is mostly scaffolding.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/syntax-error.xkb`
- **Purpose**: Deliberately invalid keymap for parser error-path testing.
- **Important symbols/config**: Large near-realistic `evdev`-style map (`xkb_keycodes`, `types`, `compat`, `symbols`, `geometry`) with injected invalid token line `SYNTAX ERROR` inside `<BKSP>` symbol definition.
- **Dependencies**: Exercises full grammar pipeline (not just minimal snippets), including geometry parsing before/after an injected syntax failure point.
- **Integration role**: Ensures diagnostics and failure handling work on complex inputs and do not produce undefined behavior after encountering bad syntax.
- **Risks**: Because file is huge, future edits can accidentally move or mask the intended error site; tests may fail for unrelated formatting drift.
- **Study notes**: The intentional fault is local; the rest is realistic context to test robust recovery/reporting.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/syntax-error2.xkb`
- **Purpose**: Tiny invalid-input test for operator/token validation.
- **Important symbols/config**: In `interpret ISO_Level2_Latch...`, uses `action == LatchMods(...)` (invalid `==` where assignment `=` is expected).
- **Dependencies**: Parser must reject invalid assignment syntax inside compatibility actions.
- **Integration role**: Fast, isolated regression test for lexical/grammar strictness.
- **Risks**: Minimal context means failures could be less representative of full-map behavior, but good for pinpointing parser regressions.
- **Study notes**: Useful pair with `syntax-error.xkb`: one broad realistic invalid file, one minimal targeted invalid construct.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/unbound-vmod.xkb`
- **Purpose**: Test behavior around virtual-modifier/group interactions where effective modifier bindings are atypical or partially unbound.
- **Important symbols/config**: Full `complete` types/compat map; explicit group declarations (`group 2/3/4 = AltGr`); keys like `<LVL3>` use action `SetMods(modifiers=LevelThree)`; `<RALT>` emits `ISO_Level3_Shift` but is `ONE_LEVEL`; many symbols map, German layout variant.
- **Dependencies**: Relies on virtual modifier machinery (`LevelThree`, `AltGr`, etc.), compat `interpret` rules, and modifier maps in `xkb_symbols`.
- **Integration role**: Stress case for resolving virtual modifiers when symbol/action/modifier-map relationships are nonstandard.
- **Risks**: Very large fixture; hard to spot the exact “unbound” trigger. Small edits to compat/type blocks can unintentionally change expected resolution.
- **Study notes**: Track `LevelThree`/`AltGr` flow across `types`, `compat`, `symbols`, and `modifier_map` to understand the specific edge condition.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/unicode-keysyms.xkb`
- **Purpose**: Boundary and validity test for Unicode keysym parsing/conversion.
- **Important symbols/config**: Symbol entries include raw numeric keysyms (`0x01000000`, `0x01110000`) and named Unicode forms (`U0100`, `UD7FF`, `UD800`, `UDFFF`, `UE000`, `UFFFE`, `U10FFFF`), spanning valid, surrogate, noncharacter, and out-of-range-like values.
- **Dependencies**: Depends on keysym-to-Unicode logic and parser acceptance rules for `Uxxxx`/`Uxxxxxx` tokens and hexadecimal numeric keysyms.
- **Integration role**: Regression coverage for Unicode normalization/validation boundaries in libxkbcommon symbol handling.
- **Risks**: Boundary cases are easy to mis-handle (off-by-one around surrogate/noncharacter planes); behavior may differ between parser acceptance and runtime semantic interpretation.
- **Study notes**: Key rows `AE01`..`AE11`, `AD01`..`AD12`, `AC01`..`AC11`, and `BKSL` are the critical boundary set.

## FILE: `sources/input/libxkbcommon/test/data/keymaps/unsupported-x11-actions`
- **Purpose**: Test that unsupported/unknown X11-style action keysyms in `interpret` clauses are handled safely.
- **Important symbols/config**: Minimal keymap; `interpret` entries for `ISO_Lock` and numeric keysyms `0x00010000`..`0x00010003`, all mapped to `NoAction()`.
- **Dependencies**: Parser and compat interpreter must accept the syntax while preserving unsupported-action semantics without crashes.
- **Integration role**: Guards compatibility layer behavior when encountering legacy or unknown X11 action keysyms.
- **Risks**: Numeric constants are opaque; intent is easy to lose without comments or nearby test assertions.
- **Study notes**: Treat as a focused compatibility fixture, not a functional layout.

