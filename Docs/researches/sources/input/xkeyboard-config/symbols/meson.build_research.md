# Research: sources/input/xkeyboard-config/symbols/meson.build

Source group: `group-022857-c2e6d7b9cbf7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/is`
- **Purpose:** Icelandic layouts: standard PC (`basic`), Apple legacy/new (`mac_legacy`, `mac`), and an Icelandic-friendly US Dvorak (`dvorak`).
- **Important symbols/config:** Heavy use of dead keys and Icelandic letters (`eth`, `thorn`, `ae`, `odiaeresis`), plus typographic quotes and math/Greek symbols on higher levels.
- **Dependencies:** `latin(type4)`, `us(dvorak)`, `eurosign(4)`, and `level3(ralt_switch)`.
- **Integration role:** Country-specific symbols module selected by XKB rules as `is(...)` variants.
- **Risks/study notes:** Mac variants use many private/rare symbols (e.g., `UF8FF` Apple logo); dead-key placement differs strongly across variants, so app/input-method behavior can diverge.

## `sources/input/xkeyboard-config/symbols/it`
- **Purpose:** Large Italian family: base, no-deadkeys, Windows/Mac, Georgian-over-Italian, OLPC, US-based, IBM 142, Friulian, Sicilian, Ladin, and Italian Dvorak.
- **Important symbols/config:** Core accented vowels on primary layers; many regional variants add language letters (`schwa`, circumflexed vowels, Georgian symbols).
- **Dependencies:** `latin(type4)`, `it(basic)` reuse pattern, `de(basic)`, `ge(basic)`, `us(basic)`, `kpdl(...)`, `eurosign(...)`, `level3(ralt_switch)`.
- **Integration role:** Demonstrates XKB composability via `include` and targeted overrides for linguistic sub-communities.
- **Risks/study notes:** Variant proliferation increases regression risk; some symbols are rare Unicode points and may depend on font coverage.

## `sources/input/xkeyboard-config/symbols/japan`
- **Purpose:** Japanese layouts for 106/109 hardware, kana mode, Mac, Dvorak, and utility options (`henkan`, `nicola_f_bs`, `hztg_escape`).
- **Important symbols/config:** IME control keys (`Zenkaku_Hankaku`, `Henkan`, `Muhenkan`, `Hiragana_Katakana`) and `PC_ALT_LEVEL2` typing for dual-function keys.
- **Dependencies:** Internal includes `jp(common)`, `jp(kana)`, `jp(OADG109A)`; Sun extras via `sun_vndr/jp(...)`.
- **Integration role:** Hardware-accurate Japan mapping plus IME mode switching support.
- **Risks/study notes:** `japan` content mirrors `jp`; repo build metadata marks `japan` as a symlinked symbol name, so edits should target canonical source.

## `sources/input/xkeyboard-config/symbols/jp`
- **Purpose:** Canonical Japanese symbol module (same functional content as `japan`).
- **Important symbols/config:** Defines shared `common` block, kana map, Dvorak remap, and option snippets for special key behavior.
- **Dependencies:** Self-referential includes (`jp(common)` etc.), Sun vendor variants.
- **Integration role:** Primary target for `jp(...)` layout selection in rules.
- **Risks/study notes:** Duplicate content with `japan` can confuse maintenance in extracted datasets; in upstream builds, aliasing/symlinks are handled separately.

## `sources/input/xkeyboard-config/symbols/ke`
- **Purpose:** Kenya-specific layouts: Swahili (`swa`) and Kikuyu (`kik`).
- **Important symbols/config:** Combines US/Latin bases with combining diacritics (`U0300` etc.) and specific language letters (`itilde`, `utilde`, `EuroSign`).
- **Dependencies:** `include "us"`, `include "latin(basic)"`, `level3(ralt_switch)`.
- **Integration role:** Lightweight overlays enabling East African orthographies without redefining full keyboard geometry.
- **Risks/study notes:** Combining-mark workflow depends on rendering stack and normalization behavior in applications.

## `sources/input/xkeyboard-config/symbols/keypad`
- **Purpose:** Central numeric keypad behavior library: legacy/OSS/future models, Wang variants, overlays, operator control keys, ATM/hex layouts.
- **Important symbols/config:** Distinct keypad key types (`KEYPAD`, `FOUR_LEVEL_MIXED_KEYPAD`, `CTRL+ALT`, `FOUR_LEVEL_X`), server-control symbols (`XF86_Ungrab`, `XF86_ClearGrab`, VMode switches).
- **Dependencies:** Extensive cross-include with `kpdl(...)` for decimal semantics and internal blocks (`core`, `ossmath`, `ossnumber`, etc.).
- **Integration role:** Shared substrate for many national layouts that only override decimal separator or keypad mode.
- **Risks/study notes:** Non-ASCII math symbols and multi-level keypad types can break legacy apps expecting ASCII keypad behavior.

## `sources/input/xkeyboard-config/symbols/kg`
- **Purpose:** Kyrgyz layouts: standard Cyrillic (`basic`) and phonetic (`phonetic`).
- **Important symbols/config:** Maps Kyrgyz-specific letters (`Cyrillic_o_bar`, `en_descender`, `u_straight`) and phonetic keycode aliases (`LatQ`, `LatW`, etc.).
- **Dependencies:** Mostly standalone symbol tables.
- **Integration role:** Supports both legacy standard placement and Latin-phonetic learning/transition workflow.
- **Risks/study notes:** `Lat*` keycode aliases are less common; portability across unusual keyboard models should be validated.

## `sources/input/xkeyboard-config/symbols/kh`
- **Purpose:** Khmer (Cambodia) Unicode layout and OLPC adaptation.
- **Important symbols/config:** Four-level mapping with many Khmer code points (`U17xx`), Khmer digits, zero-width join/non-join (`U200D/U200C`), and AltGr levels.
- **Dependencies:** `level3(ralt_switch)`, `group(olpc)` in OLPC variant.
- **Integration role:** Script-faithful layout for Khmer text entry on standard PC hardware.
- **Risks/study notes:** Complex-script shaping and ZWJ/ZWNJ behavior are critical; incorrect font/renderer setup yields unreadable output.

## `sources/input/xkeyboard-config/symbols/korean`
- **Purpose:** Korean layouts for 106-key hardware and 101/104 compatibility mode.
- **Important symbols/config:** Adds Hangul/Hanja toggle actions on dedicated keys or remapped modifiers (`RALT`, `RCTL`).
- **Dependencies:** `include "us"`, plus `kr(hw_keys)` or modifier-remap snippets; Sun extra.
- **Integration role:** Thin wrapper/alias around `kr` definitions for naming compatibility.
- **Risks/study notes:** Functional behavior depends on Hangul input stack/IME, not just keysyms.

## `sources/input/xkeyboard-config/symbols/kpdl`
- **Purpose:** Isolated policy module for keypad decimal key (`<KPDL>`) semantics across locale expectations.
- **Important symbols/config:** Variants `dot`, `comma`, `dotoss`, `commaoss`, `momayyezoss`, `kposs`, `semi` with mixed-level separator behavior.
- **Dependencies:** Referenced heavily by `keypad` and many country layouts.
- **Integration role:** Decouples decimal separator preference from whole-layout definitions.
- **Risks/study notes:** Application interpretation of `KP_Decimal`/`KP_Separator` is inconsistent; this file exists explicitly to mitigate that fragmentation.

## `sources/input/xkeyboard-config/symbols/kr`
- **Purpose:** Canonical Korean layout module (`kr106`, `kr104`) and key-remap helpers.
- **Important symbols/config:** `hw_keys` for dedicated Hangul/Hanja keys; alternative mappings for right Alt/Ctrl to Hangul/Hanja.
- **Dependencies:** `us` base, optional Sun extras.
- **Integration role:** Main Korean symbols source; other file names (e.g., `korean`) alias this behavior.
- **Risks/study notes:** Replacing `RALT`/`RCTL` may conflict with global AltGr or shortcut expectations.

## `sources/input/xkeyboard-config/symbols/kz`
- **Purpose:** Kazakh layouts: standard, mixed Russian/Kazakh modes, extended, Latin-script version, and OLPC variant.
- **Important symbols/config:** Heavy use of Cyrillic extensions (`schwa`, `u_straight_bar`, `ghe_bar`, etc.) and `FOUR_LEVEL[_ALPHABETIC]` types.
- **Dependencies:** `level3(ralt_switch)` in extended variant, `group(olpc)` for OLPC.
- **Integration role:** Supports multiple policy choices for bilingual typing order and script evolution.
- **Risks/study notes:** Variant semantics are policy-heavy (which language gets primary placement); user migration/training cost is non-trivial.

## `sources/input/xkeyboard-config/symbols/la`
- **Purpose:** Lao layouts: common Lao (`basic`) and STEA standard proposal (`stea`).
- **Important symbols/config:** Lao code points (`U0E..`) with mixed symbol/digit layers; explicit note that multi-codepoint glyph mappings are omitted due to XKB limits.
- **Dependencies:** `level3(ralt_switch)` in `stea`.
- **Integration role:** Script layout support while documenting XKB one-keysym-per-level constraint.
- **Risks/study notes:** `basic` contains duplicated `<AE01>` definition (later one wins); worth flagging for cleanup/readability.

## `sources/input/xkeyboard-config/symbols/latam`
- **Purpose:** Latin American Spanish layouts: base, no-deadkeys, dead-tilde, plus Dvorak/Colemak variants.
- **Important symbols/config:** Spanish punctuation/inversion, `ntilde`, dead keys, and rich AltGr symbol layer.
- **Dependencies:** `latin(type4)` and `level3(ralt_switch)`; Dvorak/Colemak are fully custom mapped.
- **Integration role:** Regional Spanish default used widely across Latin America.
- **Risks/study notes:** Alternative ergonomic variants are dense and easy to regress; dead-key behavior differs materially between variants.

## `sources/input/xkeyboard-config/symbols/latin`
- **Purpose:** Foundational common Latin layouts and type families (`basic`, `type2/3/4`, nodeadkeys variants, `intl`).
- **Important symbols/config:** Defines shared 4-level symbol strategy, dead keys, punctuation, and many language-specific extension glyphs.
- **Dependencies:** Referenced by many country symbol files as base (`include "latin(...)"`).
- **Integration role:** Core abstraction layer reducing duplication across Latin-script national layouts.
- **Risks/study notes:** Any change here has broad blast radius across dozens of layouts.

## `sources/input/xkeyboard-config/symbols/level2`
- **Purpose:** Single option to make `<LSGT>` act as a temporary Shift chooser (level 2).
- **Important symbols/config:** Binds `<LSGT>` to `Shift_L`, `ONE_LEVEL` type, and adds to Shift modifier map.
- **Dependencies:** None external.
- **Integration role:** Small reusable modifier behavior snippet.
- **Risks/study notes:** Reassigning `<LSGT>` can remove direct `<`/`>` typing unless another mapping provides them.

## `sources/input/xkeyboard-config/symbols/level3`
- **Purpose:** Option library for third/fourth-level access (AltGr-like behavior).
- **Important symbols/config:** Many chooser mappings (`ralt_switch`, `lalt_switch`, `menu_switch`, `caps_switch`, latch variants, isolated-digit switches), plus `caps_switch_capslock_with_ctrl` action-based logic.
- **Dependencies:** Reused pervasively by national layouts.
- **Integration role:** Central mechanism enabling extended symbols without rewriting base maps.
- **Risks/study notes:** Modifier remaps can conflict with desktop shortcuts, IME toggles, and user muscle memory.

## `sources/input/xkeyboard-config/symbols/level5`
- **Purpose:** Option library for fifth-to-eighth levels and lock semantics.
- **Important symbols/config:** Chooser variants (`rctrl/ralt/lsgt/menu/caps`), lock support via virtual `NumLock` mod and `ISO_Level5_Lock` EIGHT_LEVEL types.
- **Dependencies:** Works with matching `types/level5` and `compat/level5` expectations.
- **Integration role:** Advanced symbol layers for power-user or specialty layouts.
- **Risks/study notes:** Requires compatible type/compat setup; partial inclusion can leave unusable lock/shift behavior.

## `sources/input/xkeyboard-config/symbols/lk`
- **Purpose:** Sri Lanka layouts: Sinhala phonetic, Sinhala US transliteration, and Tamil (delegated to India mappings).
- **Important symbols/config:** Sinhala file documents XKB limitation for multi-codepoint ligatures (Repaya/Rakaransaya/Yansaya); uses ZWJ/ZWNJ helpers.
- **Dependencies:** `include "us"`, `in(tamilnet*)`, `level3(ralt_switch)`, `level3(alt_switch)`.
- **Integration role:** Mix of script-native and transliteration workflows.
- **Risks/study notes:** Complex-script composition depends on user constructing sequences manually where XKB cannot emit multi-codepoint clusters directly.

## `sources/input/xkeyboard-config/symbols/lt`
- **Purpose:** Lithuanian suite: numeric-row national, US-style, standards (`std`, `ibm`), LEKP variants, Samogitian, Ratise, and extras.
- **Important symbols/config:** Rich AltGr layers, Lithuanian diacritics, multiple policy standards, and custom punctuation/math in Ratise.
- **Dependencies:** `latin`, `kpdl(comma)` in `std`, `level3(ralt_switch)`, extras include `us(dvorak)`.
- **Integration role:** Illustrates long-term coexistence of standards + community ergonomics in one symbols file.
- **Risks/study notes:** Many niche variants increase maintenance burden; key-type consistency (`modifier_keys`, caps behavior) should be regression-tested.

## `sources/input/xkeyboard-config/symbols/lv`
- **Purpose:** Latvian base plus many ergonomic/Dvorak/Colemak and latch-key variants, including Modern Latin/Cyrillic sets.
- **Important symbols/config:** Widespread use of Latvian diacritics on third/fourth levels; several variants repurpose keys as `ISO_Level3_Latch` with `modifier_map Mod5`.
- **Dependencies:** `level3(ralt_switch)`, includes among own variants.
- **Integration role:** Major example of language support plus alternative ergonomics in XKB.
- **Risks/study notes:** Latch-based variants can surprise users/applications expecting plain punctuation keys.

## `sources/input/xkeyboard-config/symbols/lv2`
- **Purpose:** Alias-style duplicate of `level2` `<LSGT>` switch behavior.
- **Important symbols/config:** `<LSGT>` mapped to `Shift_L`.
- **Dependencies:** None.
- **Integration role:** Compatibility symbol name (build metadata treats `lv2` as symlink entry).
- **Risks/study notes:** Keep synchronized with canonical `level2` behavior to avoid drift.

## `sources/input/xkeyboard-config/symbols/lv3`
- **Purpose:** Alias-style duplicate of `level3` third-level chooser options.
- **Important symbols/config:** Same option set as `level3` (`ralt_switch`, latch variants, caps-control hybrid, etc.).
- **Dependencies:** Internal includes still reference `level3(...)`.
- **Integration role:** Compatibility naming path; meson marks `lv3` as symlinked symbol in source installs.
- **Risks/study notes:** Duplication/aliasing can hide source-of-truth during maintenance.

## `sources/input/xkeyboard-config/symbols/lv5`
- **Purpose:** Alias-style duplicate of `level5` fifth-level chooser and lock options.
- **Important symbols/config:** Same shift/lock variants and `level5(lock)` scaffolding.
- **Dependencies:** Relies conceptually on level5 types/compat support.
- **Integration role:** Backward-compatibility symbol name.
- **Risks/study notes:** Same drift risk as `lv2/lv3` if not symlinked in a given packaging context.

## `sources/input/xkeyboard-config/symbols/ma`
- **Purpose:** Morocco set: Arabic AZERTY, French AZERTY, multiple Tifinagh layouts (basic/extended/phonetic/alt), plus Tarifit Latin.
- **Important symbols/config:** Tifinagh Unicode ranges (`U2Dxx`), extensive variant layering, and `level3(ralt_switch)` for third-level access.
- **Dependencies:** `ara(azerty)`, `fr(basic)`, and internal `ma(...)` includes.
- **Integration role:** Multiscript national support (Arabic, Latin/French, Berber/Tifinagh).
- **Risks/study notes:** Font coverage is a practical dependency for Tifinagh; many variants share near-duplicate blocks.

## `sources/input/xkeyboard-config/symbols/md`
- **Purpose:** Moldova layouts: default Moldavian via Romanian include, plus Gagauz-specific layout.
- **Important symbols/config:** `gag` defines Turkic Latin letters (`ţ`, `ş`, `ö`, `ü`, `ç`, `ı`, etc.) with AltGr punctuation/currency extras.
- **Dependencies:** `include "ro"` for default; `level3(ralt_switch)` in `gag`.
- **Integration role:** Country wrapper with minority-language support.
- **Risks/study notes:** Mixed-script expectations (Romanian vs Gagauz) require clear variant naming in UI selectors.

## `sources/input/xkeyboard-config/symbols/me`
- **Purpose:** Montenegrin layouts built mostly as overrides on Serbian (`rs`) variants.
- **Important symbols/config:** Adds Montenegrin letters (`ś`, `ź`) on level3/4; provides Cyrillic/Latin and QWERTY/YZ options.
- **Dependencies:** Heavy `include "rs(...)"` reuse.
- **Integration role:** Minimal-delta national customization strategy.
- **Risks/study notes:** Uses `any` placeholders in overrides; behavior depends on inherited base symbols remaining stable.

## `sources/input/xkeyboard-config/symbols/meson.build`
- **Purpose:** Build/install control for symbol files, including symlink exclusions and optional compat symbol generation.
- **Important symbols/config:** `symlinks` list (`japan`, `korean`, `lv2`, `lv3`, `lv5`, etc.), optional `rules.generator symbols` pipeline, `install_subdir` exclusions.
- **Dependencies:** Meson, Python module `rules.generator`, compat mapping lists.
- **Integration role:** Prevents duplicate installation and materializes generated compat symbol files when enabled.
- **Risks/study notes:** Packaging behavior differs with `compat-rules` option; wrong exclusion set can install conflicting duplicates.

## `sources/input/xkeyboard-config/symbols/mk`
- **Purpose:** Macedonian Cyrillic layout and a no-deadkeys variant.
- **Important symbols/config:** Full Macedonian alphabet mapping including `Macedonia_dse/kje/gje`; `kpdl(comma)` sets keypad decimal policy.
- **Dependencies:** `kpdl(comma)`, self-include for `nodeadkeys`.
- **Integration role:** Standard national Cyrillic keyboard with minor option toggle.
- **Risks/study notes:** Dead-key change only affects `<TLDE>` in `nodeadkeys`; other behavior remains identical.

## `sources/input/xkeyboard-config/symbols/ml`
- **Purpose:** Mali-related Latin layouts: Bambara and alternative French/US-based variants tuned for local letters.
- **Important symbols/config:** Adds African letters (`ɛ/Ɛ`, `ɔ/Ɔ`, `ŋ/Ŋ`, `ɲ/Ɲ`, `ž/Ž`, `š/Š`) on higher levels.
- **Dependencies:** `fr(basic)`, `fr(oss)`, `us(mac)`, `us(intl)`.
- **Integration role:** Language overlays over familiar base keyboard families.
- **Risks/study notes:** Variant names imply different host layouts; user must pick matching physical/mental base map.

## `sources/input/xkeyboard-config/symbols/mm`
- **Purpose:** Myanmar family: Burmese, Zawgyi, Mon (multiple), Shan, Zawgyi-Shan, and Mara.
- **Important symbols/config:** Extensive Myanmar/Mon/Shan codepoint mappings; `tilde_latch` helper introduces `ISO_Level3_Latch` behavior for Zawgyi variants.
- **Dependencies:** Internal includes (`mm(tilde_latch)`), `level3(ralt_switch)`, `latin` for Mara.
- **Integration role:** Supports both Unicode-standard and legacy Zawgyi ecosystems.
- **Risks/study notes:** Zawgyi vs Unicode is a major interoperability risk; selecting wrong variant yields garbled text in many apps.

## `sources/input/xkeyboard-config/symbols/mn`
- **Purpose:** Mongolian Cyrillic layout and OLPC adaptation.
- **Important symbols/config:** Mixes Cyrillic letters with currency/math/typographic symbols on higher levels; OLPC tweaks selected keys.
- **Dependencies:** `level3(ralt_switch)`, `group(olpc)` for OLPC variant.
- **Integration role:** National script plus extended symbol entry.
- **Risks/study notes:** Nontrivial third-level symbol assignments (`X`, `L`, punctuation variants) may surprise users expecting strictly alphabetic layers.

## `sources/input/xkeyboard-config/symbols/mt`
- **Purpose:** Maltese layouts: standard, US-based standard, and two AltGr-override alternatives (US/UK bases).
- **Important symbols/config:** Core Maltese letters (`ċ ġ ħ ż`) and accented vowels on level3; extra Euro/dead-key placements.
- **Dependencies:** `latin`, `us(basic)`, `gb(basic)`, `level3(ralt_switch)`.
- **Integration role:** Offers both standards-compliant and ergonomic/incremental adoption paths.
- **Risks/study notes:** `us` variant maps both `<LSGT>` and `<BKSL>` to similar outputs, which may be intentional but should be verified for redundancy.

## `sources/input/xkeyboard-config/symbols/mv`
- **Purpose:** Dhivehi (Thaana) keyboard for Maldives.
- **Important symbols/config:** Thaana letters (`U07xx`) plus Arabic punctuation and math symbols; mostly two-level mapping.
- **Dependencies:** Standalone (no explicit includes).
- **Integration role:** Script-specific national layout for right-to-left language input.
- **Risks/study notes:** RTL handling is outside symbols file; compositor/application bidi support is essential for correct user experience.

