# Research: sources/input/xkeyboard-config/symbols/sony_vndr/us

Source group: `group-022869-1fe3f3bbdd2f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/sony_vndr/us`

- **Purpose**: Defines a US/ASCII XKB symbol variant `nwp5461` for a Sony vendor keyboard, starting from `us(basic)` and overriding specific keys to match this hardware.
- **Important symbols/configuration**:
- `xkb_symbols "nwp5461"` is the variant entry point.
- `include "us(basic)"` imports standard US mappings as baseline.
- Overrides:
- `<LALT>` → `[ Alt_L, Meta_L ]` (adds `Meta_L` as level-2 symbol on left Alt).
- `<RTSH>` forced to `[ Shift_R ]`.
- `<AB11>` set to `[ NoSymbol ]` (disables/unmaps that physical key slot).
- Function/editing/navigation mappings explicitly assign F1–F12, `Help`, `Cancel`, `Select`, `Execute`, `Delete`, arrows, paging, insert, clear.
- Keypad section maps arithmetic, digits, enter, decimal, separator, and keypad tab.
- Modifier bindings:
- `modifier_map Shift { Shift_R };`
- `modifier_map Mod3 { Alt_L };`
- **Dependencies**:
- Depends on core XKB symbols/keysyms and the `us(basic)` symbol definition.
- Relies on XKB keycode names (`<FK01>`, `<KPMU>`, etc.) provided by the active keycodes setup (typically evdev/xfree86 stacks).
- **Integration role**:
- Acts as a hardware-specific overlay under Sony vendor symbols, allowing system keyboard rules to select `sony_vndr/us(nwp5461)` and get correct key behavior without redefining full US layout.
- **Risks / quirks**:
- Mapping `Alt_L` into `Mod3` can conflict with environments/apps expecting Alt only in `Mod1` semantics.
- Legacy keysyms (`Help`, `Cancel`, `Select`, `Execute`) may be ignored or inconsistently handled in modern DE/toolkits.
- `<AB11>` as `NoSymbol` intentionally drops a key; if that key exists physically on related models, behavior may appear broken.
- **Study notes**:
- Verify where this variant is referenced in `rules/` files to confirm user-facing model/layout names.
- Check whether additional compatibility maps or options remap `Mod3`, which could change shortcut behavior.
- Compare with nearby `sony_vndr` variants to understand whether this is model-specific or a historical compatibility profile.

