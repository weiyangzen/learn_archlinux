# Research: sources/input/xkeyboard-config/symbols/xfree68_vndr/ataritt

Source group: `group-022871-33f1a1ee4be5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `xfree68_vndr/amiga`

- **Purpose**: Defines an Amiga-oriented XKB symbol map (`default xkb_symbols "usa1"`) with US-like alphanumeric layout plus Amiga-specific modifier behavior.
- **Important symbols/configuration**:
  - Group label: `name[Group1]= "usa1"`.
  - Core key sections are explicitly mapped: function keys (`F1`-`F10`), alphanumeric block, editing cluster, keypad.
  - Amiga-specific keys:
    - `<LAMI>` → `Mode_switch` (used as a level/group switch key).
    - `<RAMI>` → `Multi_key` (Compose key behavior).
    - `<LALT>/<RALT>` carry `Alt_*` and `Meta_*`.
  - Modifier maps:
    - `Shift` = `Shift_L/Shift_R`
    - `Lock` = `Caps_Lock`
    - `Control` = `Control_L`
    - `Mod1` = `Alt_L/Alt_R`
    - `Mod2` = `Mode_switch`
    - `Mod3` = `Meta_L/Meta_R`
- **Dependencies**:
  - XKB keycode identifiers (`<AE01>`, `<LAMI>`, etc.) must exist in the active keycodes/geometry stack.
  - Uses standard X11 keysyms (`Mode_switch`, `Multi_key`, `Meta_*`, keypad symbols).
- **Integration role**:
  - Acts as a vendor/legacy hardware symbol definition under `xfree68_vndr`, likely selected by layout name for Amiga keyboard emulation or compatibility.
- **Risks / gotchas**:
  - `Mode_switch` on `Mod2` can conflict with expectations where `Mod2` is typically NumLock-related in some setups.
  - Dual assignment of `Alt` and `Meta` semantics may produce unexpected shortcut behavior in desktop/apps.
  - Legacy keys (`Help`, Compose behavior) may be inconsistently handled across modern environments.
- **Study notes**:
  - Good example of explicit full-map authoring (not many includes).
  - Shows how Compose and mode/group switching are wired via physical vendor keys.

## `xfree68_vndr/ataritt`

- **Purpose**: Provides Atari TT keyboard symbol maps:
  - Base US layout: `default xkb_symbols "us"`.
  - German variant: `xkb_symbols "de"` built by including and overriding `us`.
- **Important symbols/configuration**:
  - US map:
    - Group label `US/ASCII`.
    - Full explicit mapping for alpha, function (`F1`-`F10`), editing (`Help`, `Undo`, `Insert`, arrows, `Home/Clear`), and keypad.
    - `<ALT>` mapped to `Meta_L` (not `Alt_L`), and `Mod1` bound to `Meta_L`.
  - German map:
    - `include "xfree68_vndr/ataritt(us)"` then overrides keys for German legends and symbols.
    - Adds umlaut letters (`adiaeresis`, `odiaeresis`, `udiaeresis`, `ssharp`), Y/Z swap, and extra symbol levels on some keys (e.g., `@`, brackets, braces).
- **Dependencies**:
  - Relies on XKB include mechanism (`include ...`) and same base keycode naming conventions.
  - Depends on availability of German keysyms and multi-level symbol handling in XKB.
- **Integration role**:
  - Serves as vendor-specific keyboard definitions with locale layering (`de` reuses `us`), reducing duplication and preserving hardware behavior.
- **Risks / gotchas**:
  - `<ALT>` as `Meta_L` may break assumptions in apps expecting `Alt` modifiers.
  - German overrides add secondary symbol levels on selected keys; behavior depends on effective level-switch setup in the broader keymap.
  - Vendor-specific editing keys (`Undo`, `Help`, `Clear`) may not map to meaningful actions in all toolkits.
- **Study notes**:
  - Clear pattern of “base layout + localized override” via `include`.
  - Useful reference for how historic hardware layouts are adapted into modern XKB symbol files.

