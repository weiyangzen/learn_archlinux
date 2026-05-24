# Research: sources/input/libxkbcommon/test/data/extensions/with-rules-2/p2/symbols/2

Source group: `group-022759-30a9ffccdd60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/extensions/with-rules-2/p2/symbols/2`

### Purpose
Defines a minimal XKB symbols fragment for a test fixture. It sets one key mapping in a `default xkb_symbols` block, likely to validate rule/extension merging behavior in `with-rules-2` test scenarios.

### Important symbols / configuration
- `default xkb_symbols { ... };`
  - Marks this as the default symbols section in the file.
- `key <AC02> { [sacute, Sacute] };`
  - Maps physical key `<AC02>` to:
    - level 1: `sacute` (lowercase ś)
    - level 2: `Sacute` (uppercase Ś)

### Dependencies
- XKB parser/loader behavior in libxkbcommon tests.
- Keysym definitions for `sacute`/`Sacute` (from standard XKB keysym tables).
- Keycode alias `<AC02>` resolution from the active keycodes/geometry context in the composed keymap.

### Integration role
This file appears to be one layer (`p2/symbols/2`) in a multi-part extension dataset. Its role is likely to contribute or override a specific key in a composed test keymap, allowing assertions about precedence/order when multiple symbol fragments are combined.

### Risks / edge cases
- If `<AC02>` is remapped elsewhere in the same test composition, this entry may be overridden depending on include order.
- Test fragility if assumptions about `<AC02>` physical position differ across keycode sets.
- Reliance on exact keysym names (`sacute`, `Sacute`) means parser/keysym-table changes could break expected outputs.

### Study notes
- This is intentionally tiny and targeted: one key, two levels, no modifiers/groups/options.
- Good candidate for tracing symbol merge precedence in test harness logs: check final resolved mapping for `<AC02>` after all includes are applied.

