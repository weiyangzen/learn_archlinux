# Research: sources/input/libxkbcommon/test/data/extra/symbols/capslock

Source group: `group-022773-10a56dde7303`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/extra/symbols/banana`

- **Purpose**: Minimal symbol file defining two named symbol sections (`"1"` and `"2"`) with distinct Unicode outputs.
- **Important symbols/config**:
  - `xkb_symbols "1"` and `"2"` variants.
  - `key <> { ["🍉"] };` and `key <> { ["🍍"] };` map a key to emoji keysyms.
- **Dependencies**:
  - XKB symbol parser support for UTF-8/Unicode keysyms.
  - Consumers that can select symbol variants by name (`banana(1)`, `banana(2)` style include usage).
- **Integration role**:
  - Test fixture for variant selection and non-ASCII symbol handling in `libxkbcommon` test inputs.
- **Risks / edge cases**:
  - `key <>` is intentionally minimal/unusual; behavior depends on parser tolerance in test mode.
  - Emoji rendering is not required for parsing, but can complicate human debugging in non-UTF-8 terminals.
- **Study notes**:
  - Good example that symbol values can be direct Unicode characters, not only legacy keysym names.

## FILE: `sources/input/libxkbcommon/test/data/extra/symbols/capslock`

- **Purpose**: Redefines Caps Lock key behavior in a custom symbols variant.
- **Important symbols/config**:
  - `xkb_symbols "custom"`.
  - `key <CAPS> { [ XF86Fn ] };` remaps `<CAPS>` to `XF86Fn`.
- **Dependencies**:
  - Keysym name `XF86Fn` must be recognized by the keysym tables used by `libxkbcommon`.
- **Integration role**:
  - Test fixture for remapping well-known physical key names (`<CAPS>`) to non-alphabetic function keysyms.
- **Risks / edge cases**:
  - `XF86Fn` may be platform/input-stack specific in downstream behavior; parsing success does not guarantee runtime effect everywhere.
- **Study notes**:
  - Demonstrates direct single-level key remap without modifiers or includes.

## FILE: `sources/input/libxkbcommon/test/data/extra/symbols/level3`

- **Purpose**: Defines a common Right-Alt level3 switch/lock behavior with modifier mapping include.
- **Important symbols/config**:
  - Header: `default partial modifier_keys`.
  - Variant: `xkb_symbols "ralt_switch"`.
  - `<RALT>` mapped to `[ ISO_Level3_Shift, ISO_Level3_Lock ]`.
  - `include "level3(modifier_mapping)"` pulls shared modifier-map logic.
- **Dependencies**:
  - Existing `level3` symbols file containing `modifier_mapping` section.
  - Keysyms `ISO_Level3_Shift` / `ISO_Level3_Lock`.
- **Integration role**:
  - Test fixture for include resolution and composition of local key definitions plus shared modifier mapping.
- **Risks / edge cases**:
  - If `modifier_mapping` is missing/unresolvable, behavior is incomplete even if local mapping parses.
  - As `partial`, it relies on combination with other symbol components for full layout behavior.
- **Study notes**:
  - Shows the standard XKB pattern: set key actions locally, then include canonical modifier mapping to bind mods correctly.

