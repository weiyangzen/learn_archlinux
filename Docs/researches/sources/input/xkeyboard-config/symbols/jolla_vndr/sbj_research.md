# Research: sources/input/xkeyboard-config/symbols/jolla_vndr/sbj

Source group: `group-022864-57b96bedf56f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/jolla_vndr/sbj`

### Purpose
Defines XKB symbol mappings for the Jolla `jollasbj` keyboard model, including a reusable base section and a device-specific extra key mapping. It is structured to support single-layout and multi-layout usage via `setxkbmap`.

### Important symbols/configuration
- `xkb_symbols "common"` (`default partial alphanumeric_keys`)
  - Includes:
    - `pc(pc105)` (standard PC key baseline)
    - `jolla_vndr/sbj(common-keys)` (device-specific additions)
  - Comment indicates this section is intended to be referenced only once by rules, to support multiple layout configurations cleanly.
- `xkb_symbols "common-keys"` (`partial hidden alphanumeric_keys`)
  - Contains extended keycode mapping:
    - `key <I264> { [ XF86Phone ] };`
  - Explicitly documented as required/generated from headset and always present.

### Dependencies
- Depends on upstream XKB symbol include `pc(pc105)`.
- Depends on rule-file integration that references `jolla_vndr/sbj(common)` as the entry section.
- Extended keycodes beyond X11’s 255 keycode limit require software that supports them (example given: `xkbcommon`).

### Integration role
- Acts as vendor/device-specific layer in `xkeyboard-config` for Jolla SBJ hardware.
- Supports layout/variant switching patterns shown in comments (e.g., `cz`, `cz(qwerty)`, and `us,cz` with `grp:ctrl_shift_toggle`).
- Provides stable hardware-to-symbol mapping discipline to avoid client breakage in reverse mapping scenarios.

### Risks / caveats
- Many-to-one key mappings can break higher-level input components that assume one-to-one key↔symbol mapping.
- Reverse-mapping behavior (e.g., modifier state/autorepeat handling) may affect only the first matched hardware key in naive clients.
- Extended keycode `<I264>` may not function correctly in stacks limited to legacy X11 keycode bounds.

### Study notes
- The file is mostly compositional: standard base + one vendor key.
- Key design intent is compatibility: preserve one-to-one mappings where possible for fragile clients.
- The `common` vs `common-keys` split suggests a pattern: externally referenced entrypoint plus hidden internal fragments.

