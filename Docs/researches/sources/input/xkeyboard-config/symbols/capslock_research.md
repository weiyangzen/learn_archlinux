# Research: sources/input/xkeyboard-config/symbols/capslock

Source group: `group-022853-2ced6314de6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/xkeyboard-config/symbols/af`
- **Purpose:** Afghanistan Arabic-script layouts for Dari (`basic`), Pashto (`ps`), Uzbek in Afghanistan (`uz`), plus OLPC variants (`ps-olpc`, `fa-olpc`, `uz-olpc`, alias `olpc`).
- **Important symbols/config:** Heavy 3rd-level use for extra letters/marks; explicit ZWJ/ZWNJ (`0x100200D`/`0x100200C`), directional marks (`0x100200E`/`0x100200F`), Afghani sign, Arabic punctuation, and language-specific letters.
- **Dependencies:** `include "nbsp(zwnj2nb3)"`, `include "level3(ralt_switch)"`, OLPC variants use `include "group(olpc)"`.
- **Integration role:** Regional script support with standard + OLPC hardware-friendly mappings.
- **Risks / study notes:** Dense Unicode-hex keysyms are hard to audit; small per-variant differences can cause regression. Verify consistency of punctuation and braces across `basic/ps/uz`.

## FILE: `sources/input/xkeyboard-config/symbols/al`
- **Purpose:** Albanian layouts: `basic`, `plisi`, and extra script-focused `veqilharxhi`.
- **Important symbols/config:** `basic` includes Albanian letters (`ccedilla`, `ediaeresis`) and dead-key rich level-3 mapping; `plisi` overlays `us` with many combining/dead symbols and utility Unicode codepoints; `veqilharxhi` maps U+1057x/U+105Bx characters.
- **Dependencies:** `include "latin(type3)"` (`basic`), `include "us"` (`plisi`/`veqilharxhi`), `include "level3(ralt_switch)"`.
- **Integration role:** Supports mainstream Albanian typing plus specialist historical script input.
- **Risks / study notes:** `veqilharxhi` requires fonts/input stack with those codepoints; custom `Uxxxx` tokens in `plisi` should be validated for parser compatibility.

## FILE: `sources/input/xkeyboard-config/symbols/altwin`
- **Purpose:** Modifier-remap options for Alt/Win/Ctrl/Meta/Hyper/Menu behavior.
- **Important symbols/config:** Variants like `meta_alt`, `alt_win`, `ctrl_win`, `ctrl_alt_win`, swaps (`swap_lalt_lwin`, `swap_alt_win`), and `prtsc_rwin`; explicit `modifier_map` rewiring.
- **Dependencies:** `include "hyper(mod3)"` in `hyper_win`.
- **Integration role:** Composable option layer used by desktop environments/XKB option selectors.
- **Risks / study notes:** High conflict potential with WM shortcuts and other option files; `hidden` variants imply internal use and should not be exposed blindly.

## FILE: `sources/input/xkeyboard-config/symbols/am`
- **Purpose:** Armenian layouts: `basic`, phonetic families, eastern/western variants, and OLPC forms.
- **Important symbols/config:** Extensive Armenian punctuation and letters, with multiple remap strategies (`phonetic`, `phonetic-alt`, `eastern`, `western`, `eastern-alt`).
- **Dependencies:** Many variants `include` others (`am(basic)`, `am(phonetic)`, `am(eastern)`), OLPC adds `group(olpc)`.
- **Integration role:** Supports both legacy/native and transliteration-oriented Armenian typing.
- **Risks / study notes:** Comments document intentional deviations and compatibility with Windows XP behavior (including preserved bug variant); this is important for regression expectations.

## FILE: `sources/input/xkeyboard-config/symbols/ancient`
- **Purpose:** Layouts for ancient scripts (`uga`, `got`, `ave`, `got-alt`) plus a `dummy` default wrapper.
- **Important symbols/config:** Direct Unicode script blocks (Gothic/Ugaritic/Avestan), with some transliteration and manuscript-friendly punctuation additions.
- **Dependencies:** Mostly self-contained; `dummy` includes `ancient(uga)`.
- **Integration role:** Niche scholarly/script-revival input support.
- **Risks / study notes:** Some keys intentionally map to Latin punctuation for usability; Avestan includes private-use codepoints (`UE100+`) that may not render consistently.

## FILE: `sources/input/xkeyboard-config/symbols/apl`
- **Purpose:** Large APL symbol suite covering unified/common maps and vendor/tool variants (`sax`, `apl2`, `aplplusII`, `aplx`, `dyalog*`).
- **Important symbols/config:** Multiple layered symbol sets (`common`, `unified`, `dyalog_base`, `dyalog_box`, `dyalog_codes`), dense APL Unicode and private-use actions, keypad overlays, level3 overlay variant.
- **Dependencies:** Extensive internal includes (`apl(...)`) plus `level3(ralt_switch)`, and specialized keypad/compose behavior.
- **Integration role:** Comprehensive APL ecosystem compatibility across historical keyboard traditions.
- **Risks / study notes:** Very high maintenance complexity; private-use codepoints and app-specific semantics (Dyalog actions) require end-to-end testing with target runtimes, not just XKB compilation.

## FILE: `sources/input/xkeyboard-config/symbols/ara`
- **Purpose:** Arabic base plus many variants (`digits`, `azerty`, `buckwalter`, `olpc`, `mac`, `mac-phonetic`, `basic_ext`, `ergoarabic`, etc.).
- **Important symbols/config:** Four-level mappings, directional/isolation marks, lam-alef forms, Arabic/Persian digit strategies, keypad digit remap (`digits_KP`), script-extension chars in `basic_ext`.
- **Dependencies:** Reuse via includes (`ara(basic)`, `ara(digits_KP)`, `kpdl(momayyezoss)`, `group(olpc)`, `sun_vndr/ara(...)`, `level3(ralt_switch)`).
- **Integration role:** Central Arabic input stack with regional, ergonomic, transliteration, and platform-specific modes.
- **Risks / study notes:** `any` placeholders and deep fourth-level overload can hide unreachable/IME-conflicting symbols; keypad behavior changes are user-visible and should be tested with NumLock states.

## FILE: `sources/input/xkeyboard-config/symbols/at`
- **Purpose:** Austria wrappers over German layouts (`basic`, `nodeadkeys`, `mac`).
- **Important symbols/config:** Simple include-based specialization with Austrian naming.
- **Dependencies:** `de(basic)`, `de(nodeadkeys)`, `de(mac)`.
- **Integration role:** Locale aliasing with minimal divergence.
- **Risks / study notes:** Changes should usually happen upstream in `de` unless Austria-specific behavior is needed.

## FILE: `sources/input/xkeyboard-config/symbols/au`
- **Purpose:** Australia default layout.
- **Important symbols/config:** `basic` is direct `us(basic)` include with localized name.
- **Dependencies:** `us(basic)`.
- **Integration role:** Country alias for English (Australia).
- **Risks / study notes:** Almost no local logic; regression surface is naming/selection only.

## FILE: `sources/input/xkeyboard-config/symbols/az`
- **Purpose:** Azerbaijani in Latin and Cyrillic variants.
- **Important symbols/config:** `latin` extends `us` with Azerbaijani letters and manat sign; `cyrillic` defines full keymap with braces/brackets on upper levels.
- **Dependencies:** `latin` includes `us` and `level3(ralt_switch)`; `cyrillic` includes `level3(ralt_switch)`.
- **Integration role:** Dual-script national input support.
- **Risks / study notes:** Ensure `numerosign` vs `numbersign` usage is intentional (`latin` uses `numerosign`); third-level bracket placement differs by variant.

## FILE: `sources/input/xkeyboard-config/symbols/ba`
- **Purpose:** Bosnian layouts mostly as Serbian-latin wrappers.
- **Important symbols/config:** Variants `basic`, `us`, `alternatequotes`, `unicode`, `unicodeus`.
- **Dependencies:** Includes `rs(latin)`, `rs(latinyz)`, `rs(latinalternatequotes)`, `rs(latinunicode)`, `rs(latinunicodeyz)`.
- **Integration role:** Naming and preset selection for Bosnian preferences.
- **Risks / study notes:** Behavior depends almost entirely on `rs` definitions; verify label/variant mapping in UI.

## FILE: `sources/input/xkeyboard-config/symbols/bd`
- **Purpose:** Bangladesh Bangla standard (`basic`) and Probhat alias (`probhat`).
- **Important symbols/config:** BSTI/BCC mapping with many Bangla codepoints across 4 levels; explicit comments about unallocated/problematic points and unsupported conjuncts.
- **Dependencies:** `probhat` includes `in(ben_probhat)`; `basic` includes `level3(ralt_switch)`.
- **Integration role:** Official national layout plus commonly used alternative.
- **Risks / study notes:** Known unallocated Unicode references are documented; tooling/rendering may vary. Conjunct limitations are an intentional XKB constraint.

## FILE: `sources/input/xkeyboard-config/symbols/be`
- **Purpose:** Belgium layouts: `basic`, `oss` family, `iso-alternate`, `nodeadkeys`, `wang`, and extras.
- **Important symbols/config:** AZERTY-centric multi-level symbol richness; `oss_frbe` patch layer customizes `fr(oss)` for Belgian behavior; legacy and hardware-specific variants.
- **Dependencies:** Includes from `latin`, `fr(...)`, `keypad(...)`, `sun_vndr/be(...)`, `level3(ralt_switch)`.
- **Integration role:** Broad compatibility across mainstream, alternative, and historical Belgian keyboard usage.
- **Risks / study notes:** Many variants share/override keys; easiest regression path is inconsistent dead-key behavior between `basic`, `oss`, and `nodeadkeys`.

## FILE: `sources/input/xkeyboard-config/symbols/bg`
- **Purpose:** Bulgarian layouts: BDS standard (`bds`), enhanced (`bekl`), phonetic variants, and hidden Latin extension.
- **Important symbols/config:** Deliberate 3rd/4th-level symbol strategy, strong comments on standards and maintainership constraints; no `level3(ralt_switch)` by design.
- **Dependencies:** Internal includes (`bg(bds)`, `bg(phonetic)`).
- **Integration role:** National-standard + popular phonetic typing with carefully curated symbol layers.
- **Risks / study notes:** Explicit note forbids alias key names for phonetic layouts; violating that can break positional guarantees across keycode alias sets.

## FILE: `sources/input/xkeyboard-config/symbols/bqn`
- **Purpose:** BQN programming symbol overlay.
- **Important symbols/config:** Direct mappings for BQN glyph set (including mathematical and double-struck chars), intended as overlay rather than standalone language layout.
- **Dependencies:** No includes in snippet; self-contained mapping.
- **Integration role:** Specialist programming input method.
- **Risks / study notes:** Several keys intentionally empty (`Y`, `N`, etc.); interoperability depends on BQN-capable fonts/rendering.

## FILE: `sources/input/xkeyboard-config/symbols/br`
- **Purpose:** Brazil Portuguese layouts: ABNT2 base, no-deadkeys, ThinkPad variants, OLPC, Russian phonetic overlay, Dvorak/Nativo families.
- **Important symbols/config:** ABNT2-specific `<AB11>` slash key, kp decimal comma (`kpdl(comma)`), extensive third-level dead-key support, multiple ergonomic/phonetic variants.
- **Dependencies:** Includes from `latin`, `us(basic)`, `level3(ralt_switch)`, `sun_vndr/br(...)`, and internal `br(...)`.
- **Integration role:** Core Brazilian keyboard support across hardware and alternative typing systems.
- **Risks / study notes:** Hardware-specific keycode differences (`RCTL`, `I219`, `AB11`) are easy to mis-handle on nonmatching keyboards.

## FILE: `sources/input/xkeyboard-config/symbols/brai`
- **Purpose:** Braille input mappings: home-row, one-handed (left/right + inverted), keypad-based hidden helpers.
- **Important symbols/config:** Dot-to-key mapping for 6/10-dot braille, alternate thumb inversion options.
- **Dependencies:** Includes internal keypad helpers (`brai(keypad)`, `brai(keypad_left)`).
- **Integration role:** Accessibility-focused braille chord input options.
- **Risks / study notes:** Similar variant names but subtle remaps; inversion variants should be explicitly tested with user muscle memory expectations.

## FILE: `sources/input/xkeyboard-config/symbols/bt`
- **Purpose:** Dzongkha (Bhutan) official/revised standard layout.
- **Important symbols/config:** Tibetan script-focused 4-level mapping with explicit consonant/vowel grouping in comments; includes punctuation and tsheg handling.
- **Dependencies:** `include "level3(ralt_switch)"`.
- **Integration role:** National script input for Bhutan.
- **Risks / study notes:** Contains noted unassigned codepoint (`U+0F48`) and several keys with `none`; ensure downstream apps tolerate these gracefully.

## FILE: `sources/input/xkeyboard-config/symbols/bw`
- **Purpose:** Tswana layout for Botswana.
- **Important symbols/config:** US base plus combining diacritic access on level3/4 (grave/tilde/circumflex/dots/breve/caron/macron).
- **Dependencies:** `include "us"`, `include "level3(ralt_switch)"`.
- **Integration role:** Latin typing with easy diacritic composition.
- **Risks / study notes:** Combining marks require proper shaping/rendering; visual feedback may appear delayed or “floating” depending on app.

## FILE: `sources/input/xkeyboard-config/symbols/by`
- **Purpose:** Belarusian layouts: standard, legacy, Latin, Russian-with-Belarusian extras, intl, phonetic.
- **Important symbols/config:** Cyrillic/Belarusian-specific letters (`ў`, `і`) and East Slavic extension symbols on higher levels.
- **Dependencies:** Strong reuse of `ru(winkeys)` and `ru(phonetic)`, plus `latin` and `level3(ralt_switch)` in several variants.
- **Integration role:** Supports both pure Belarusian and mixed Belarusian/Russian/Ukrainian workflows.
- **Risks / study notes:** Apostrophe/hard-sign placement varies across variants; this affects user muscle memory and text normalization.

## FILE: `sources/input/xkeyboard-config/symbols/ca`
- **Purpose:** Canada layouts: French Canada families, Inuktitut (`ike`), CSA (`multix`), English Canada, and extras (`kut`, `shs`).
- **Important symbols/config:** Rich multi-level francophone mappings, Dvorak/legacy variants, `multix` uses `EIGHT_LEVEL`/`EIGHT_LEVEL_SEMIALPHABETIC`, indigenous-script and language-specific additions.
- **Dependencies:** Includes `level3(ralt_switch)`, `level5(rctrl_switch)`, `nbsp(level3)`, `us(basic)`, `sun_vndr/ca(...)`, and internal `ca(...)`.
- **Integration role:** Large multi-language national bundle spanning mainstream and community-specific needs.
- **Risks / study notes:** `multix` complexity is high; key type correctness is critical. Variant overlap can introduce subtle dead-key and punctuation regressions.

## FILE: `sources/input/xkeyboard-config/symbols/caps`
- **Purpose:** Caps Lock behavior options and related digit-row lock behavior tweaks.
- **Important symbols/config:** Variants for `capslock`, `shiftlock`, `escape`, `ctrl_modifier`, `super`, `hyper`, `digits_row`, `digits_row_independent_lock`; uses explicit actions (`SetMods`, `LockMods`).
- **Dependencies:** `include "hyper(mod3)"` in `hyper`.
- **Integration role:** Option module consumed by XKB option selectors to repurpose Caps key semantics.
- **Risks / study notes:** Behavior-altering options can conflict with layout-specific assumptions (notably AZERTY digit-row comments).

## FILE: `sources/input/xkeyboard-config/symbols/capslock`
- **Purpose:** Duplicate/parallel Caps Lock option definitions (same structure/content as `caps` in provided snippet).
- **Important symbols/config:** Same variants and action-based modifier rewiring as `caps`.
- **Dependencies:** Same (`hyper(mod3)` include).
- **Integration role:** Backward compatibility/alias path for caps-related option names.
- **Risks / study notes:** Apparent duplication raises maintenance risk (divergence over time). Worth checking whether both files are intentionally kept in sync by build/system conventions.

## FILE: `sources/input/xkeyboard-config/symbols/cd`
- **Purpose:** French (DR Congo) layout with local Latin extensions and combining diacritics.
- **Important symbols/config:** `FOUR_LEVEL` mapping, explicit combining marks on number row, IPA/extended Latin letters (`ɛ`, `ɔ`, `ɨ`, `ʉ`, `ŋ`), non-breaking spaces.
- **Dependencies:** `include "level3(ralt_switch)"`.
- **Integration role:** Region-specific francophone keyboard tailored for Central African orthographies.
- **Risks / study notes:** Combining-mark-heavy workflow may be inconsistent in legacy apps; ensure font coverage for extended letters.

## FILE: `sources/input/xkeyboard-config/symbols/ch`
- **Purpose:** Switzerland layouts: German/French, nodeadkeys, legacy, and Macintosh variants.
- **Important symbols/config:** Base `ch(basic)` with language overrides (`fr`), nodeadkey simplifications, and extensive `de_mac` multi-symbol mapping.
- **Dependencies:** Includes `latin`, internal `ch(...)`, `kpdl(comma)`, `level3(ralt_switch)`, `sun_vndr/ch(...)`.
- **Integration role:** Swiss national keyboard support across language and platform preferences.
- **Risks / study notes:** `override key` usage in `fr` is clean but can hide inherited behavior; Mac variants are complex and likely need hardware-specific validation.

