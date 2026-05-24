# Research: sources/input/xkeyboard-config/symbols/esperanto

Source group: `group-022854-72619ca2c836`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/xkeyboard-config/symbols/cm`
- **Purpose:** Cameroon-focused layouts for multilingual typing, covering French/English bases, Cameroon multilingual AZERTY/QWERTY/Dvorak, and a dedicated Mmuock layout.
- **Important symbols/configuration:** Defines `basic`, `french`, `azerty`, `qwerty`, `dvorak`, `mmuock`; introduces custom latch-based “Cameroon key” behaviors via `semicolon_switch`, `exclamation_switch`, `semicolon_switch_dvorak`, and `solidus_switch` using `ISO_Level3_Latch`.
- **Dependencies:** Reuses `us(basic)`, `fr(basic)`, `level3(ralt_switch)`, plus internal `cm(...)` switch components.
- **Integration role:** Acts as a high-coverage African language input source with orthography-specific combining marks and extended Latin letters.
- **Risks:** Heavy use of combining diacritics can render inconsistently across apps/fonts; latch behavior depends on key release timing (noted in comments elsewhere); maintenance burden is high due to many explicit key overrides.
- **Study notes:** Compare `azerty`/`qwerty` mappings for symbol placement strategy; Mmuock section is a specialized ergonomic redesign, not just a variant tweak.

## `sources/input/xkeyboard-config/symbols/cn`
- **Purpose:** China-related layouts: default Chinese alias, Tibetan standards, Uyghur, Pinyin dead-key helper, and multiple traditional Mongolian script variants.
- **Important symbols/configuration:** Key variants include `basic`, `tib`, `tib_asciinum`, `ug`, `altgr-pinyin`, `mon_trad`, `mon_trad_todo`, `mon_trad_xibe`, `mon_trad_manchu`, `mon_trad_galik`, `mon_todo_galik`, `mon_manchu_galik`; Tibetan uses `ISO_Level3_Latch` as a prefix mechanism; Mongolian sections map many Unicode script codepoints and shaping controls (ZWJ/ZWNJ/FVS).
- **Dependencies:** Mostly `include "us(basic)"`; Pinyin adds `level3(ralt_switch)`.
- **Integration role:** Consolidates many script-specific standards and practical variants (notably Tibetan ASCII-numeral compromise and PRC standard-based Mongolian sets).
- **Risks:** Complex script behavior relies on font shaping and app Unicode support; many `VoidSymbol` entries indicate intentionally sparse/partial mappings; very high chance of regressions if refactored mechanically.
- **Study notes:** Treat this file as multiple independent layout families; Tibetan and Mongolian sections are standards-driven and should be validated with script-aware rendering tests.

## `sources/input/xkeyboard-config/symbols/compose`
- **Purpose:** Compose-key option components that remap common physical keys to `Multi_key`.
- **Important symbols/configuration:** Variants like `ralt`, `lwin`, `rwin`, `menu`, `rctrl`, `lctrl`, `caps`, `102`, `ins`, `paus`, `prsc`, `sclk`, plus `*-altgr` forms using `FOUR_LEVEL` to preserve native key on low levels and Compose on higher levels.
- **Dependencies:** No external includes; standalone partial modifier definitions.
- **Integration role:** Reusable options layer for XKB rules (`setxkbmap -option compose:*`-style consumers).
- **Risks:** Modifier semantics can conflict with desktop shortcuts if users remap control/super/menu keys to Compose.
- **Study notes:** `ins` is special: plain Insert becomes Compose while Shift+Insert remains Insert.

## `sources/input/xkeyboard-config/symbols/ctrl`
- **Purpose:** Ctrl/Caps/Alt/Win remapping options.
- **Important symbols/configuration:** Includes `nocaps`, `swapcaps`, `lctrl_meta`, `hyper_capscontrol`, `grouptoggle_capscontrol`, `ac_ctrl`, `aa_ctrl`, `rctrl_ralt`, `menu_rctrl`, `ralt_rctrl`, and multiple swap variants.
- **Dependencies:** Some options include other components (`ctrl(swapcaps)`, `group(lctrl_toggle)`, `hyper(mod3)`).
- **Integration role:** Modifier-behavior customization for ergonomics and workflow compatibility across environments.
- **Risks:** Can break expected shortcuts and lock behavior; options requiring geometry/keycode aliases (`AC00`/`AA00`) may fail on models lacking those aliases.
- **Study notes:** Watch `replace key` vs `key` semantics and matching `modifier_map` updates to avoid orphaned modifiers.

## `sources/input/xkeyboard-config/symbols/cz`
- **Purpose:** Czech layout family, spanning standard, Windows, Mac, programmer/coder, UCW accented extensions, and phonetic Russian overlays.
- **Important symbols/configuration:** Core variants `basic`, `qwerty`, `winkeys`, `qwerty-mac`, `prog`, `coder`, plus accent-only group `ucw` and layout-specific UCW adaptors (`colemak-ucw`, `dvorak-ucw`), and `rus`.
- **Dependencies:** Frequent includes of `latin`, `cz(...)` chain variants, `us(...)`, `level3(ralt_switch)`, optional vendor include `sun_vndr/cz(sun_type6)`.
- **Integration role:** One of the richer national layout collections, balancing standards, hardware labeling reality, and programming ergonomics.
- **Risks:** Variant chaining is deep; subtle differences (e.g., Windows vs compromise vs Mac) are easy to regress; hidden `typo` overlay changes upper levels non-obviously.
- **Study notes:** `prog_typo` is compositional (`cz(prog)` + `cz(typo)`), good example of layering in XKB.

## `sources/input/xkeyboard-config/symbols/de`
- **Purpose:** Very large German family: standard, deadkey flavors, modern DIN E1/E2, legacy T3, Neo ecosystem, language overlays, phonetic Russian, and more.
- **Important symbols/configuration:** Major branches include `basic`, deadkey variants (`deadtilde`, `nodeadkeys`, etc.), `e1`/`e2`, `neo_base` + derived (`neo`, `adnw`, `koy`, `bone`, `noted`, `neo_qwertz/qwerty`), Mac variants, and overlays (`ro`, `pl`, `tr`, `ru*`, `us`).
- **Dependencies:** Extensive reuse of `latin(type4)`, `kpdl(comma)`, `level3/level5/shift` option components, plus rule-style compositional includes.
- **Integration role:** Central showcase of advanced XKB layering and high-level symbol planes (up to eight levels).
- **Risks:** High complexity and many custom key types (`EIGHT_LEVEL*`) increase breakage risk; behavior strongly depends on modifier-latch/lock interactions and toolkit support.
- **Study notes:** Read `neo_base` first, then derived variants; E1/E2 are standards-oriented while Neo-family is workflow/ergonomics-oriented.

## `sources/input/xkeyboard-config/symbols/dk`
- **Purpose:** Danish layouts with standard, no-dead-keys, Windows, Mac, and Dvorak options.
- **Important symbols/configuration:** `basic`, `nodeadkeys`, `winkeys`, `mac`, `mac_nodeadkeys`, `dvorak`; defines Danish letters and deadkey behavior on type2 Latin base.
- **Dependencies:** Uses `latin(type2)`, `kpdl(comma|dot)`, `eurosign(5)`, `level3(ralt_switch)`, and `no(dvorak)` for the Dvorak variant.
- **Integration role:** National layout with platform-specific adaptations.
- **Risks:** Dead-key toggles can surprise users migrating between variants; Dvorak variant depends on Norwegian Dvorak base.
- **Study notes:** `mac` switches keypad decimal style (`kpdl(dot)`), unlike default comma convention.

## `sources/input/xkeyboard-config/symbols/dz`
- **Purpose:** Algeria layouts: Berber in Latin/Tifinagh and Arabic (Algeria), including Kabyle dead-key variants.
- **Important symbols/configuration:** `azerty-oss` (default Berber Latin), `azerty-deadkeys`, `qwerty-gb-deadkeys`, `qwerty-us-deadkeys`, `ber` (Tifinagh), `ar` (Arabic via `ara(azerty)`).
- **Dependencies:** Reuses `fr(oss)`, `fr`, `gb(intl)`, `us(intl)`, `ara(azerty)`, and `level3(ralt_switch)`.
- **Integration role:** Multiscript regional bundle supporting both Latinized Tamazight and Tifinagh orthographies plus Arabic.
- **Risks:** Script/font support is critical for Tifinagh and special punctuation; dead-key composing paths differ by base layout and may impact portability.
- **Study notes:** `ber` is fully custom and dense; dead-key Kabyle variants intentionally piggyback common international layouts for familiarity.

## `sources/input/xkeyboard-config/symbols/ee`
- **Purpose:** Estonian layouts across native, no-dead-keys, US-based, and Dvorak-based variants.
- **Important symbols/configuration:** `basic`, `nodeadkeys`, `dvorak`, `us`; key Estonian letters (`õ`, `ä`, `ö`, `ü`) distributed differently by variant.
- **Dependencies:** `latin(type4)`, `us(basic|dvorak)`, `eurosign(e|5)`, `kpdl(comma)`, `level3(ralt_switch)`, vendor `sun_vndr/ee(sun_type6)`.
- **Integration role:** Supports both local physical keyboards and US-layout users needing Estonian characters.
- **Risks:** Duplicate `õ` placement in `us` variant across multiple keys may affect learnability; dead-key differences can break muscle memory.
- **Study notes:** `us` variant is pragmatic rather than strict physical-key fidelity.

## `sources/input/xkeyboard-config/symbols/eg`
- **Purpose:** Egypt layouts: default Arabic (Egypt) plus Coptic extra.
- **Important symbols/configuration:** `basic` includes `ara(basic)`; `cop` is a full Coptic mapping with combining diacritics on punctuation/number-row keys.
- **Dependencies:** Arabic path depends on `ara`; Coptic is mostly standalone.
- **Integration role:** Provides modern Arabic default and a specialized liturgical/historical script option.
- **Risks:** Coptic layout uses many Unicode points and combining marks; requires robust font/rendering support.
- **Study notes:** `cop` does not include a Latin base, so it is a dedicated script layer.

## `sources/input/xkeyboard-config/symbols/empty`
- **Purpose:** Placeholder “empty” layout entry.
- **Important symbols/configuration:** Minimal `basic` stanza with name `"Empty"` and no key remaps.
- **Dependencies:** None.
- **Integration role:** Likely sentinel/fallback/unregistered slot for tooling or rule plumbing.
- **Risks:** If selected accidentally, user gets near-no functional mapping changes and possible confusion.
- **Study notes:** Marked `#UNREGISTERED` in comment, signaling non-standard exposure intent.

## `sources/input/xkeyboard-config/symbols/epo`
- **Purpose:** Esperanto “Ekverto” layouts plus reusable component overlays.
- **Important symbols/configuration:** `basic`, `legacy`, and partial overlays `qwerty`, `dvorak`, `colemak` for adding Esperanto supersigned letters on level3/4.
- **Dependencies:** `basic` includes `us(basic)`; `legacy` is self-contained; uses `level3(ralt_switch)`.
- **Integration role:** Offers both modern and historical Esperanto typing models and composable accent components.
- **Risks:** Overlay components assume compatible host layouts; applying to incompatible symbol maps may yield missing placements.
- **Study notes:** Functionally mirrors `symbols/esperanto` (see duplication risk below).

## `sources/input/xkeyboard-config/symbols/es`
- **Purpose:** Spain layouts including standard, Windows/no-deadkeys, Dvorak, regional variants (Catalan/Asturian), and OLPC hardware-specific mappings.
- **Important symbols/configuration:** `basic`, `winkeys`, `nodeadkeys`, `dvorak`, `cat`, `ast`, `olpc`, `olpcm`, `deadtilde`, `olpc2`.
- **Dependencies:** `latin(type4)`, `us(basic|olpc)`, `eurosign(5)`, `level3(ralt_switch)`, vendor `sun_vndr/es(sun_type6)`.
- **Integration role:** Broad compatibility layer for mainstream Spanish plus region/hardware-special needs.
- **Risks:** OLPC variants diverge strongly from standard PC assumptions; dead-key behavior differs across variants and may confuse users.
- **Study notes:** `cat` and `ast` are minimal deltas over `es(basic)`, good examples of targeted regional overlays.

## `sources/input/xkeyboard-config/symbols/esperanto`
- **Purpose:** Esperanto layouts/components, effectively the same content as `symbols/epo`.
- **Important symbols/configuration:** Same `basic`, `legacy`, and partial `qwerty`/`dvorak`/`colemak` additions.
- **Dependencies:** Same as `epo`: `us(basic)` and `level3(ralt_switch)`.
- **Integration role:** Provides alternate file naming/entry path for Esperanto symbols.
- **Risks:** Content duplication with `epo` can drift if edits are not synchronized.
- **Study notes:** Treat `epo` and `esperanto` as twins; verify maintenance policy (symlink vs copy) in broader repo.

## `sources/input/xkeyboard-config/symbols/et`
- **Purpose:** Ethiopia layouts, with default Amharic pointing to OLPC-derived mapping.
- **Important symbols/configuration:** `basic` includes `et(olpc)`; `olpc` maps Ethiopic numerals/letters and dead-vowel keys (`dead_a/e/i/o/u`) plus `group(olpc)` include.
- **Dependencies:** Internal include `group(olpc)` and self-include chain.
- **Integration role:** Script-specific input for Amharic with pedagogical OLPC heritage.
- **Risks:** Dead-key composition model may be unfamiliar and dependent on compose behavior in toolkits.
- **Study notes:** Understand vowel dead-key workflow first; many keys produce base consonants modified by subsequent dead vowels.

## `sources/input/xkeyboard-config/symbols/eu`
- **Purpose:** EurKEY-like Western Europe-on-US layout for broad multilingual Latin-script typing.
- **Important symbols/configuration:** Single `basic` variant; packs diacritics, ligatures, punctuation, and currency symbols into level3/4 of US-like positions.
- **Dependencies:** Includes `level3(ralt_switch)` only.
- **Integration role:** Pan-European “one layout for many languages” option.
- **Risks:** High symbol density on alt layers increases discoverability burden; users may conflict with app shortcuts using AltGr-like mappings.
- **Study notes:** Commented deltas vs upstream EurKEY are intentional (e.g., dash choices, `eth` on `d`).

## `sources/input/xkeyboard-config/symbols/eurosign`
- **Purpose:** Tiny reusable partials to place `EuroSign` on common engraved keys.
- **Important symbols/configuration:** Partial variants `e`, `E`, `2`, `4`, `5` for different key/level placements.
- **Dependencies:** None; designed for inclusion by other symbol files.
- **Integration role:** Shared utility module used by many national layouts to standardize Euro key behavior.
- **Risks:** Layer collisions if included after a layout that already uses the same key/level for another symbol.
- **Study notes:** Inclusion order matters; these snippets intentionally only override one key each.

