# Research: sources/input/xkeyboard-config/symbols/hp_vndr/us

Source group: `group-022863-e40321480f0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/hp_vndr/us`

### Purpose
Defines an XKB symbol map variant `xkb_symbols "hil"` for **US/ASCII on HP non-PC (HIL) keyboards**.  
It starts from `us(basic)` and overrides keys/modifiers to match HP vendor hardware behavior.

### Important symbols and configuration
- Base include:
  - `include "us(basic)"`
- Variant name:
  - `xkb_symbols "hil"`
- Notable alphanumeric/modifier overrides:
  - `<RTSH> -> Shift_R`
  - `<LALT>/<RALT> -> Meta_L/Meta_R`
  - `<TLDE> -> grave/asciitilde`
- HP-specific function/editing keysyms:
  - `hpSystem`, `hpClearLine`, `hpInsertLine`, `hpDeleteLine`, `hpInsertChar`, `hpDeleteChar`
- Function/editing/navigation mappings:
  - Standard F1–F12, Break/Cancel/Clear, arrows/Home/PgUp/PgDn/Select, Print via `<PRSC>`
- Keypad remap:
  - Numeric keypad includes `KP_Separator`, `KP_Tab`, `KP_Enter`, arithmetic keys
- Modifier maps:
  - `Shift` => `Shift_R`
  - `Mod1` => `Meta_L`, `Meta_R`
  - `Mod2` => `Alt_L`
  - `Mod3` => `Mode_switch`

### Dependencies
- Depends on XKB base layout: `us(basic)`.
- Depends on XKB keysym definitions, including HP vendor-specific keysyms (`hp*`) and standard keysyms (`F*`, `KP_*`, navigation).
- Expects matching physical keycodes (e.g., `<SYST>`, `<CLRL>`, `<INSL>`) from compatible HP keyboard models.

### Integration role
Acts as a **vendor-specific override layer** within `xkeyboard-config`, enabling legacy HP HIL keyboard semantics while retaining US base behavior. It is selected as a symbols variant rather than a standalone full layout.

### Risks / compatibility concerns
- `Meta` on Alt-positioned keys may conflict with modern desktop/app expectations (often Alt as Mod1).
- HP-specific keysyms may be ignored by software that only handles common keysyms.
- Mapping `Shift` to only `Shift_R` can be surprising if left/right shift assumptions differ upstream.
- Works only when underlying keycode map exposes the expected HP key identifiers.

### Study notes
- Compare against `us(basic)` to isolate exact behavioral delta.
- Trace how this variant is referenced in rules files (layout/variant selection path).
- Validate modifier behavior (`Mod1/Mod2/Mod3`) in target WM/DE, since that has the highest practical impact.

