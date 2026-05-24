# Research: sources/input/xkeyboard-config/symbols/hyper

Source group: `group-022855-da5f64c9b342`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/fi`
- **Purpose:** Defines Finnish keyboard families: official SFS 5966 (`kotoistus`), Windows variant, classic/deadkey and nodeadkey variants, Sami/Mac mappings, and extras (`das`, `fidvorak`, `sun_type6`).
- **Important symbols/config:** Heavy 4-level mappings; explicit dead-key strategy; `U202F` on space 4th level; `kotoistus` adds non-LSGT fallbacks for `<`, `>`, `|`; `nodeadkeys` replaces dead_* with spacing chars.
- **Dependencies:** `kpdl(comma)`, `level3(ralt_switch)`, `eurosign(5)`, `no(smi)`, `se(mac)`, `sun_vndr/fi(sun_type6)`, self-includes (`fi(fi)`, `fi(kotoistus)`).
- **Integration role:** Regional base for FI locales and multiple user preference paths (standards-compliant vs legacy vs ergonomic/alternative).
- **Risks:** Dead-key behavior varies significantly across variants; LSGT-dependent ergonomics may differ on 101/ANSI boards; many specialty symbols can expose app/font/input-method inconsistencies.
- **Study notes:** Compare `kotoistus` vs hidden `fi` for migration impact; validate compose/dead sequences with libX11 and toolkits.

## `sources/input/xkeyboard-config/symbols/fkeys`
- **Purpose:** Minimal addon mapping F13–F24.
- **Important symbols/config:** Single symbol block `basic_13-24`, explicit `<FK13>`..`<FK24>` keysyms.
- **Dependencies:** None.
- **Integration role:** Utility include for extended keyboards/workstations.
- **Risks:** Only useful when physical scancodes for these keys exist; otherwise inert.
- **Study notes:** Check where this include is referenced by models/options.

## `sources/input/xkeyboard-config/symbols/fo`
- **Purpose:** Faroese layout (`basic`) and no-dead-keys variant.
- **Important symbols/config:** `latin(type2)` base with Faroese letter placements (`aring/eth/ae/oslash`), dead-key accents, `nobreakspace` on space upper levels.
- **Dependencies:** `latin(type2)`, `kpdl(comma)`, `level3(ralt_switch)`, self-include for `nodeadkeys`.
- **Integration role:** Country/language-specific Nordic mapping with expected locale punctuation/diacritics.
- **Risks:** Nodeadkey remaps alter accent workflow; some 3rd/4th-level punctuation may conflict with app shortcuts.
- **Study notes:** Verify 3rd/4th-level symbol parity against expected Faroese typing conventions.

## `sources/input/xkeyboard-config/symbols/fr`
- **Purpose:** Large French layout hub: classic AZERTY, OSS/legacy Latin-9, Bépo (incl. AFNOR), Ergo‑L, Dvorak, Breton/Occitan, Mac, US-based French, AFNOR AZERTY, hardware-specific variants.
- **Important symbols/config:** Extensive use of `dead_*`, many Unicode symbols, multiple ergonomic paradigms, and specialized `type[group1]` settings (`FOUR_LEVEL*`, `EIGHT_LEVEL*`, lock variants).
- **Dependencies:** Broad include graph (`latin`, `level3`, `nbsp`, `keypad`, `eurosign`, `us`, `ge`, `sun_vndr`, etc.).
- **Integration role:** Central French ecosystem file covering mainstream, standardized, legacy, and niche workflows.
- **Risks:** Very high complexity; variant drift/regression risk is high; unusual keysyms/unicode choices can expose toolkit/font compatibility edges.
- **Study notes:** Treat as layered families (`basic`, `oss`, `latin9`, `bepo`, `afnor`, `us-*`); validate with `xkbcomp` and runtime tests for dead-key chains and group/type behavior.

## `sources/input/xkeyboard-config/symbols/gb`
- **Purpose:** UK English baseline plus intl/extended, Colemak/Colemak-DH/Dvorak variants, Mac variants, and derivative language overlays (Polish, Scottish Gaelic).
- **Important symbols/config:** UK-specific `£`, `notsign`, ISO `<LSGT>` handling; dead-key-enabled intl variants; Windows clone (`extd`) with accented letter access.
- **Dependencies:** `latin`, `level3(ralt_switch)`, `level3(enter_switch)`, `us(...)`, `sun_vndr/gb(sun_type6)`, self-includes.
- **Integration role:** Default UK anchor and adaptation base for alternative layouts on UK physical boards.
- **Risks:** ISO vs ANSI physical key differences (`<LSGT>`) can break expected chars; multiple “intl” semantics may confuse users.
- **Study notes:** Diff `basic` vs `intl` vs `extd` for dead-key policy; confirm punctuation behavior in Dvorak variants.

## `sources/input/xkeyboard-config/symbols/ge`
- **Purpose:** Georgian keyboard family (qwerty/basic, ergonomic, MESS, Russian-in-Georgia mapping, Ossetian include).
- **Important symbols/config:** Mkhedruli letter mapping with extra historical/special codepoints (`0x010010f*`, etc.), plus Latin/punctuation layers.
- **Dependencies:** `level3(ralt_switch)`, `ru(os_legacy)` for Ossetian variant, self-includes.
- **Integration role:** National script support with multiple popular local arrangements.
- **Risks:** Non-letter symbol placements differ strongly between variants; custom codepoints require full keysym support path.
- **Study notes:** Validate variant naming/expectations against user communities (QWERTY vs ergonomic vs MESS).

## `sources/input/xkeyboard-config/symbols/gh`
- **Purpose:** Ghanaian English base plus language-specific overlays (Akan, Ga, Ewe, Fula, Hausa, multilingual generic, Avatime, GILLBT).
- **Important symbols/config:** Extensive IPA/extended Latin chars (`ɛ ɔ ŋ ɖ ɣ ʋ ʊ ɩ ...`), cedi sign placement, and combining diacritic strategies in `avn`/`gillbt`.
- **Dependencies:** `us`/`gh(basic)` inheritance, `level3(ralt_switch)`.
- **Integration role:** Multi-language West African typing support on mostly US-keyboard geometry.
- **Risks:** Combining mark usability depends on font/rendering/input clients; different variants place same letters on different keys.
- **Study notes:** Test normalization behavior (precomposed vs combining) in terminals/editors.

## `sources/input/xkeyboard-config/symbols/gn`
- **Purpose:** N’Ko (AZERTY) keyboard for Guinea.
- **Important symbols/config:** Broad N’Ko block (`U07C*`, `U07D*`, `U07E*`, `U07F*`) with Arabic punctuation and some Latin symbols.
- **Dependencies:** `level3(ralt_switch)`.
- **Integration role:** Script-specific layout enabling native N’Ko text entry.
- **Risks:** Script rendering/input support varies by app/font; mixed punctuation may surprise users.
- **Study notes:** Verify bidi/rendering behavior and punctuation codepoint choices in target environments.

## `sources/input/xkeyboard-config/symbols/gr`
- **Purpose:** Greek layouts: `simple`, enriched `basic`, `polytonic`, `nodeadkeys`, Colemak-based Greek, plus Sun extra.
- **Important symbols/config:** Greek alphabet core plus extensive historical/polytonic symbols and dead accents (`dead_psili`, `dead_dasia`, `dead_iota`, etc.).
- **Dependencies:** `gr(simple)` include chain, `level3(ralt_switch)`, `kpdl(comma)`, `sun_vndr/gr(sun_type6)`.
- **Integration role:** Covers modern monotonic and scholarly polytonic usage paths.
- **Risks:** Dead-key/polytonic behavior is sensitive to toolkit compose handling; `any` placeholders in `basic` rely on inherited mappings.
- **Study notes:** Validate polytonic sequences and ensure expected fallback in apps lacking advanced compose support.

## `sources/input/xkeyboard-config/symbols/grab`
- **Purpose:** Debug-only symbol set for keyboard grab diagnostics.
- **Important symbols/config:** Single `debug` symbol includes `srvr_ctrl(grab_debug)`.
- **Dependencies:** `srvr_ctrl(grab_debug)`.
- **Integration role:** Server-control/testing helper, not an end-user language layout.
- **Risks:** Misuse could alter key behavior unexpectedly in debug contexts.
- **Study notes:** Track where this is referenced in test/debug tooling.

## `sources/input/xkeyboard-config/symbols/group`
- **Purpose:** Defines group switching/select/toggle mechanics (Alt/Shift/Ctrl/Win/Menu/Caps/Space/ScrollLock combinations).
- **Important symbols/config:** Large catalog of switch models using `Mode_switch`, `ISO_Next_Group`, `ISO_Prev_Group`, `ISO_First/Last_Group`, with specific `type[group1]` constraints.
- **Dependencies:** Internal self-includes across option blocks.
- **Integration role:** Core option library for multi-layout/group cycling behavior across desktops.
- **Risks:** Many overlapping options; wrong type or key assignment can break expected modifier semantics.
- **Study notes:** Map option names to UI-visible XKB options; verify mutually exclusive/combination behavior.

## `sources/input/xkeyboard-config/symbols/grp`
- **Purpose:** Duplicate/alias file for group switching definitions (content mirrors `group`).
- **Important symbols/config:** Same switch/toggle/select blocks and includes.
- **Dependencies:** Same as `group`.
- **Integration role:** Compatibility naming path (`grp:*` style ecosystems).
- **Risks:** Divergence risk if one file changes and the other does not.
- **Study notes:** Consider automated sync/check to prevent drift.

## `sources/input/xkeyboard-config/symbols/hr`
- **Purpose:** Croatian layouts: standard (`basic`), US-based, alternate quotes, Unicode digraph variants.
- **Important symbols/config:** `basic` inherits `rs(latin)` with Croatian-specific dead-key level swaps and quote correction; US variant overlays Croatian letters on AltGr.
- **Dependencies:** `rs(latin)`, `rs(latinalternatequotes)`, `rs(latinunicode)`, `rs(latinunicodeyz)`, `us`, `level3(ralt_switch)`.
- **Integration role:** Croatian localization with both native and US physical-keyboard workflows.
- **Risks:** Heavy inheritance from Serbian Latin definitions can obscure Croatian-specific overrides.
- **Study notes:** Audit quote and dead-key behavior against modern Croatian typographic expectations.

## `sources/input/xkeyboard-config/symbols/hu`
- **Purpose:** Hungarian layout framework: many 101/102, QWERTZ/QWERTY, comma/dot keypad, dead/nodead variants; plus extensive Old Hungarian layouts.
- **Important symbols/config:** Highly modular composition via hidden partials (`def_*`), and advanced Old Hungarian blocks (`oldhunlig`, Carpathian Highlands variants, specialized numpad, ZWJ/ZWNJ/RTL marks).
- **Dependencies:** `latin`, `kpdl(comma)`, `level3(ralt_switch)`, many self-includes.
- **Integration role:** Canonical HU matrix builder and historical-script extension.
- **Risks:** Combination matrix complexity can hide regressions; Old Hungarian requires strong font/rendering and bidi/ZWJ correctness.
- **Study notes:** Build a variant matrix for smoke tests; separately validate Old Hungarian ligature workflows and numpad semantics.

## `sources/input/xkeyboard-config/symbols/hyper`
- **Purpose:** Maps `<HYPR>` key to selectable modifier class (Mod2/Mod3/Mod4).
- **Important symbols/config:** Three small symbol blocks: `mod3` (default), `mod2`, `mod4`.
- **Dependencies:** None.
- **Integration role:** Modifier remapping utility for setups with Hyper key hardware/symbol.
- **Risks:** Modifier conflicts with WM/global shortcuts if mapped inconsistently.
- **Study notes:** Check how `<HYPR>` is produced in keycodes/compat before using these symbol maps.

## `sources/input/xkeyboard-config/symbols/id`
- **Purpose:** Indonesian layouts: Latin basic, Javanese script, Arab Melayu (phonetic + extended), and Pegon phonetic.
- **Important symbols/config:** Full non-Latin script mappings (`UA9**` Javanese; Arabic-derived Pegon/Melayu sets), with alt levels for diacritics, punctuation, and script-specific letters.
- **Dependencies:** `us(basic)` for Latin, `level3(ralt_switch)` for non-Latin phonetic variants.
- **Integration role:** Multi-script Indonesian input support across Latin, Brahmic-derived, and Arabic-derived writing systems.
- **Risks:** Script rendering/shaping support is mandatory; combining marks and uncommon letters may fail in limited fonts/apps.
- **Study notes:** Test shaping/IME behavior in HarfBuzz-based apps and confirm usability of phonetic mappings for target user groups.

