# Research: sources/input/libxkbcommon/test/data/keymaps/symbols-multi-actions-v1.xkb

Source group: `group-022778-f0804c909825`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v2-explicit.xkb`
- **Purpose:** Fully expanded XKB v2 fixture for string-compilation tests; almost every default is written explicitly (types, compat action defaults, per-level `actions[]`), so parser/serializer behavior can be validated without relying on implicit defaults.
- **Important symbols/config:**
  - Large `xkb_keycodes "evdev_aliases(qwerty)"` map with aliases/indicators.
  - `xkb_types "complete"` defines many virtual modifiers (`NumLock`, `LevelThree`, `LevelFive`, `AltGr`, etc.) and rich type matrix (`EIGHT_LEVEL*`, `FOUR_LEVEL*`, keypad, ctrl+alt types).
  - `xkb_compatibility` block is very explicit: global defaults for all action structs, many `interpret` rules, indicators, pointer/mouse-keys and VT-switch behaviors.
  - `xkb_symbols` contains 4 groups (`us`, `ru`, `ca(multix)`, `de(neo)`) with dense per-key `symbols` and explicit `actions`, including multi-keysym string literals (`{ H, E, ... }`) and private actions.
- **Dependencies:** XKB text v2 grammar; libxkbcommon keysym/action/type parsers; modifier semantics; action interpreter (`SetMods`, `LockMods`, `SetGroup`, `MovePtr`, `Private`, etc.).
- **Integration role:** Golden “explicit” output/input for regression tests around normalization, round-trip stability, and behavior-preserving serialization.
- **Risks/edge cases:** Very high complexity; unusual constructs (multi-codepoint symbol strings, nested action lists, pointer actions in symbol levels) can hide subtle parser regressions; intentional odd mappings (e.g., some Level5 lock paths mapping to `NumLock`) must not be “auto-corrected” by tooling.
- **Study notes:** Compare this file against `stringcomp-v2.xkb` to identify what libxkbcommon treats as implicit defaults in v2.

## `sources/input/libxkbcommon/test/data/keymaps/stringcomp-v2.xkb`
- **Purpose:** Compact/non-expanded counterpart to the explicit fixture; keeps behavior but omits many defaults to test canonical/minimal v2 representation.
- **Important symbols/config:**
  - Same broad structure as explicit variant: evdev-like keycodes, `complete` types, large compat table, multi-layout symbols.
  - Fewer explicit fields in `xkb_compatibility` and symbol actions; many defaults are omitted.
  - Keeps special semantic cases (multi-group layouts, modifier maps, high-level types, edge keysyms).
- **Dependencies:** Same XKB parser stack as explicit variant, plus defaulting logic (what values are inherited/assumed when omitted).
- **Integration role:** Regression target for string composer/normalizer: ensure minimized output still compiles to equivalent semantics.
- **Risks/edge cases:** If defaulting rules change, this file can silently shift behavior; comparing only textual diffs is insufficient without semantic comparison.
- **Study notes:** Treat this as the “canonical compact form” and validate equivalence against explicit form at AST/compiled-keymap level.

## `sources/input/libxkbcommon/test/data/keymaps/symbols-modifier_map.xkb`
- **Purpose:** Targeted fixture for `modifier_map` behavior and symbol validity edge cases.
- **Important symbols/config:**
  - Minimal keycode/type/compat scaffolding.
  - `xkb_symbols` uses tricky inputs: `NoSymbol`, `VoidSymbol`, non-BMP (`U1F54A`, `U1F3BA`), replacement char (`UFFFD`), and noncharacter code points (`UFDD0..UFDEF`, `UFFFE/UFFFF`).
  - `modifier_map Lock` includes many keys, including ones with atypical symbols and aliases (`<LOCK>` -> `<CAPS>`).
- **Dependencies:** Keysym parser (including Unicode forms), modifier-map resolution by keycode, alias handling.
- **Integration role:** Ensures symbol parsing and modifier-map assignment remain robust under unusual symbol values.
- **Risks/edge cases:** Confusion between symbol validity and modifier-map eligibility; parser changes around noncharacters or `VoidSymbol` handling can regress this.
- **Study notes:** Good file for isolating whether failures come from symbol decoding vs modifier-map application.

## `sources/input/libxkbcommon/test/data/keymaps/symbols-multi-actions-v1.xkb`
- **Purpose:** Minimal v1-style fixture for per-level action arrays with a single key and a single action.
- **Important symbols/config:**
  - One keycode (`<>`) and one type (`ONE_LEVEL`).
  - Compat interpretation for `A` and matching key-level action: `LockControls(controls=none,affect=neither)`.
- **Dependencies:** Legacy/v1 text handling for explicit `actions[]` in symbols, action parser for `LockControls`.
- **Integration role:** Smoke test for multi-action machinery in the smallest possible map.
- **Risks/edge cases:** Degenerate key name and minimal map can expose parser assumptions about key identifiers or required sections.
- **Study notes:** Use as baseline before debugging larger multi-action fixtures.

## `sources/input/libxkbcommon/test/data/keymaps/symbols-multi-actions.xkb`
- **Purpose:** Comprehensive multi-action fixture stressing action list semantics across levels, nested action groups, and mixed action kinds.
- **Important symbols/config:**
  - Custom key range (`<01>`..`<15>`), `basic_extra` types, and `basic` compat with virtual modifiers/indicators.
  - Symbol keys intentionally vary action cardinality/shape:
    - simple single action,
    - per-level distinct actions,
    - grouped actions `{ ... }`,
    - grouped `Private(...)` actions,
    - mixtures of grouped and ungrouped actions across 2-4 levels.
- **Dependencies:** Action AST parser/serializer, grouped-action encoding, private action payload parsing, type-to-level alignment.
- **Integration role:** Primary stress fixture for “multi-actions in symbols” parsing and round-tripping.
- **Risks/edge cases:** Off-by-one level/action alignment, incorrect flattening of grouped actions, loss/reordering of `Private` payload bytes, and accidental normalization that changes semantics.
- **Study notes:** When triaging failures, inspect whether regression is in parsing, canonicalization, or re-emission of grouped action syntax.

