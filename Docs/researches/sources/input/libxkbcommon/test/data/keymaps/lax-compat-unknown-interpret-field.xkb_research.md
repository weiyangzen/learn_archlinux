# Research: sources/input/libxkbcommon/test/data/keymaps/lax-compat-unknown-interpret-field.xkb

Source group: `group-022775-d9db81a60336`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/input/libxkbcommon/test/data/keymaps/basic.xkb`
- **Purpose:** Minimal “normal” keymap using standard includes.
- **Important symbols/config:** `include "evdev+aliases(qwerty)"`, `types/compat "complete"`, `symbols "pc+us"`.
- **Dependencies:** System XKB data files (`evdev`, `aliases`, `complete`, `pc`, `us`).
- **Integration role / risks / study notes:** Baseline parser+resolver smoke test; failures usually indicate include path/resolution regressions.

### `sources/input/libxkbcommon/test/data/keymaps/bidi.xkb`
- **Purpose:** Tiny self-contained keymap with unusual section naming (`xkb_compatibility`).
- **Important symbols/config:** Single key `<> = 1`; one type; one `interpret VoidSymbol`.
- **Dependencies:** No external includes.
- **Integration role / risks / study notes:** Good for parser grammar/AST checks; risk is confusion between `xkb_compat` vs `xkb_compatibility` aliases.

### `sources/input/libxkbcommon/test/data/keymaps/compat-interpret.xkb`
- **Purpose:** Exercises `interpret` with multiple keysym encodings.
- **Important symbols/config:** Numeric keysyms (`0x...`), ASCII (`a`), Latin-1 (`adiaeresis`), Unicode (`U2728`, `U1F3BA`).
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Validates keysym lexer/normalization in compatibility rules; watch for Unicode/hex parse mismatches.

### `sources/input/libxkbcommon/test/data/keymaps/comprehensive-plus-geom.xkb`
- **Purpose:** Fully expanded “kitchen sink” keymap including geometry.
- **Important symbols/config:** Huge `keycodes`, many `types`, very large `compat` interpret table, multi-group `symbols`, `geometry "pc(pc105)"`, indicators, aliases.
- **Dependencies:** Semantically mirrors `evdev/complete/pc+us+inet+options`, but flattened in-file.
- **Integration role / risks / study notes:** End-to-end parser/serializer/reference corpus. High regression surface: virtual modifiers, explicit actions, indicator semantics, and legacy geometry handling.

### `sources/input/libxkbcommon/test/data/keymaps/digits.xkb`
- **Purpose:** Tests numeric key names/symbols and numeric `interpret` matching.
- **Important symbols/config:** Key names `<0>..<c>`, `interpret 0/1/2/3` and `0x...` forms, group lock actions.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Verifies ambiguity handling between digits as symbols vs numeric literals; group arithmetic is key risk.

### `sources/input/libxkbcommon/test/data/keymaps/divide-by-zero.xkb`
- **Purpose:** Negative test for expression evaluation errors.
- **Important symbols/config:** `MovePtr(x=(1/0), y=+1)` in compat action.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Ensures compile-time/runtime diagnostic path for invalid arithmetic; must not crash.

### `sources/input/libxkbcommon/test/data/keymaps/empty-compound-statements.xkb`
- **Purpose:** Stress test for partially empty key/type/action declarations.
- **Important symbols/config:** Keys with missing pieces, `virtualMods=none`, sparse `symbols[]`/`actions[]`, mixed `type[]`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Checks defaults/merging semantics; risk is accidental propagation of stale defaults across groups/levels.

### `sources/input/libxkbcommon/test/data/keymaps/empty-symbol-decl.xkb`
- **Purpose:** Regression test for rejected malformed symbol declaration.
- **Important symbols/config:** `key <SPC> { , [Space] };` (intentionally invalid syntax).
- **Dependencies:** Includes standard keycodes/types/compat.
- **Integration role / risks / study notes:** Parser hardening against former crash pattern.

### `sources/input/libxkbcommon/test/data/keymaps/escape-sequences.xkb`
- **Purpose:** Stress test for escape handling, invalid UTF/codepoints, and string decoding.
- **Important symbols/config:** Many escaped strings in section/type/key names and indicator names; mixed invalid/noncharacter examples.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Critical for robust lexer/string decoder behavior; risk is silent truncation or invalid Unicode acceptance differences.

### `sources/input/libxkbcommon/test/data/keymaps/explicit-actions.xkb`
- **Purpose:** Tests interaction between explicit `actions[]` and implicit compat interpretations across groups.
- **Important symbols/config:** Multi-layout symbols (`name[1..3]`), keys with selective explicit actions, complex types (`EIGHT_LEVEL...`).
- **Dependencies:** Self-contained full keymap.
- **Integration role / risks / study notes:** Validates “explicit action disables implicit interpret” rules and per-group inheritance edge cases.

### `sources/input/libxkbcommon/test/data/keymaps/extended-layout-indices-v1.xkb`
- **Purpose:** Extended group-index behavior without declaring extra group names.
- **Important symbols/config:** `symbols[1..4]`, indicator groups mask `0xfffffffa`, actions present per group.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Baseline for older index range behavior; watch wrap/clamp logic.

### `sources/input/libxkbcommon/test/data/keymaps/extended-layout-indices-v2.xkb`
- **Purpose:** Extended group-index behavior including non-contiguous/high group names.
- **Important symbols/config:** `name[5]="G5"`, `symbols[5..9]`, `Set/Latch/LockGroup` with large signed deltas.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Validates high group index addressing and group arithmetic under extended layout support.

### `sources/input/libxkbcommon/test/data/keymaps/group-index-names-1.xkb`
- **Purpose:** Group naming and indicator mask semantics (small index set).
- **Important symbols/config:** `name[1..4]`, `groupsRedirect=4`, indicator masks `0x08` and `0xfffffffe`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Tests relation between group numbers, masks, and effective output group.

### `sources/input/libxkbcommon/test/data/keymaps/group-index-names-2.xkb`
- **Purpose:** Group naming/masks at large index (`32`).
- **Important symbols/config:** Sparse names (`1,4,5,8,32`), `groupsRedirect=32`, indicator masks touching sign bit.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Exercises 32-bit mask boundaries and sparse group name tables.

### `sources/input/libxkbcommon/test/data/keymaps/group-index-names-3.xkb`
- **Purpose:** Minimal indicator naming around first/last group labels.
- **Important symbols/config:** Indicators `"First group"`/`"Last group"` with identical `groups=0x01`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Likely checks naming/selection logic rather than symbol output.

### `sources/input/libxkbcommon/test/data/keymaps/group-index-names-4.xkb`
- **Purpose:** Mixed absolute/relative group actions with redirect and indicator masks.
- **Important symbols/config:** `groupsRedirect=3`, actions `SetGroup(group=3/+3/2/+4/-1)`, masks `0xfffffffe`, `0x04`, `0xfffffffb`, `0x05`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Good edge-case corpus for group transition arithmetic and indicator evaluation.

### `sources/input/libxkbcommon/test/data/keymaps/high-keycodes-1.xkb`
- **Purpose:** Extreme keycode upper bound test.
- **Important symbols/config:** `maximum = 4294967294`, keycode also `4294967294`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Integer-width/overflow boundary validation for keycode storage.

### `sources/input/libxkbcommon/test/data/keymaps/high-keycodes-2.xkb`
- **Purpose:** Control case with normal keycode range.
- **Important symbols/config:** `maximum = 255`, key `<> = 8`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Comparison baseline against high-keycode variants.

### `sources/input/libxkbcommon/test/data/keymaps/high-keycodes-3.xkb`
- **Purpose:** High boundary with two adjacent top-range keycodes.
- **Important symbols/config:** `<min>=4294967293`, `<max>=4294967294`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Validates dense mapping near max unsigned range.

### `sources/input/libxkbcommon/test/data/keymaps/high-keycodes-4.xkb`
- **Purpose:** Sparse keycode distribution across low/mid/very high values.
- **Important symbols/config:** `15`, `4095`, `8192`, `16384`, `4294967294`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Tests map representations and lookup correctness with sparse huge domains.

### `sources/input/libxkbcommon/test/data/keymaps/host-no-pretty.xkb`
- **Purpose:** Host-derived full keymap encoded mostly as numeric keysyms (not pretty names).
- **Important symbols/config:** Large complete keymap; compat uses numeric keysym literals; symbols use numeric values (`0xff..`, `0x1008..`).
- **Dependencies:** Host/system XKB compilation output style.
- **Integration role / risks / study notes:** Serializer/normalizer regression target for non-pretty formatting; useful for round-trip fidelity checks.

### `sources/input/libxkbcommon/test/data/keymaps/host.xkb`
- **Purpose:** Host-derived full keymap with symbolic names.
- **Important symbols/config:** Same broad structure as `host-no-pretty`, but human-readable keysyms/actions and one custom `RedirectKey` interpret.
- **Dependencies:** Host/system layout + options materialized in-file.
- **Integration role / risks / study notes:** Reference corpus for realistic compiled output; compare against no-pretty variant to test canonicalization.

### `sources/input/libxkbcommon/test/data/keymaps/include-banana-implicit-default.xkb`
- **Purpose:** Include-name/default variant behavior with custom symbol section name.
- **Important symbols/config:** `xkb_symbols "banana"` defines `U1F349`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Ensures nonstandard section names and implicit/default include resolution paths work as intended.

### `sources/input/libxkbcommon/test/data/keymaps/include-capslock-custom.xkb`
- **Purpose:** Custom `capslock(...)` include variant test.
- **Important symbols/config:** `xkb_symbols "capslock(custom)"` maps `<CAPS>` to `XF86Fn`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Verifies variant naming and custom symbol map selection.

### `sources/input/libxkbcommon/test/data/keymaps/include-capslock-system.xkb`
- **Purpose:** System/default `capslock` symbols behavior.
- **Important symbols/config:** `<CAPS> -> Caps_Lock`, `modifier_map Lock { <CAPS> }`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Baseline to compare with custom capslock variant.

### `sources/input/libxkbcommon/test/data/keymaps/include-level3-explicit-default.xkb`
- **Purpose:** Level3 include/default behavior with explicit symbol definitions.
- **Important symbols/config:** `xkb_symbols "level3"` defines `<LVL3>` and `<RALT>` as `ISO_Level3_*`, sets `Mod5`.
- **Dependencies:** Local `xkb_types "basic"` + local compat.
- **Integration role / risks / study notes:** Tests explicit default section choice and Mod5 setup consistency.

### `sources/input/libxkbcommon/test/data/keymaps/integers-overflow.xkb`
- **Purpose:** Minimal scaffold likely used for integer-overflow parser tests.
- **Important symbols/config:** Very plain `minimum=1, maximum=255`, no special numeric payload in file body.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Probably paired with harness expectations around overflow handling elsewhere; file itself is a neutral control.

### `sources/input/libxkbcommon/test/data/keymaps/integers.xkb`
- **Purpose:** Integer literal/range behavior in actions.
- **Important symbols/config:** `MovePtr(y=32766)`, `SetGroup(group=+0)`, `LockGroup(group=+0)`, indicator index `32`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Verifies signed formatting (`+0`), upper small-int bounds, and action argument parsing.

### `sources/input/libxkbcommon/test/data/keymaps/invalid-escape-sequence.xkb`
- **Purpose:** Regression for invalid octal escapes inside include strings.
- **Important symbols/config:** `evde\0v...`, `com\401ple\777te`.
- **Dependencies:** Should still resolve to standard includes after escape rejection/ignoring.
- **Integration role / risks / study notes:** Prevents NUL-truncation and overflow-like escape bugs in include parser.

### `sources/input/libxkbcommon/test/data/keymaps/invalid-qualified-symbols-field.xkb`
- **Purpose:** Invalid qualified field in key symbol declaration.
- **Important symbols/config:** `garbage.symbols = [q, Q]`.
- **Dependencies:** Includes `evdev`, `basic`.
- **Integration role / risks / study notes:** Parser/semantic diagnostics for unknown qualified prefixes in symbols blocks.

### `sources/input/libxkbcommon/test/data/keymaps/invalid-qualified-type-field.xkb`
- **Purpose:** Invalid qualified fields inside type definitions.
- **Important symbols/config:** `garbage.modifiers`, `garbage.map`, `garbage.level_name`.
- **Dependencies:** Includes `pc` symbols.
- **Integration role / risks / study notes:** Ensures strict type-field validation and clear error reporting.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-aliases-1.xkb`
- **Purpose:** Basic key alias resolution.
- **Important symbols/config:** `alias <C> = <B>`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Simple alias map correctness baseline.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-aliases-2.xkb`
- **Purpose:** Many aliases pointing to one target.
- **Important symbols/config:** `<A>.. <P> -> <X>`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Tests alias table scaling/collision handling.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-aliases-3.xkb`
- **Purpose:** Alias behavior with numeric-looking key names.
- **Important symbols/config:** `<1>..<12>` plus aliases `<A>..<E> -> <1>`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Ensures tokenization of numeric key names and alias resolution remain stable.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-bounds-multiple-1.xkb`
- **Purpose:** Multi-key boundary test with moderate overflow beyond classic 255.
- **Important symbols/config:** `minimum=1`, `maximum=300`, keys at both ends.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Verifies accepted/rejected ranges for this parser mode/version.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-bounds-multiple-2.xkb`
- **Purpose:** High-range multi-key boundary test.
- **Important symbols/config:** `minimum=2`, `maximum=65535`, keys at both ends.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Exercises 16-bit boundary behavior.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-bounds-multiple-3.xkb`
- **Purpose:** Boundary test just above 16-bit max.
- **Important symbols/config:** `maximum=65538`, key `<B>=65538`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Validates overflow/limit handling for keycode constraints.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-bounds-single-1.xkb`
- **Purpose:** Single-key low-bound test.
- **Important symbols/config:** `<A>=1` with range `1..255`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Minimal boundary control case.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-bounds-single-2.xkb`
- **Purpose:** Single-key high-bound test above 255.
- **Important symbols/config:** range `8..300`, `<A>=300`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Isolates acceptance rules for single high keycode values.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-long-names-1-v1.xkb`
- **Purpose:** Legacy-style long/special key names and aliases.
- **Important symbols/config:** Names like `<0008>`, `<!fff>`, `<#001>` and alias chain.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Tests identifier grammar and key-name normalization for nonstandard forms.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-long-names-1-v2.xkb`
- **Purpose:** Very long key names and aliases near parser length limits.
- **Important symbols/config:** `long-name-...` and `long-alias-...` tokens in keycodes and symbols.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Guards against truncation, buffer handling, and symbol lookup with long identifiers.

### `sources/input/libxkbcommon/test/data/keymaps/keycodes-long-names-2.xkb`
- **Purpose:** Wide character-class coverage in key names plus long names.
- **Important symbols/config:** Names starting with punctuation (`<!008>`, `<$010>`, etc.) and long-name aliases.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Lexer acceptance matrix for key name syntax.

### `sources/input/libxkbcommon/test/data/keymaps/lax-compat-unknown-action-field.xkb`
- **Purpose:** Lax-mode compatibility unknown action-field tolerance.
- **Important symbols/config:** `interpret A... action=SetMods(modifiers=none)`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Likely used where strict mode errors but lax mode accepts/ignores extras.

### `sources/input/libxkbcommon/test/data/keymaps/lax-compat-unknown-action-value.xkb`
- **Purpose:** Lax-mode tolerance around compat action values.
- **Important symbols/config:** Single interpret using `NoAction()`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Companion to previous lax test; verifies diagnostics severity routing.

### `sources/input/libxkbcommon/test/data/keymaps/lax-compat-unknown-indicator-field.xkb`
- **Purpose:** Lax-mode indicator-field handling.
- **Important symbols/config:** Indicator declared in keycodes, minimal compat.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Targets unknown/extra indicator property behavior under lax parse policy.

### `sources/input/libxkbcommon/test/data/keymaps/lax-compat-unknown-interpret-field.xkb`
- **Purpose:** Lax-mode handling of interpret-field variations.
- **Important symbols/config:** Minimal `interpret A+AnyOfOrNone(all)`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Another policy test for “unknown/ignored vs hard-fail” in compat blocks.

### `sources/input/libxkbcommon/test/data/keymaps/lax-symbols-unknown-action-field.xkb`
- **Purpose:** Lax-mode unknown action field handling in `xkb_symbols`.
- **Important symbols/config:** Key with explicit `actions[1]=SetMods(...)`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Confirms per-key action parsing tolerance in symbols section.

### `sources/input/libxkbcommon/test/data/keymaps/lax-symbols-unknown-action-value.xkb`
- **Purpose:** Lax-mode unknown action value handling in symbols.
- **Important symbols/config:** Same structure but action `NoAction()`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Pairwise baseline for lax action-value behavior.

### `sources/input/libxkbcommon/test/data/keymaps/lax-symbols-unknown-key-field.xkb`
- **Purpose:** Lax-mode unknown key-field behavior in symbols entries.
- **Important symbols/config:** Minimal key with repeat/symbols/actions.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Helps ensure unknown key attributes don’t destabilize compilation in lax mode.

### `sources/input/libxkbcommon/test/data/keymaps/lax-types-unknown-type-field.xkb`
- **Purpose:** Lax-mode type-field validation behavior.
- **Important symbols/config:** Type named `"1"` with only `modifiers=none`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Checks permissiveness around unusual type identifiers/fields.

### `sources/input/libxkbcommon/test/data/keymaps/level-index-names.xkb`
- **Purpose:** Extreme level index naming test.
- **Important symbols/config:** `map[Shift]=2048`, `level_name[2048]="x"`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Validates large level-index support and sparse level-name maps.

### `sources/input/libxkbcommon/test/data/keymaps/masks-extra-bits.xkb`
- **Purpose:** Modifier mask truncation/extra-bits behavior.
- **Important symbols/config:** virtual modifier `X=0xf0000000`, action `SetMods(modifiers=0x1100)`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Ensures out-of-range bits are masked/handled predictably.

### `sources/input/libxkbcommon/test/data/keymaps/masks.xkb`
- **Purpose:** Comprehensive virtual-modifier mask parsing.
- **Important symbols/config:** Many virtual modifier declarations (`all`, hex masks, composed masks), type using `Test12`.
- **Dependencies:** Self-contained.
- **Integration role / risks / study notes:** Core coverage for mask parsing, normalization, and equivalence semantics.

### `sources/input/libxkbcommon/test/data/keymaps/modmap-none.xkb`
- **Purpose:** Deep test of `modmap None` reset semantics and merge modes.
- **Important symbols/config:** Repeated cycles of `modmap` set/reset by keycode and keysym; `augment/override/replace`; interactions after key replacement.
- **Dependencies:** Self-contained minimal complete types/compat.
- **Integration role / risks / study notes:** High-value semantic test for modifier map mutation logic; subtle ordering/merge bugs are likely here.

### `sources/input/libxkbcommon/test/data/keymaps/no-aliases.xkb`
- **Purpose:** Full keymap variant with keycode aliases intentionally removed.
- **Important symbols/config:** Large host-like map but no `alias` entries in keycodes section.
- **Dependencies:** Self-contained expanded full map.
- **Integration role / risks / study notes:** Validates behavior when consumers cannot rely on alias fallback; useful for strict key-name resolution paths.

