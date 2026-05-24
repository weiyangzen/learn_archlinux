# Research: sources/desktop/gnome-shell/data/osk-layouts/in+mal.json

Source group: `group-010215-2b330afed550`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `in+mal.json` (Malayalam, locale `ml`)
- **Purpose:** Defines GNOME Shell OSK layout for Malayalam script with alphabetic (`default`/`shift`) and symbol (`opt`/`opt+shift`) planes.
- **Important symbols/config:** Uses `levels` + `rows`; includes Malayalam vowel signs/consonants, long-press alternates, and a `ZWJ` key in default row. `shift` is `latched`; symbol planes are `locked`.
- **Dependencies:** Consumed by GNOME Shell OSK layout loader; depends on shared actions/icons (`delete`, `emoji`, `languageMenu`, `hide`, `levelSwitch`, `osk-*-symbolic`).
- **Integration role:** Locale-targeted data file only; no code logic, but drives keycaps and emitted Unicode.
- **Risks:** Shift row has a key labeled `ZWJ` that appears to emit a zero-width space-like character, while default emits explicit ZWJ; potential joiner/ligature behavior inconsistency.
- **Study notes:** Compare with other Indic layouts for joiner handling and verify character normalization during input method composition.

### `ir.json` (Persian, locale `fa`)
- **Purpose:** Persian/Arabic-script OSK definition with RTL punctuation and Persian digits.
- **Important symbols/config:** Arabic letters with Persian variants (`ی`, `ک`, `گ`, `چ`, etc.); explicit ZWNJ key (`keyval: 0x100200c`); Persian punctuation (`،`, `؛`, `؟`) and numerals (`۰-۹`).
- **Dependencies:** Same GNOME OSK schema/actions/icons; relies on compositor/input stack correctly handling RTL and contextual shaping.
- **Integration role:** Primary Persian touch typing surface including diacritics and currency (`﷼`) in symbol planes.
- **Risks:** Some long-press lists contain duplicates/ordering oddities (e.g., quote lists, repeated symbols); potential UX inconsistency. Bracket alternates include mirrored ornamental forms that can confuse users.
- **Study notes:** Validate ZWNJ behavior in common Persian words and check RTL punctuation ordering in text fields.

### `is.json` (Icelandic, locale `is`)
- **Purpose:** Icelandic Latin OSK with accented vowels and Icelandic letters via alternates (`þ`, `ð`).
- **Important symbols/config:** Standard 4-level pattern; rich long-press accents on vowels; `shift` latched.
- **Dependencies:** GNOME OSK shared action/icon contract.
- **Integration role:** Icelandic locale data for mobile/touch text entry.
- **Risks:** `þ` and `ð` are alternates (not primary dedicated keys), which may slow native typing expectations.
- **Study notes:** Compare against physical Icelandic layout conventions for primary-key placement fidelity.

### `it.json` (Italian, locale `it`)
- **Purpose:** Italian OSK with accented Latin vowels and general multilingual alternates.
- **Important symbols/config:** Italian accents (`à è é ì ò ù`) appear in long-press sets; includes ordinal indicators (`ª`, `º`) on `a/o`.
- **Dependencies:** Standard GNOME OSK schema/actions.
- **Integration role:** Touch layout for Italian locale, balancing native + extended Latin input.
- **Risks:** Heavy alternate lists may increase accidental selection complexity; `y` remains primary though uncommon in native Italian.
- **Study notes:** Check whether dedicated accented key placement is preferred by Italian users vs long-press model.

### `ke.json` (Swahili, locale `sw`)
- **Purpose:** Swahili-targeted Latin OSK (file name suggests regional mapping, but locale is `sw`).
- **Important symbols/config:** Mostly QWERTY; adds alternates like `g'`, `ç`, `ñ`, and broad accented Latin sets.
- **Dependencies:** Shared GNOME OSK actions/icons.
- **Integration role:** Locale keyboard data for Swahili input with extended-character fallback.
- **Risks:** Presence of non-core Swahili alternates (`ß`, `ñ`, `ç`) may reflect generic template inheritance rather than language-specific tuning.
- **Study notes:** Confirm whether this is intended as “Kenya multilingual” vs strict Swahili keyboard.

### `kg.json` (Kirghiz, locale `ky`)
- **Purpose:** Cyrillic OSK for Kyrgyz/Kirghiz with language-specific letters.
- **Important symbols/config:** Includes Kyrgyz characters via alternates (`ү`, `ө`, `ң`) on base Cyrillic keys; 4-level standard schema.
- **Dependencies:** GNOME OSK shared framework.
- **Integration role:** Script-specific locale mapping for Kyrgyz text entry.
- **Risks:** Some language-specific letters are alternates rather than dedicated main keys, potentially reducing typing speed.
- **Study notes:** Compare with national Kyrgyz physical layout to verify primary-key priorities.

### `kh.json` (Khmer, locale `km`)
- **Purpose:** Khmer OSK with Khmer numerals, letters, and signs; no separate shift plane.
- **Important symbols/config:** `default` has 5 rows (denser than Latin templates), many Khmer-specific combining signs; symbol planes still present (`opt`, `opt+shift`).
- **Dependencies:** GNOME OSK schema + Unicode rendering/cluster handling for Khmer script.
- **Integration role:** Core Khmer touch layout including native digits and riel sign (`៛`) in symbols.
- **Risks:** One key includes an empty alternate string (`"ឥ", "", "ឦ"`), which may yield blank popup entries or parser edge behavior.
- **Study notes:** Verify combining-mark ordering and grapheme clustering in actual GTK text widgets.

### `kr.json` (Korean Hangul, locale `kr`)
- **Purpose:** Korean 2-set Hangul-style OSK mapping through Latin keyvals with Hangul labels.
- **Important symbols/config:** Keys emit Latin (`qwerty`) but display Hangul jamo labels; shift maps to tense consonants/diphthongs (`ㅃ`, `ㅉ`, `ㄸ`, `ㄲ`, `ㅆ`, `ㅒ`, `ㅖ`).
- **Dependencies:** Strong dependency on Korean input method engine that composes Hangul from Latin key events; OSK alone does not emit Hangul codepoints here.
- **Integration role:** Visual Hangul keyboard surface integrated with IME-driven composition.
- **Risks:** Locale tag is `kr` (nonstandard for language; usually `ko`), which may affect locale matching/routing in strict systems.
- **Study notes:** Critical to test end-to-end with IBus/Hangul IME; verify behavior if IME is absent (would type Latin).

### `la.json` (Lao, locale `lo`)
- **Purpose:** Lao script OSK with native Lao digits embedded on primary keys.
- **Important symbols/config:** Default plane mixes letters, diacritics, and Lao numerals (`໐-໙`) as alternates; dedicated Lao currency (`₭`) in symbol plane.
- **Dependencies:** GNOME OSK schema; Unicode shaping/combining support for Lao.
- **Integration role:** Native Lao touch input layout with script-specific marks and punctuation.
- **Risks:** Dense combining-mark distribution can increase ordering/input errors if app-side normalization is weak.
- **Study notes:** Validate diacritic sequencing and cursor movement across combined clusters.

### `latam.json` (Spanish United States, locale `es-US`)
- **Purpose:** Spanish (US variant) Latin OSK with inverted punctuation and `ñ`.
- **Important symbols/config:** Dedicated `ñ` key; punctuation alternates include `¡` and `¿`; broad accented vowels.
- **Dependencies:** Standard GNOME OSK action/icon schema.
- **Integration role:** Regional Spanish layout optimized for touch users in US locale space.
- **Risks:** Locale/name pairing (`es-US`, “Spanish United States”) is intentional but may surprise systems expecting `es-419` for LATAM grouping.
- **Study notes:** Compare with `es`, `es-419`, and US-international behavior for punctuation ergonomics.

### `lt.json` (Lithuanian, locale `lt`)
- **Purpose:** Lithuanian OSK with Baltic diacritics and extended Central/Eastern European alternates.
- **Important symbols/config:** Includes Lithuanian letters (`ą`, `č`, `ę`, `ė`, `į`, `š`, `ų`, `ū`, `ž`) plus many extra alternates.
- **Dependencies:** GNOME OSK schema/actions.
- **Integration role:** Locale-specific Latin keyboard tuned for Lithuanian but with multilingual long-press support.
- **Risks:** Duplicate entries exist (e.g., `ū` repeated, `ń` repeated), suggesting template artifacts and potential popup clutter.
- **Study notes:** Good candidate for cleanup pass to remove duplicate alternates while preserving language coverage.

### `lv.json` (Latvian, locale `lv`)
- **Purpose:** Latvian OSK with macron/carons and Baltic extensions.
- **Important symbols/config:** Core Latvian letters (`ā`, `č`, `ē`, `ģ`, `ī`, `ķ`, `ļ`, `ņ`, `š`, `ū`, `ž`) mostly via alternates; follows standard 4-level template.
- **Dependencies:** Shared GNOME OSK schema/actions/icons.
- **Integration role:** Latvian touch keyboard data with fallback alternates for neighboring orthographies.
- **Risks:** Similar duplication/template noise as `lt` (repeated `ń` etc.); could reduce long-press clarity.
- **Study notes:** Cross-diff with `lt.json` shows near-template parity; verify intentional differences vs copy inheritance.

### `mk.json` (Macedonian, locale `mk`)
- **Purpose:** Macedonian Cyrillic OSK with locale-specific letters and accent variants.
- **Important symbols/config:** Includes letters like `љ`, `њ`, `џ`, `ѓ`, `ќ`, and alternates for grave-accented vowels (`ѐ`, `ѝ`).
- **Dependencies:** GNOME OSK shared parsing/rendering.
- **Integration role:** Native Macedonian touch input mapping for Cyrillic script users.
- **Risks:** No explicit punctuation-specific localization beyond generic popup list; may not match all Macedonian typographic conventions.
- **Study notes:** Verify that alternates for `е/и` accent forms are discoverable enough for practical use.

### `mn.json` (Mongolian Cyrillic, locale `mn`)
- **Purpose:** Mongolian (Cyrillic) OSK layout with Mongolian-specific Cyrillic letters.
- **Important symbols/config:** Contains `ө`, `ү`, and shared Cyrillic set; some keys carry alternates (`ш/щ`, `ё/е`, `в/ю`).
- **Dependencies:** GNOME OSK schema/actions; Unicode Cyrillic rendering.
- **Integration role:** Locale keyboard for Mongolian Cyrillic touch typing; symbol plane includes tugrik (`₮`).
- **Risks:** Alternate placement for `щ`, `е`, `ю` may diverge from user expectations if they expect dedicated keys.
- **Study notes:** Validate against official Mongolian keyboard standards for key frequency optimization.

### `my.json` (Malay, locale `ms`)
- **Purpose:** Malay locale OSK data, but content is plain US-like QWERTY with no Malay-specific characters.
- **Important symbols/config:** Standard Latin template; no accented alternates on alpha keys (unlike most other Latin layouts in this set).
- **Dependencies:** Same GNOME OSK schema/actions/icons.
- **Integration role:** Likely fallback/simple Malay keyboard since Malay in Latin script generally needs minimal diacritics.
- **Risks:** File name `my` can be mistaken for Myanmar language, but locale/name clearly indicate Malay (`ms`); potential maintenance confusion.
- **Study notes:** Document naming convention explicitly to avoid `my` (country code) vs `my` (language code expectation) ambiguity.

