# Research: sources/input/xkeyboard-config/symbols/fujitsu_vndr/jp

Source group: `group-022862-e066ccc2b07e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/input/xkeyboard-config/symbols/fujitsu_vndr/jp](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/symbols/fujitsu_vndr/jp)
- **Purpose:** Japanese symbols map for Fujitsu 140-key hardware, layering kana and Japanese IME-related keys onto a Fujitsu vendor base layout.
- **Important symbols/configuration:** Defines `xkb_symbols "basic"`; starts with `override "fujitsu_vndr/us"`, then uses many `augment key` entries to add kana in secondary group, plus selective `replace key` (notably `<AE10>`). Assigns Japanese editing/mode keys on `<UNK0>`..`<UNK8>` (`Massyo`, `Touroku`, `Zenkaku_Hankaku`, `Eisu_Shift`, `Mode_switch`, `Muhenkan`, `Henkan`).
- **Dependencies:** Inherits from `fujitsu_vndr/us`; depends on XKB keysyms for kana and Japanese control symbols (`kana_*`, `voicedsound`, `semivoicedsound`, `prolongedsound`), and on matching Fujitsu keycodes being present.
- **Integration role:** Acts as a locale-specific overlay on the Fujitsu US vendor layout, preserving hardware-specific base behavior while adding JP input behavior.
- **Risks:** `<UNK*>` scan-code assumptions may not hold on non-original hardware; heavy reliance on inherited base definitions means breakage if upstream `fujitsu_vndr/us` changes; mixed `augment`/`replace` usage can produce subtle group-level mismatches if inherited slots differ.
- **Study notes:** Review XKB semantics of `override` vs `augment` vs `replace` here; trace how group 1/group 2 are resolved for keys with empty first-group `[]` entries.

### [sources/input/xkeyboard-config/symbols/fujitsu_vndr/us](/home/sansha/Github/learn_archlinux/sources/input/xkeyboard-config/symbols/fujitsu_vndr/us)
- **Purpose:** US/ASCII baseline layout for Fujitsu 138-key keyboards, including extended function/editing/cursor/keypad blocks and vendor-specific modifier wiring.
- **Important symbols/configuration:** `include "us(basic)"` then remaps specific keys (`<TLDE>`, `<BKSL>`, `<AB11>`, `<RTSH>`, meta/alt keys, `Linefeed`, `Multi_key`, `Kanji`). Defines large F-key range `F1`..`F32`, editing keys (`Undo`, `Help`, `COPY/PAST/CUT` via `F33/F34/F35`), cursor cluster, keypad, and explicit `modifier_map` assignments (`Mod1`=Meta, `Mod3`=Alt_L, `Mod2`=Mode_switch, `Mod5` includes `F13/F18/F20`).
- **Dependencies:** Depends on core XKB `us(basic)` symbols and standard X11 keysyms; requires Fujitsu-specific keycodes (including several `<UNK*>`) from compatible keycode definitions.
- **Integration role:** Serves as the vendor-specific foundation that other Fujitsu layouts (like `jp`) extend/override.
- **Risks:** Unusual modifier mapping may conflict with modern desktop shortcut expectations; blank/undefined `<UNK*>` and empty `<AB11>` may cause layout gaps; legacy function-key usage (`F33+`) may have limited app/toolkit interoperability.
- **Study notes:** Validate how desktop environments interpret this nonstandard modifier scheme; compare with modern `xkeyboard-config` JP/Fujitsu variants to detect drift or deprecated keysyms.

