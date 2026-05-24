# Research: sources/input/xkeyboard-config/symbols/nec_vndr/jp

Source group: `group-022866-8c9f3a1bae9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/nec_vndr/jp`

### Purpose
Defines NEC PC-98 keyboard symbol mappings for XKB, with:
- `xkb_symbols "pc98"`: a mostly complete base layout (ASCII/Latin, function keys, navigation, keypad, modifiers, JP IME keys).
- `default xkb_symbols "jp"`: a kana-oriented symbol set that remaps alphanumeric rows to kana symbols.

### Important Symbols / Configuration
- Core block: `xkb_symbols "pc98"`.
- Default block: `default xkb_symbols "jp"` (selected as default symbol set in this file namespace).
- JP-specific keys in `pc98`:
- `<NFER> -> Muhenkan`
- `<XFER> -> Henkan, Kanji`
- `<ALGR> -> Mode_switch`
- Modifier bindings in `pc98`:
- `Shift -> Shift_L`
- `Lock -> Caps_Lock`
- `Control -> Control_L`
- `Mod1 -> Alt_L`
- `Mod2 -> Mode_switch`
- Notable commented-out keys:
- `<RTSH>` (Right Shift) and `<KPEN>` (Keypad Enter) are present but disabled.

### Dependencies
- XKB symbol grammar and keysym names (`kana_*`, `Henkan`, `Muhenkan`, `Mode_switch`, `KP_*`, etc.).
- Standard XKB keycode identifiers (`<AE01>`, `<AD01>`, `<AC01>`, etc.).
- Runtime behavior relies on Xorg/libxkbcommon + higher-level input method workflow for Japanese conversion keys.

### Integration Role
- Acts as a vendor-specific symbols source under `nec_vndr`, likely selected through XKB rules/model/layout configuration.
- `pc98` can serve as a base physical/logical map for NEC PC-98 keyboards.
- Default `jp` appears to be a kana remap layer/variant for character-producing keys rather than a full standalone keyboard definition.

### Risks / Edge Cases
- Applying only `default "jp"` may leave non-remapped keys dependent on external includes; it does not define full modifiers/navigation/function sections.
- `pc98` maps only left-side modifiers in `modifier_map`; missing right-side mappings may cause unexpected modifier behavior on some hardware.
- Disabled `<RTSH>` and `<KPEN>` can produce incomplete behavior if no upstream include supplies them.
- `Mode_switch` bound to `<ALGR>` and `Mod2` may conflict with expectations in environments that use `Mod2` for NumLock semantics.

### Study Notes
- Compare with other Japanese symbol files in xkeyboard-config to confirm intended include/overlay pattern for `default "jp"`.
- Trace where `nec_vndr/jp(pc98)` and `nec_vndr/jp(jp)` are referenced in rules (evdev/base) to understand real-world selection paths.
- Verify whether kana layer is expected as Group switch, Shift level, or standalone variant in downstream configs.

