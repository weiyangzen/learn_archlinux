# Research: sources/input/xkeyboard-config/symbols/scrolllock

Source group: `group-022859-38e5cba407b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/ru`
- **Purpose:** Core Russian Cyrillic symbol map plus a very large family of derivatives (legacy/winkeys/typewriter/phonetic/mac/engineering/polyglot/regional language variants).
- **Important symbols/config:** `ru(common)` is the foundational JCUKEN-style mapping reused by most variants; `ru(winkeys)` is default and adjusts number-row punctuation; many variants add level3/level4 characters via `include "level3(ralt_switch)"`.
- **Dependencies:** Heavy reuse of shared symbol modules (`us`, `fr`, `sun_vndr/*`, `kpdl(comma|dot)`, `group(olpc)`, `shift(...)`, `capslock(...)`, `nbsp(...)`, `level5(...)`).
- **Integration role:** Acts as a hub file for Russian and many Cyrillic-language layouts (Tatar, Ossetian, Chuvash, Udmurt, Komi, Yakut, Kalmyk, Bashkir, Mari, Abkhaz, Church Slavonic, etc.), including specialty layouts (`rulemak`, `prxn`, `ruchey_*`, `ruintl_*`, `diktor`).
- **Risks:** Very high maintenance complexity; mixed use of named keysyms and raw Unicode codepoints (`0x0100...`, `Uxxxx`); subtle behavior differences from `key.type`/multi-level includes; easy regression risk when editing shared base (`common`, `winkeys`).
- **Study notes:** Start from `common` and `winkeys`, then trace include chains per variant; pay attention to third/fourth-level symbol intent (typography, currency, minority alphabet extensions).

## FILE: `sources/input/xkeyboard-config/symbols/rupeesign`
- **Purpose:** Small overlay adding Indian Rupee sign on key `AE04` at level 3.
- **Important symbols/config:** `xkb_symbols "4"` sets `<AE04> = [NoSymbol, NoSymbol, U20B9]`.
- **Dependencies:** Intended to be included by other layouts as an additive fragment.
- **Integration role:** Reusable patch module rather than standalone layout.
- **Risks:** No first/second-level symbols here; incorrect standalone use would yield incomplete key behavior.
- **Study notes:** Treat as a composable symbol snippet.

## FILE: `sources/input/xkeyboard-config/symbols/scrolllock`
- **Purpose:** Assigns `Scroll_Lock` to modifier `Mod3`.
- **Important symbols/config:** `modifier_map Mod3 { Scroll_Lock };` under default `mod3`.
- **Dependencies:** Relies on upstream keycode map providing `Scroll_Lock` key.
- **Integration role:** Modifier-behavior option used by rules/options.
- **Risks:** Mod3 remapping can conflict with other option sets.
- **Study notes:** Useful when auditing modifier collisions.

## FILE: `sources/input/xkeyboard-config/symbols/se`
- **Purpose:** Swedish layouts collection (basic, nodeadkeys, Dvorak/Colemak variants, Russian-phonetic-on-Swedish, Mac, sign language, etc.).
- **Important symbols/config:** `se(basic)` includes `latin(type2)` + `se(se)`; strong use of level3 symbols (Greek, typographic marks, legal marks); keypad decimal via `kpdl(comma)`.
- **Dependencies:** `latin(...)`, `fi(smi)`, `us(...)`, `sun_vndr/se(...)`, `level3(ralt_switch)`.
- **Integration role:** National base plus many ergonomic/specialized derivatives.
- **Risks:** Variant divergence (Dvorak/Colemak/svdvorak/us_dvorak) increases test surface; deadkey/no-deadkey behavior differences are easy to break.
- **Study notes:** Compare only deltas from `se(basic)` for each variant; `swl` is a distinct symbol set with extensive private/rare codepoints.

## FILE: `sources/input/xkeyboard-config/symbols/shift`
- **Purpose:** Shift/CapsLock interaction policies.
- **Important symbols/config:** Defines toggling/cancel logic (`both_capslock`, `both_capslock_cancel`, `both_shiftlock`, `breaks_caps`) via custom key types (`TWO_LEVEL`, `ALPHABETIC`).
- **Dependencies:** Internal includes across `shift(...)` variants.
- **Integration role:** Behavioral option module consumed by other layouts/options.
- **Risks:** Modifier state-machine complexity; unintended lock behavior if combined with other lock options.
- **Study notes:** Understand difference between “toggle when both shifts pressed” and “cancel when pressed alone”.

## FILE: `sources/input/xkeyboard-config/symbols/si`
- **Purpose:** Slovenian layouts built from Serbian Latin bases.
- **Important symbols/config:** `basic/us/alternatequotes` all inherit `rs(...)` and only redefine `<TLDE>` to `[cedilla, diaeresis]`.
- **Dependencies:** `rs(latin)`, `rs(latinyz)`, `rs(latinalternatequotes)`.
- **Integration role:** Thin localization wrappers.
- **Risks:** Upstream `rs` changes directly affect Slovenian behavior.
- **Study notes:** Minimal local logic; most semantics live in `rs` files.

## FILE: `sources/input/xkeyboard-config/symbols/sk`
- **Purpose:** Slovak layouts (standard compromise, accented-only group, qwerty swaps, backslash variants).
- **Important symbols/config:** `basic` is full 4-level mapping with many dead keys and symbol access; `acc` is alternate accented-only group.
- **Dependencies:** `latin`, `level3(ralt_switch)`, `sun_vndr/sk(...)`.
- **Integration role:** Main Slovak national layout and compatibility variants.
- **Risks:** Dense symbol layering and legacy compromises; easy to introduce inconsistencies between `basic`/`qwerty`/`bksl`.
- **Study notes:** `bksl` variants exist specifically for hardware lacking `<LSGT>`.

## FILE: `sources/input/xkeyboard-config/symbols/sn`
- **Purpose:** Senegal (Wolof) layout.
- **Important symbols/config:** French-like number row with many AltGr symbols; includes African/Latin special letters (`eng`, `ntilde`) and typographic symbols.
- **Dependencies:** `latin`, `level3(ralt_switch)`.
- **Integration role:** Country-specific Latin layout.
- **Risks:** Non-obvious symbol placements may surprise users migrating from FR defaults.
- **Study notes:** Verify dead-key vs direct-accent choices for text-entry workflows.

## FILE: `sources/input/xkeyboard-config/symbols/srvr_ctrl`
- **Purpose:** Server-control key actions (VT switching, debug logging) and safe-disable variant.
- **Important symbols/config:** `fkey2vt` assigns `XF86_Switch_VT_1..12` on Ctrl+Alt+Fn via `type "CTRL+ALT"`; `no_srvr_keys` strips these actions.
- **Dependencies:** `keypad(operators)` and X server action keysyms (`XF86_*`).
- **Integration role:** Security/behavior control for console switching and debug actions.
- **Risks:** Enabling server actions can conflict with desktop shortcuts or policy; disabling may remove expected VT behavior.
- **Study notes:** Distinguish action-bearing symbols from ordinary function-key symbols.

## FILE: `sources/input/xkeyboard-config/symbols/srvrkeys`
- **Purpose:** Default wrapper disabling server control keys.
- **Important symbols/config:** `default` includes `srvr_ctrl(no_srvr_keys)`.
- **Dependencies:** `srvr_ctrl`.
- **Integration role:** Safe default policy module.
- **Risks:** Systems expecting Ctrl+Alt+Fn VT switching may differ if this path is active.
- **Study notes:** This file is a policy selector, not a full layout.

## FILE: `sources/input/xkeyboard-config/symbols/sy`
- **Purpose:** Syria-related layouts: Arabic Syria default, Syriac standard/phonetic, Kurdish variants.
- **Important symbols/config:** `basic` delegates to `ara(basic)`; `syc` defines extensive Syriac + Arabic diacritics + ZWJ/ZWNJ controls (`nbsp(zwnj2)`).
- **Dependencies:** `ara`, `tr(ku|ku_f|ku_alt)`, `nbsp(zwnj2)`.
- **Integration role:** Multi-script regional package.
- **Risks:** Complex script shaping input (joiners, combining marks) is fragile across apps/fonts.
- **Study notes:** For Syriac, inspect level assignments for liturgical marks and bidi-sensitive symbols.

## FILE: `sources/input/xkeyboard-config/symbols/terminate`
- **Purpose:** Enables Ctrl+Alt+Backspace server termination action.
- **Important symbols/config:** `<BKSP>` gets 5th symbol `Terminate_Server` under `type="CTRL+ALT"`.
- **Dependencies:** X server action keysym support.
- **Integration role:** Optional administrative shortcut module.
- **Risks:** Accidental session termination if enabled broadly.
- **Study notes:** Policy-sensitive; often controlled by distro defaults/options.

## FILE: `sources/input/xkeyboard-config/symbols/tg`
- **Purpose:** Togo French-AZERTY-based layout with local-language Latin extensions and tone-mark dead keys.
- **Important symbols/config:** Extends `fr(azerty)` with many African letters (e.g., `Ʒ, Ɛ, Ɗ, Ƴ, Ʊ, Ɩ, Ɔ, Ǝ, Ɖ...`) and combining tone marks.
- **Dependencies:** `fr(azerty)`.
- **Integration role:** National/local-language support overlay.
- **Risks:** Heavy third/fourth-level reliance; user training needed for tone input.
- **Study notes:** Comments document intended linguistic inventory and key philosophy clearly.

## FILE: `sources/input/xkeyboard-config/symbols/th`
- **Purpose:** Thai layouts (Kedmanee/basic, Pattachote, TIS, OLPC, Manoonchai).
- **Important symbols/config:** `basic` and `pat` are distinct full mappings; `tis` modifies `basic` for standard specifics; `mnc` introduces modern alternate arrangement.
- **Dependencies:** `group(olpc)`, `level3(ralt_switch)` in `mnc`.
- **Integration role:** Canonical Thai input families.
- **Risks:** Multiple competing standards; small remaps can break touch-typing muscle memory.
- **Study notes:** Treat each layout as independent, not minor variants; compare Thai digit/symbol rows carefully.

## FILE: `sources/input/xkeyboard-config/symbols/tj`
- **Purpose:** Tajik layouts (`basic` official standard and `legacy` Tojiki Rusi).
- **Important symbols/config:** `basic` directly encodes Tajik-specific letters in primary levels; `legacy` keeps Russian-like base with Tajik letters on higher levels.
- **Dependencies:** `kpdl(comma)`, `level3(ralt_switch)`.
- **Integration role:** Migration path from legacy to official layout.
- **Risks:** User confusion between legacy and official placements, especially for Tajik-specific letters.
- **Study notes:** Key difference is where Tajik letters live (primary vs alternate levels).

## FILE: `sources/input/xkeyboard-config/symbols/tm`
- **Purpose:** Turkmen layouts (`basic` and Alt-Q).
- **Important symbols/config:** `basic` is US-based with Turkmen letters on main levels; `alt` keeps US primary and puts Turkmen letters on AltGr.
- **Dependencies:** `us`, `level3(ralt_switch)`.
- **Integration role:** Two adoption styles (native-first vs compatibility-first).
- **Risks:** Cross-layout switching can cause letter omission if AltGr habits differ.
- **Study notes:** Good example of same language served by different ergonomics.

## FILE: `sources/input/xkeyboard-config/symbols/tr`
- **Purpose:** Large Turkish ecosystem: Q/F/E/Alt-Q, Kurdish variants, international deadkey version, OLPC, Old Turkic, Ottoman.
- **Important symbols/config:** `tr(basic)` is central; many variants customize `i/ı` behavior via explicit `FOUR_LEVEL_*` key types; includes historical-script layouts (`otk`, `ot`, `otf`).
- **Dependencies:** `latin`, `kpdl(comma)`, `level3(ralt_switch)`, `nbsp(level3)`, `sun_vndr/tr`.
- **Integration role:** Major multilingual and historical-script hub for Turkey-region input.
- **Risks:** High complexity and script diversity; historical layouts use many uncommon Unicode points and `any/none` placeholders.
- **Study notes:** Separate modern Latin family (Q/F/E/Alt/Kurdish) from historical Old Turkic/Ottoman when validating.

## FILE: `sources/input/xkeyboard-config/symbols/trans`
- **Purpose:** International Phonetic Alphabet (IPA) multi-level layout with extensive diacritics/phonetic symbols.
- **Important symbols/config:** Uses `EIGHT_LEVEL`; dense mapping of combining marks, tone letters, extIPA symbols; includes `level3`, `level5(caps_switch)`, `shift(both_shiftlock)`, `kpdl(comma)`.
- **Dependencies:** Strong dependency on advanced level-switch modules and `shift` behavior.
- **Integration role:** Specialist linguistic input tool.
- **Risks:** Very high cognitive load; relies on known XKB level-5 lock bug workaround (commented note).
- **Study notes:** Read with a level-map mindset (1–8), not key-by-key only.

## FILE: `sources/input/xkeyboard-config/symbols/tw`
- **Purpose:** Taiwanese Latin-based layout plus indigenous and Saisiyat variants.
- **Important symbols/config:** US base with many dead keys and phonetic/extended Latin symbols; indigenous variants tweak apostrophe/length-mark placement.
- **Dependencies:** `us(basic)`, `level3(ralt_switch)`, `sun_vndr/tw`.
- **Integration role:** General Taiwanese typing + indigenous language support.
- **Risks:** Dense diacritic layer; potential app/font inconsistencies for rarer symbols.
- **Study notes:** `indigenous` and `saisiyat` are small deltas on `tw(tw)`.

## FILE: `sources/input/xkeyboard-config/symbols/typo`
- **Purpose:** Generic typographic overlay layout fragment.
- **Important symbols/config:** `base` assigns typographic/currency/math symbols mostly on level3/4 while leaving level1/2 as `NoSymbol`.
- **Dependencies:** Intended as additive include, not standalone keyboard.
- **Integration role:** Reusable punctuation/typography enhancement module.
- **Risks:** If used alone, produces unusable base typing due to many `NoSymbol`s.
- **Study notes:** Best understood as a symbol layer pack.

## FILE: `sources/input/xkeyboard-config/symbols/tz`
- **Purpose:** Swahili (Tanzania) in Arabic script keyboard.
- **Important symbols/config:** Arabic letters/digits plus Swahili-specific additions (`U06A0`, `U06A8`) and diacritic placements.
- **Dependencies:** None explicit includes; self-contained mapping.
- **Integration role:** Script-specific national layout.
- **Risks:** Limited second/third-level coverage (`none` on many keys); behavior depends on Arabic-script rendering support.
- **Study notes:** Based on Buckwalter-like transliteration logic per comment.

## FILE: `sources/input/xkeyboard-config/symbols/ua`
- **Purpose:** Ukrainian layout family: legacy, Windows, Unicode-extended default, macOS, phonetic/homophonic/typewriter, Crimean Tatar variants.
- **Important symbols/config:** Default `unicode` extends `legacy` with rich level3/4 symbols (currency, punctuation, Serbian/Belarusian letters, typographic quotes); `winkeysenhanced` adds explicit `ALPHABETIC/FOUR_LEVEL` typing for key behavior.
- **Dependencies:** `tr(...)` for Crimean Tatar variants, `level3(ralt_switch)`, `sun_vndr/ua`.
- **Integration role:** Main Ukrainian hub with interoperability variants and adjacent-language support.
- **Risks:** Multiple near-overlapping variants can diverge; special handling of apostrophe/`ґ` positions is user-sensitive.
- **Study notes:** Use `legacy` as baseline, then inspect additive changes in `unicode`, `macOS`, and enhanced Windows variant.

