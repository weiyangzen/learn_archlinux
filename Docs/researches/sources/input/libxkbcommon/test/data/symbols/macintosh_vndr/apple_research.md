# Research: sources/input/libxkbcommon/test/data/symbols/macintosh_vndr/apple

Source group: `group-022790-8297211eed7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/libxkbcommon/test/data/symbols/macintosh_vndr/apple`

### Purpose
Defines Apple-vendor keyboard symbol variants (desktop/laptop/aluminum) in XKB format for test data. It adapts generic PC behavior to Apple scan/code quirks.

### Important Symbols / Configuration
- `xkb_symbols "extended"`: baseline Apple modifier/key tweaks; sets keypad equals via `<KPEQ> -> KP_Equal`.
- `xkb_symbols "laptop"`:
  - Includes `macintosh_vndr/apple(extended)`.
  - Overrides `<NMLK>` to `Clear`, `<BKSP>` to `[BackSpace, Delete]`.
  - Replaces `<KPEN>` with `ISO_Level3_Shift`; maps it to `Mod5`.
  - Documents kernel/scan-code limitations for `<MENU>`/`KP_Enter`.
- `xkb_symbols "laptop_bad_switch"`: compatibility alias including `laptop`.
- `xkb_symbols "alukbd"`:
  - Includes `pc` base.
  - Adds `F13..F19`, sets `<NMLK>` to `Clear`, `<CAPS>` forced to `Caps_Lock`.
  - Rebinds `FK01..FK12` as 4-level keys with multimedia on level 2 and `XF86_Switch_VT_n` on level 4.
- `xkb_symbols "alupckeys"`:
  - Makes `F13/F14/F15` PC-like (`Print/Sys_Req`, `Scroll_Lock`, `Pause/Break`).
  - Restores `<NMLK>` as `Num_Lock`.

### Dependencies
- Includes `pc` and `macintosh_vndr/apple(extended)`.
- Uses XKB key types: `FOUR_LEVEL_X`, `PC_ALT_LEVEL2`, `PC_CONTROL_LEVEL2`.
- Uses XF86 keysyms (`XF86Audio*`, `XF86KbdBrightness*`, `XF86_Switch_VT_*`).

### Integration Role
Acts as fixture data for libxkbcommon symbol parsing/merging behavior, especially `include`, `replace`, `override`, and modifier mapping semantics for Apple-specific layouts.

### Risks / Edge Cases
- Comments note unresolved kernel/keycode behavior (`Menu`, `F13..F15`, Help/Insert ambiguity).
- Heavy reliance on hardware/driver behavior; some mappings may be non-functional on specific kernels/devices.
- `replace`/`override` ordering can change effective behavior if composed with other symbol maps.

### Study Notes
- Good reference for XKB composition patterns: base include + targeted overrides.
- Demonstrates practical use of level-3 shift (`Mod5`) to expose alternate functions when Fn behavior is constrained.
- Useful for understanding how vendor layouts emulate PC expectations while keeping Apple semantics.

---

## FILE: `sources/input/libxkbcommon/test/data/symbols/macintosh_vndr/us`

### Purpose
Defines US Macintosh symbol layout variants, including a default “extended” map and a hidden legacy/compatibility map (`oldmac`).

### Important Symbols / Configuration
- `xkb_symbols "extended"` (default):
  - Full US alphanumeric/punctuation mapping.
  - Includes `eurosign(e)` and `keypad(x11)`.
  - Sets `<KPEQ>` to keypad `equal`.
  - `name[Group1]= "USA"`.
- `xkb_symbols "oldmac"` (hidden):
  - Includes `macintosh_vndr/us(extended)`.
  - Adds explicit function/editing/modifier key mappings (`F1..F15`, arrows, insert/home/end, etc.).
  - Defines modifier maps:
    - `Shift`, `Lock`, `Control`, `Mod2` (NumLock).
    - `Mod5` via fake `<LVL3>`/`<MDSW>`.
    - `Mod1` for Alt/Meta; `Mod4` for Super/Hyper.
  - Uses synthetic keys (`<ALT>`, `<META>`, `<SUPR>`, `<HYPR>`) for virtual-to-real modifier mapping.

### Dependencies
- Includes `eurosign(e)`, `keypad(x11)`, and self-include of `extended` in `oldmac`.
- Relies on standard XKB symbols/keycodes and modifier mapping infrastructure.

### Integration Role
Provides canonical US Apple symbol fixture plus a richer legacy map for testing hidden variants, includes, explicit key sections, and virtual modifier mapping behavior in libxkbcommon.

### Risks / Edge Cases
- `oldmac` is hidden/legacy, so behavior may be compatibility-focused rather than modern defaults.
- Synthetic modifier keys can interact unexpectedly with external layout composition if reused incorrectly.
- Duplicate/overlapping Mod1 assignments (Alt + Meta) can be surprising in downstream keybinding expectations.

### Study Notes
- Useful baseline for understanding plain symbol tables before vendor-specific overrides.
- `oldmac` is a compact example of end-to-end XKB map structure: symbols, sections, modifier maps, and fake keys for virtual modifiers.
- Good comparison target against `apple` file to study how vendor quirks are layered atop a US base.

