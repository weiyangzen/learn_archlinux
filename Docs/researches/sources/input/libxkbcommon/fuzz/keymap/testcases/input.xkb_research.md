# Research: sources/input/libxkbcommon/fuzz/keymap/testcases/input.xkb

Source group: `group-022735-97a0ebdeb3eb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/input/libxkbcommon/fuzz/keymap/testcases/input.xkb`

**Purpose**
- Synthetic `xkb_keymap` testcase used by the libxkbcommon keymap fuzz target.
- Packs many grammar features and numeric/string edge forms into one file to stress parser, semantic validation, and action handling paths.

**Important symbols/configuration**
- `xkb_keycodes "0"`:
- `minimum=0`, `maximum=500` (wide bounds).
- `<a>=0` (boundary keycode value).
- `indicator 1="X"` and `alias<X>=<Y>` (indicator + alias resolution path).
- `xkb_types "X"`:
- Declares `virtual_modifiers NumLock`.
- Type `"X"` uses `modifiers=Shift`, `map[Shift]=Level2`, `preserve[Shift]=Shift`, and custom level names.
- `partial xkb_compat`:
- Declares `virtual_modifiers Alt`.
- Global interpret defaults: `useModMapMods=AnyLevel`, `repeat=False`, `locking=False`.
- Specific interpret rule for `ISO_Level2_Latch+Exactly(Shift)` sets multiple actions in sequence:
- `LatchMods(...)`, `MovePtr(...)`, `SwitchScreen(...)`, `Private(type=0x80,...)`.
- Indicator rule: `indicator "X" { whichModState=locked; modifiers=Lock; }`.
- `xkb_symbols`:
- Group name set; key `<Y>` includes mixed group/type/symbol assignments (`Group1/2/3`), including raw numeric-like symbol tokens (`0xff`, `U00`).
- `modifier_map Control { <a> };` links earlier keycode symbol into modifier mapping.
- `default xkb_geometry "X"`:
- Exercises many geometry objects/properties: `shape`, `solid`, `indicator`, `text`, `section`, `row`, `key`, nested keys list, and `alias<AC00>=<CAPS>`.

**Dependencies**
- Consumed by libxkbcommon fuzz harness for keymap input (path indicates `fuzz/keymap/testcases`).
- Depends on XKB grammar support across keycodes/types/compat/symbols/geometry sections and action parsers.

**Integration role**
- Serves as a corpus seed hitting cross-section interactions (shared identifiers like `"X"`, aliases, virtual modifiers, interpret/action handling, geometry parsing).
- Likely intended to trigger both normal parse paths and robustness checks for odd-but-accepted token/value combinations.

**Risks / edge cases exercised**
- Numeric edge formatting: `00`, `00.0`, `+0`, `-0`, hex-like values.
- Ambiguous/minimal identifiers (`"X"`, `"0"`, `<a>`, `<Y>`), potential alias/reference ordering issues.
- Multiple actions in one interpret block increase risk of parser/state-machine bugs.
- Mixed group/type/symbol indexing (`group1`, `Group1`, `group2`) probes case/index handling.
- Geometry nesting and repeated property reuse can expose object-lifecycle or validation bugs.

**Study notes**
- Useful as a map of grammar surface area to cover in parser tests.
- When tracing fuzz crashes, check which section is first consumed by the failing parser stage (keycodes/types/compat/symbols/geometry) since this file intentionally spans all major XKB sections.
- If reducing a crash, start by bisecting entire sections, then narrow within `interpret` actions and geometry blocks, which are especially dense here.

