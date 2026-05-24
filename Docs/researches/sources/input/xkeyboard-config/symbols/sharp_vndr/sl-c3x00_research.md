# Research: sources/input/xkeyboard-config/symbols/sharp_vndr/sl-c3x00

Source group: `group-022868-acab065bd53a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/sharp_vndr/sl-c3x00`

- **Purpose**: XKB symbol map (`xkb_symbols "basic"`) for Sharp SL-C3x00 hardware keyboard; defines physical keycode-to-keysym behavior for one alphanumeric layout group.
- **Important symbols/config**:
  - `default partial alphanumeric_keys` marks this as a partial alphanumeric section.
  - `name[Group1]= "Sharp SL-C3x00"`.
  - `<RALT>` is `ISO_Level3_Shift`; many keys provide a 3rd-level symbol (e.g., braces/brackets, punctuation, `SunCut/SunCopy/SunPaste` on `X/C/V`).
  - `<BKSP>` uses `type="CTRL+ALT"` and maps second level to `Terminate_Server`.
  - Arrow keys expose navigation alternates on level3 (`Prior/Home/Next/End`).
  - Includes `level3(ralt_switch)`.
- **Dependencies**:
  - XKB core key types/symbol names (`CTRL+ALT`, `ISO_Level3_Shift`, `Terminate_Server`, `Sun*` keysyms).
  - External include: `level3(ralt_switch)`.
- **Integration role**: Vendor-specific leaf layout under `sharp_vndr`; selected by higher-level XKB rules/model config for this device.
- **Risks**:
  - `Terminate_Server` on Backspace modifier chord can cause accidental X session termination.
  - `SunCut/SunCopy/SunPaste` may be inconsistently handled across modern desktop stacks.
  - Potential redundancy/conflict risk from both explicit `<RALT>` mapping and `level3(ralt_switch)` include.
- **Study notes**:
  - This layout is highly compact-device-oriented: heavy third-level punctuation/navigation to compensate for limited keys.
  - Provenance comments indicate import/maintenance history from BSD trees.

## `sources/input/xkeyboard-config/symbols/sharp_vndr/ws003sh`

- **Purpose**: XKB symbol layout for Sharp WS003SH compact keyboard.
- **Important symbols/config**:
  - `name[Group1]= "Sharp WS003SH"`.
  - Dense third-level punctuation on number/top rows (`grave`, braces, backslash, `at`, underscore).
  - `<TAB>` third level is `Escape`; `<BKSP>` third level is `Delete`.
  - `<RALT>` = `ISO_Level3_Shift`; include `level3(ralt_switch)`.
  - Arrow keys carry paging/home/end on level3.
- **Dependencies**:
  - Standard XKB keysyms/types and `level3(ralt_switch)`.
- **Integration role**: Device-specific vendor map for WS003SH, likely picked by matching model/rules entry.
- **Risks**:
  - Escape/Delete only on alternate levels may affect usability in terminal/editor-heavy workflows.
  - Same possible RALT/include overlap ambiguity as other files in this set.
- **Study notes**:
  - Layout is optimized for symbol density rather than direct dedicated punctuation keys.
  - Structure closely matches WS007SH (see next file), suggesting reuse/variant lineage.

## `sources/input/xkeyboard-config/symbols/sharp_vndr/ws007sh`

- **Purpose**: XKB symbol layout for Sharp WS007SH.
- **Important symbols/config**:
  - `name[Group1]= "Sharp WS007SH"`.
  - Content is effectively identical to `ws003sh` in this snippet: same third-level symbol assignments, Tab/Escape behavior, Backspace/Delete behavior, and navigation alternates.
  - `<RALT>` + `include "level3(ralt_switch)"`.
- **Dependencies**:
  - Same XKB primitives and `level3(ralt_switch)` include as WS003SH.
- **Integration role**: Separate model-specific entry, likely to allow rules-level selection by hardware name despite shared mapping.
- **Risks**:
  - Duplication increases maintenance drift risk if one file changes without the other.
- **Study notes**:
  - Good candidate for deduplication via `include`/alias pattern if project conventions allow, while preserving model-facing names.

## `sources/input/xkeyboard-config/symbols/sharp_vndr/ws011sh`

- **Purpose**: XKB symbol layout for Sharp WS011SH with Japanese input-oriented key behavior.
- **Important symbols/config**:
  - `name[Group1]= "Sharp WS011SH"`.
  - `<HZTG>` uses `THREE_LEVEL` and maps to `Zenkaku_Hankaku` plus `exclam` on level3.
  - Alphas carry many third-level symbols/digits, effectively embedding numeric access across letter rows.
  - `<AE02>` is repurposed to `[ grave, braceleft, braceright ]` (nonstandard vs typical `2` key behavior).
  - Explicit keypad keycodes `<KP0>`..`<KP9>` mapped to digits.
  - `<RALT>` and `include "level3(ralt_switch)"`.
- **Dependencies**:
  - XKB type `THREE_LEVEL`, Japanese keysym `Zenkaku_Hankaku`, and level3 include.
- **Integration role**: Locale/device-specific mapping for a compact Japanese-market keyboard, balancing Latin typing and symbol/number entry.
- **Risks**:
  - Nonstandard top-row remaps can surprise users expecting PC-like digit row semantics.
  - Duplicate digit access via KP keycodes may be inert if hardware lacks corresponding scan codes.
- **Study notes**:
  - Compared to WS003/WS007, this file is a stronger functional remap, not just punctuation tweaks.
  - Presence of `HZTG` signals IME/input-mode integration concerns.

## `sources/input/xkeyboard-config/symbols/sharp_vndr/ws020sh`

- **Purpose**: XKB symbol layout for Sharp WS020SH; closely related to WS011SH.
- **Important symbols/config**:
  - `name[Group1]= "Sharp WS020SH"`.
  - `<HZTG>` + `THREE_LEVEL` + `Zenkaku_Hankaku` pattern matches WS011SH.
  - Similar third-level symbol/digit strategy, but numeric placement differs (e.g., `AD06`=`underscore`, `AD07-AD09`=`1,2,3`).
  - No explicit `<KP0>`..`<KP9>` block (unlike WS011SH).
  - `<RALT>` plus `include "level3(ralt_switch)"`.
- **Dependencies**:
  - Same XKB primitives as WS011SH (`THREE_LEVEL`, Japanese keysym, level3 include).
- **Integration role**: Another device-tuned variant in same family; maintains shared design while adapting to WS020SH key legends/ergonomics.
- **Risks**:
  - Near-duplicate with WS011SH can drift over time; intentional differences need clear documentation.
  - User confusion risk from model-to-model symbol placement differences within same vendor line.
- **Study notes**:
  - Diffing against WS011SH is the fastest way to understand intentional hardware-specific deltas.
  - Absence of explicit KP mappings may indicate cleaner match to actual hardware matrix.

