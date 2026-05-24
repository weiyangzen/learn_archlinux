# Research: sources/input/xkeyboard-config/symbols/sgi_vndr/jp

Source group: `group-022867-4fde527422cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/sgi_vndr/jp`

### Purpose
Defines SGI vendor Japanese keyboard symbol maps for XKB:
- `jp106`: base Japan/ASCII-style mapping.
- `alternate106`: variant that reuses `jp106` and overrides a few keys.

### Important symbols and configuration
- `xkb_symbols "jp106"`:
  - Declares `name[group1]="Japan/ASCII"`.
  - Japanese IM/locale-related keys:
    - `<HZTG>` → `Zenkaku_Hankaku`
    - `<CAPS>` → `Eisu_Shift`, `Caps_Lock`
    - `<NFER>` → `Muhenkan`
    - `<XFER>` → `Kanji`
    - `<HKTG>` → `Hiragana_Katakana`
  - Number row and punctuation diverge from US in several places (e.g., `<AE10>`, `<AE12>`, `<AE13>`, `<AD11>`, `<AD12>`, `<AC10-12>`, `<AB11>`).
  - Comments indicate many alphanumeric keys are intentionally identical to US/ASCII.
- `xkb_symbols "alternate106"`:
  - `include "sgi_vndr/jp(jp106)"` imports base map.
  - Overrides:
    - `<AE10>` second level to `macron`
    - `<AE12>` second level to `asciitilde`
    - `<AE13>` first level to `backslash`
    - `<AB11>` both levels to `underscore`

### Dependencies
- Direct XKB dependency on symbol include resolution:
  - `include "sgi_vndr/jp(jp106)"`.
- Implicit dependency on standard XKB keycode names (`<AE10>`, `<NFER>`, etc.) and keysym names (`Kanji`, `Muhenkan`, etc.).
- Relies on default behavior for keys not explicitly remapped (as noted by comments).

### Integration role
- Vendor-specific layout fragment under `sgi_vndr`.
- Provides selectable Japanese mappings within the broader `xkeyboard-config` symbol ecosystem.
- `alternate106` serves as a small compatibility/user-preference variant built atop `jp106`.

### Risks / gotchas
- IM-related keysyms (`Eisu_Shift`, `Kanji`, `Muhenkan`) may behave differently across desktop stacks/input method frameworks.
- `alternate106`’s forced `underscore` on both levels of `<AB11>` removes a distinct shifted symbol on that key.
- Changing first/second-level symbols on punctuation keys can conflict with user expectations from other JP106 definitions.

### Study notes
- This file is a clear example of XKB layering: define a base symbol map, then derive variants via `include` + targeted overrides.
- Comments are semantically important: they document intentional inheritance from US/ASCII for unlisted keys.
- Useful comparison target for future research: other JP layouts in `xkeyboard-config` to see how IM keys and punctuation conventions differ.

