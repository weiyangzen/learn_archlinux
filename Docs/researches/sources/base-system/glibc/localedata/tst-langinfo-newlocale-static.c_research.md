# Research: sources/base-system/glibc/localedata/tst-langinfo-newlocale-static.c

Source group: `group-002370-15d6d0d9f724`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/C.UTF-8.in`
- **Purpose:** Collation test input for `C.UTF-8`; maps representative code points (control, ASCII, BMP, SMP, private-use, max Unicode).
- **Key symbols/config:** `<Uxxxx>` tokens across Unicode planes, including edge values (`U+10FFFF`) and replacement char.
- **Integration/Risks/Study:** Used by collation test tools; catches ordering regressions in `C.UTF-8`. Watch for parser handling of control chars and noncharacters.

### `sources/base-system/glibc/localedata/Depend`
- **Purpose:** Subdir dependency marker.
- **Key symbols/config:** Single dependency `locale`.
- **Integration/Risks/Study:** Ensures `localedata` build/test waits for locale machinery.

### `sources/base-system/glibc/localedata/Makefile`
- **Purpose:** Main build/install/test orchestration for locale sources and charmaps.
- **Key symbols/config:** `charmaps`, `locales`, `LOCALES`, `SUPPORTED-LOCALES`, `INSTALL_UNCOMPRESSED`, `run-built-tests`; many `tests-special` and locale-generation rules.
- **Dependencies:** `../Makeconfig`, `../Rules`, `../gen-locales.mk`, `SUPPORTED`, `locale/localedef`, `iconvdata`.
- **Integration/Risks/Study:** Central integration point. Risk areas: locale list drift, static-test xfails, SHIFT_JIS ASCII-warning exceptions, install archive vs per-file behavior.

### `sources/base-system/glibc/localedata/README`
- **Purpose:** Legacy overview of localedef workflow and collation test-suite intent.
- **Key symbols/config:** Explains `localedef -i ... -f ...`, install locations, and cross-compilation test limitations.
- **Integration/Risks/Study:** Documentation is old but still explains conceptual model; some paths/process details may be historical.

### `sources/base-system/glibc/localedata/SUPPORTED`
- **Purpose:** Authoritative list of “supported and somewhat tested” locale/charmap pairs.
- **Key symbols/config:** `SUPPORTED-LOCALES=\ ...` huge list used by Makefile install targets.
- **Integration/Risks/Study:** Drives install archive/file generation scope. Risk: list changes can impact build time, archive size, and regression surface.

### `sources/base-system/glibc/localedata/am_ET.UTF-8.in`
- **Purpose:** Amharic collation test vector.
- **Key symbols/config:** Ethiopic punctuation/numerals and large syllabary sequence.
- **Integration/Risks/Study:** Validates Amharic sort ordering and Ethiopic script handling.

### `sources/base-system/glibc/localedata/az_AZ.UTF-8.in`
- **Purpose:** Azerbaijani collation test input.
- **Key symbols/config:** Azerbaijani letters/digraph ordering markers (`ə`, `ğ`, `ı`, `İ`, etc.).
- **Integration/Risks/Study:** Ensures locale-specific alphabet order (not plain Unicode code-point order).

### `sources/base-system/glibc/localedata/be_BY.UTF-8.in`
- **Purpose:** Belarusian collation sample.
- **Key symbols/config:** Stresses specific letter relations (`Е/Ё`, `І`, `й`, `ў`, etc.).
- **Integration/Risks/Study:** Small but targeted ordering checks.

### `sources/base-system/glibc/localedata/ber_DZ.UTF-8.in`
- **Purpose:** Berber (Algeria) collation input.
- **Key symbols/config:** Latin letters with diacritics and emphatic forms.
- **Integration/Risks/Study:** Validates specialized order for dialect orthography.

### `sources/base-system/glibc/localedata/ber_MA.UTF-8.in`
- **Purpose:** Berber (Morocco) collation input (Tifinagh).
- **Key symbols/config:** Tifinagh letters and multichar elements; some entries use `U+...` comments.
- **Integration/Risks/Study:** Important for script-specific collation; note minor notation inconsistencies (`U2D35` vs `U+2D35` in comments).

### `sources/base-system/glibc/localedata/bg_BG.UTF-8.in`
- **Purpose:** Bulgarian collation test set.
- **Key symbols/config:** Cyrillic ordering including `и/й` behavior.
- **Integration/Risks/Study:** Confirms Bulgarian-specific sequence nuances.

### `sources/base-system/glibc/localedata/br_FR.UTF-8.in`
- **Purpose:** Breton collation input.
- **Key symbols/config:** Digraph/trigraph handling (`ch`, `c'h` variants).
- **Integration/Risks/Study:** Tests multi-character collation elements and case combinations.

### `sources/base-system/glibc/localedata/bs_BA.UTF-8.in`
- **Purpose:** Bosnian collation regression corpus.
- **Key symbols/config:** Rich mixed-case/digraph coverage (`dž`, `lj`, `nj`, compatibility letters like `ǆ`).
- **Integration/Risks/Study:** High-value for contraction handling and case-order stability.

### `sources/base-system/glibc/localedata/bug-iconv-trans.c`
- **Purpose:** Regression test for transliteration from ISO-8859-1 to ASCII (`iconv`).
- **Key symbols/config:** Locale `de_DE.UTF-8`; expects umlaut translits (`Ä`→`AE`, `ß`→`ss`).
- **Dependencies:** `iconv`, `setlocale`, `memcmp`.
- **Integration/Risks/Study:** Detects transliteration table regressions and buffer accounting errors.

### `sources/base-system/glibc/localedata/bug-setlocale1-static.c`
- **Purpose:** Static-link variant wrapper for `bug-setlocale1`.
- **Key symbols/config:** Includes `bug-setlocale1.c`.
- **Integration/Risks/Study:** Reuses same test logic under static build path.

### `sources/base-system/glibc/localedata/bug-setlocale1.c`
- **Purpose:** BZ regression for `setlocale` consistency across categories.
- **Key symbols/config:** Checks `setlocale(LC_ALL,"")`, `LC_CTYPE`, `LC_NUMERIC`, reset to `"C"`.
- **Dependencies:** `test-skeleton.c`.
- **Integration/Risks/Study:** Guards against inconsistent composite locale string/state transitions.

### `sources/base-system/glibc/localedata/bug-usesetlocale.c`
- **Purpose:** Tests interaction of `setlocale` and thread-local `uselocale`.
- **Key symbols/config:** Uses `newlocale`, `uselocale`, `LC_GLOBAL_LOCALE`, `isalpha(0xE4)` probe.
- **Integration/Risks/Study:** Detects locale state leakage between global and per-thread contexts.

### `sources/base-system/glibc/localedata/ckb_IQ.UTF-8.in`
- **Purpose:** Central Kurdish collation input.
- **Key symbols/config:** Arabic-Indic digits + Latin + Kurdish Arabic script letters.
- **Integration/Risks/Study:** Verifies mixed-script ordering and digit handling.

### `sources/base-system/glibc/localedata/collate-test.c`
- **Purpose:** Core collation engine test helper; shuffles and re-sorts input using `strcoll`.
- **Key symbols/config:** `struct lines`, `xstrcoll`, key extraction before `: ( ;`.
- **Dependencies:** stdin datasets (`*.in`), locale environment.
- **Integration/Risks/Study:** Foundation tool for `sort-test.sh`; good for catching anti-symmetry and sort stability issues.

### `sources/base-system/glibc/localedata/crh_UA.UTF-8.in`
- **Purpose:** Crimean Tatar collation test data.
- **Key symbols/config:** Turkish-like letters (`ç`, `ğ`, `ı`, `İ`, `ñ`, `ş`, `ö`, `ü`).
- **Integration/Risks/Study:** Exercises locale contractions and dotted/dotless-I behavior.

### `sources/base-system/glibc/localedata/cs_CZ.UTF-8.in`
- **Purpose:** Czech UTF-8 collation stress corpus.
- **Key symbols/config:** Extensive accented letters, `ch` ordering, punctuation/digit lexical sort notes.
- **Integration/Risks/Study:** Broad coverage for Czech collation rules and edge interactions.

### `sources/base-system/glibc/localedata/cs_CZ.in`
- **Purpose:** Legacy/non-UTF Czech collation input.
- **Key symbols/config:** Contains many mojibake/replacement chars and punctuation blocks.
- **Integration/Risks/Study:** Useful for legacy encoding behavior; risky for readability/maintenance due to corrupted-looking glyphs.

### `sources/base-system/glibc/localedata/csb_PL.UTF-8.in`
- **Purpose:** Kashubian collation sample.
- **Key symbols/config:** Diacritic-rich letter ordering (`ą`, `ã`, `ë`, `ł`, `ń`, `ó`, etc.).
- **Integration/Risks/Study:** Locale-specific alphabet sequence regression coverage.

### `sources/base-system/glibc/localedata/cv_RU.UTF-8.in`
- **Purpose:** Chuvash collation input.
- **Key symbols/config:** Cyrillic with Chuvash letters (`ӑ`, `ӗ`, `ҫ`, `ӳ`).
- **Integration/Risks/Study:** Compact but targeted script-extension validation.

### `sources/base-system/glibc/localedata/cy_GB.UTF-8.in`
- **Purpose:** Welsh collation input.
- **Key symbols/config:** Multi-character letters (`ch`, `dd`, `ff`, `ng`, `ll`, `ph`, `rh`, `th`) with case variants.
- **Integration/Risks/Study:** Important contraction-order test set.

### `sources/base-system/glibc/localedata/da_DK.ISO-8859-1.in`
- **Purpose:** Danish ISO-8859-1 collation cases.
- **Key symbols/config:** AA/Å interactions, abbreviations, punctuation, and Nordic letters.
- **Integration/Risks/Study:** Legacy encoding collation behavior; includes mojibake in this view.

### `sources/base-system/glibc/localedata/de_DE.ISO-8859-1.in`
- **Purpose:** German ISO-8859-1 semantic word-pair collation checks.
- **Key symbols/config:** Distinguishes umlaut/ß variants and homographs.
- **Integration/Risks/Study:** High-value linguistic test corpus for German sort order and transliteration-like expectations.

### `sources/base-system/glibc/localedata/dsb_DE.UTF-8.in`
- **Purpose:** Lower Sorbian collation input.
- **Key symbols/config:** Sorbian letters/digraphs (`č`, `ć`, `dź`, `ch`, `ł`, `ń`, etc.).
- **Integration/Risks/Study:** Tests minority-language ordering and contractions.

### `sources/base-system/glibc/localedata/dump-ctype.c`
- **Purpose:** Utility to dump locale `wctype` classes and maps to files.
- **Key symbols/config:** `class_names[]`, `map_names[]`; scans BMP (`0..0xFFFF`).
- **Dependencies:** `setlocale`, `wctype`, `wctrans`, filesystem ops.
- **Integration/Risks/Study:** Debug/analysis tool. Limitation: only BMP examined; not full Unicode planes.

### `sources/base-system/glibc/localedata/dz_BT.UTF-8.in`
- **Purpose:** Dzongkha/Tibetan collation dataset.
- **Key symbols/config:** Very large Tibetan lexical list including stacked forms and punctuation.
- **Integration/Risks/Study:** Heavy regression corpus for complex-script collation; expensive but high coverage.

### `sources/base-system/glibc/localedata/en_US.ISO-8859-1.in`
- **Purpose:** Minimal English collation sanity input.
- **Key symbols/config:** `test`, `test1`, `test11`, `test2`.
- **Integration/Risks/Study:** Simple lexical/numeric-string ordering check.

### `sources/base-system/glibc/localedata/en_US.UTF-8.in`
- **Purpose:** Massive Unicode collation/transliteration stress input for `en_US.UTF-8`.
- **Key symbols/config:** Base Latin plus wide compatibility/maths/script variants, symbols, digraph letters, phonetics.
- **Integration/Risks/Study:** Catches normalization/weighting issues; very broad and potentially expensive.

### `sources/base-system/glibc/localedata/eo.UTF-8.in`
- **Purpose:** Esperanto collation test.
- **Key symbols/config:** Circumflex letters (`ĉ ĝ ĥ ĵ ŝ ŭ`) and relation to base letters.
- **Integration/Risks/Study:** Checks Esperanto-specific alphabet ordering.

### `sources/base-system/glibc/localedata/es_ES.UTF-8.in`
- **Purpose:** Spanish collation sample.
- **Key symbols/config:** Includes `ll`, `ñ`, mixed case words and accent behavior.
- **Integration/Risks/Study:** Verifies modern Spanish ordering behavior.

### `sources/base-system/glibc/localedata/et_EE.UTF-8.in`
- **Purpose:** Estonian collation input.
- **Key symbols/config:** `š/ž/õ/ä/ö/ü` ordering interactions.
- **Integration/Risks/Study:** Tests Estonian alphabet extensions and digraph-like entries.

### `sources/base-system/glibc/localedata/fa_IR.UTF-8.in`
- **Purpose:** Persian collation element list.
- **Key symbols/config:** Harakat/diacritics, Arabic/Persian letter variants, yeh/heh forms.
- **Integration/Risks/Study:** Critical for script-variant equivalence and order.

### `sources/base-system/glibc/localedata/fi_FI.UTF-8.in`
- **Purpose:** Finnish collation corpus.
- **Key symbols/config:** Extended letters (`å ä ö`, `ü`, `æ`, special stroked variants), digraph-like rows.
- **Integration/Risks/Study:** Ensures Nordic ordering and foreign-letter placement.

### `sources/base-system/glibc/localedata/fil_PH.UTF-8.in`
- **Purpose:** Filipino collation sample.
- **Key symbols/config:** `ñ` and `ng` contraction with case variants.
- **Integration/Risks/Study:** Focused coverage of key Filipino sort rules.

### `sources/base-system/glibc/localedata/fr_CA.UTF-8.in`
- **Purpose:** French (Canada) collation corpus.
- **Key symbols/config:** Accent ordering, punctuation/hyphen/apostrophe/case variants, `Mc` patterns.
- **Integration/Risks/Study:** Rich practical ordering regression set.

### `sources/base-system/glibc/localedata/fr_FR.UTF-8.in`
- **Purpose:** French (France) collation corpus.
- **Key symbols/config:** Similar to fr_CA with ordering nuances.
- **Integration/Risks/Study:** Regional collation differences verification.

### `sources/base-system/glibc/localedata/fur_IT.UTF-8.in`
- **Purpose:** Friulian collation sample.
- **Key symbols/config:** `ç`, `z`/`dz` placement.
- **Integration/Risks/Study:** Small targeted test.

### `sources/base-system/glibc/localedata/gen-locale.sh`
- **Purpose:** Script to generate test locales from locale/charmap specs.
- **Key symbols/config:** Derives `locale`, `charmap`, `modifier`; handles fallback UTF-8 and SJIS mapping/flags.
- **Dependencies:** `localedef`, env wrappers from Makefile.
- **Integration/Risks/Study:** Core test prep. Risks: parsing assumptions on path naming; special-case warning suppression for SHIFT_JIS.

### `sources/base-system/glibc/localedata/gez_ER.UTF-8@abegede.in`
- **Purpose:** Ge’ez Eritrea collation mapping (abegede order) with explicit symbolic weights.
- **Key symbols/config:** Large list `glyph ; <Sxxxx> % comments`, preserving old glibc collation-symbol references.
- **Integration/Risks/Study:** High-precision script mapping; comment metadata is historically important for migration/audit.

### `sources/base-system/glibc/localedata/ha_NG.UTF-8.in`
- **Purpose:** Hausa collation input.
- **Key symbols/config:** Implosive/ejective letters (`ɓ ɗ ƙ ƴ`) and apostrophe variants.
- **Integration/Risks/Study:** Tests non-ASCII letter treatment and contraction behavior.

### `sources/base-system/glibc/localedata/hr_HR.ISO-8859-2.in`
- **Purpose:** Croatian ISO test snippet.
- **Key symbols/config:** Very short/odd entries with encoded markers.
- **Integration/Risks/Study:** Likely legacy edge-case test; fragile readability.

### `sources/base-system/glibc/localedata/hr_HR.UTF-8.in`
- **Purpose:** Croatian UTF-8 collation corpus (same style as Bosnian/Serbian Latin).
- **Key symbols/config:** `dž`, `lj`, `nj` contractions and titlecase/codepoint variants.
- **Integration/Risks/Study:** Regression-heavy for multi-char letters.

### `sources/base-system/glibc/localedata/hsb_DE.UTF-8.in`
- **Purpose:** Upper Sorbian collation input.
- **Key symbols/config:** `ch`, `dž/dź`, diacritics.
- **Integration/Risks/Study:** Covers Sorbian-specific sequencing.

### `sources/base-system/glibc/localedata/hu_HU.UTF-8.in`
- **Purpose:** Extensive Hungarian collation rule conformance corpus.
- **Key symbols/config:** Annotated AkH references; compound letters (`cs`, `dzs`, `gy`, etc.), accent equivalence, casing, foreign accents.
- **Integration/Risks/Study:** One of the most detailed locale datasets; key for rule-driven regression validation.

### `sources/base-system/glibc/localedata/ig_NG.UTF-8.in`
- **Purpose:** Igbo collation data.
- **Key symbols/config:** Dot-below letters, digraphs (`gb`, `gh`, `gw`, `kp`, `kw`, `nw`, `ny`, `sh`).
- **Integration/Risks/Study:** Tests normalization-equivalent forms (`ị` vs composed/decomposed-like entries).

### `sources/base-system/glibc/localedata/ik_CA.UTF-8.in`
- **Purpose:** Inuktitut (Latin orthography) collation sample.
- **Key symbols/config:** Special letters (`ġ`, `ḷ`, `ł`, `ł̣`, `ñ`, `ŋ`), digraphs.
- **Integration/Risks/Study:** Ensures Arctic orthography ordering.

### `sources/base-system/glibc/localedata/is_IS.UTF-8.in`
- **Purpose:** Icelandic collation corpus.
- **Key symbols/config:** `ð`, `þ`, `æ`, and Nordic tail ordering (`ö/ø/å`).
- **Integration/Risks/Study:** Validates Icelandic alphabet order vs neighboring Nordic conventions.

### `sources/base-system/glibc/localedata/kk_KZ.UTF-8.in`
- **Purpose:** Kazakh Cyrillic collation sample.
- **Key symbols/config:** Special Kazakh letters and `...я` pair probes.
- **Integration/Risks/Study:** Tests ordering among Russian and Kazakh-specific letters.

### `sources/base-system/glibc/localedata/ku_TR.UTF-8.in`
- **Purpose:** Kurdish (Turkey) collation set.
- **Key symbols/config:** Dotted/dotless-I, circumflex vowels, `ş`, `ç`.
- **Integration/Risks/Study:** Important for Turkic-script ordering nuances.

### `sources/base-system/glibc/localedata/ky_KG.UTF-8.in`
- **Purpose:** Kyrgyz collation sample.
- **Key symbols/config:** Cyrillic sequence with Kyrgyz letters (`Ң`, `Ө`, `Ү`) and `...Я` probes.
- **Integration/Risks/Study:** Checks locale-specific Cyrillic ordering.

### `sources/base-system/glibc/localedata/ln_CD.UTF-8.in`
- **Purpose:** Lingala collation input.
- **Key symbols/config:** Open vowels (`ɛ`, `ɔ`) and basic ordering markers.
- **Integration/Risks/Study:** Compact ordering validation.

### `sources/base-system/glibc/localedata/lt_LT.UTF-8.in`
- **Purpose:** Lithuanian collation sample.
- **Key symbols/config:** `ą č ę ė į š ų ū ž` ordering patterns.
- **Integration/Risks/Study:** Ensures Baltic diacritic order.

### `sources/base-system/glibc/localedata/ltg_LV.UTF-8.in`
- **Purpose:** Latgalian collation input.
- **Key symbols/config:** Rich Latvian-like diacritics and pair sequences.
- **Integration/Risks/Study:** Checks regional language sorting.

### `sources/base-system/glibc/localedata/lv_LV.UTF-8.in`
- **Purpose:** Latvian collation corpus.
- **Key symbols/config:** Similar to `ltg_LV`, with extensive diacritic ordering tests.
- **Integration/Risks/Study:** Good coverage for Latvian-specific alphabet order.

### `sources/base-system/glibc/localedata/mdf_RU.UTF-8.in`
- **Purpose:** Moksha collation snippet.
- **Key symbols/config:** `я`, `ӑ`, `ӓ`.
- **Integration/Risks/Study:** Small targeted extension-letter checks.

### `sources/base-system/glibc/localedata/mi_NZ.UTF-8.in`
- **Purpose:** Maori collation test.
- **Key symbols/config:** Includes `ng`, `wh` contractions.
- **Integration/Risks/Study:** Focuses on digraph ordering.

### `sources/base-system/glibc/localedata/ml_IN.UTF-8.in`
- **Purpose:** Malayalam collation/character-sequence sample.
- **Key symbols/config:** Chillus, virama forms, ZWJ variants, combining signs.
- **Integration/Risks/Study:** Complex-script normalization and grapheme-order edge cases.

### `sources/base-system/glibc/localedata/mn_MN.UTF-8.in`
- **Purpose:** Mongolian (Cyrillic) collation sample.
- **Key symbols/config:** `о/ө/у/ү/я` with pair probes.
- **Integration/Risks/Study:** Ensures key vowel ordering.

### `sources/base-system/glibc/localedata/mr_IN.UTF-8.in`
- **Purpose:** Marathi collation tokens.
- **Key symbols/config:** Includes `ॐ`, anusvara/chandrabindu/visarga, conjuncts (`क्ष`, `ज्ञ`, `श्र`).
- **Integration/Risks/Study:** Tests Devanagari special symbols and conjunct treatment.

### `sources/base-system/glibc/localedata/mt_MT.UTF-8.in`
- **Purpose:** Maltese collation input.
- **Key symbols/config:** `Ċ Ġ Ħ Ż` and digraph `Għ`.
- **Integration/Risks/Study:** Checks Maltese alphabet specifics and case variants.

### `sources/base-system/glibc/localedata/nan_TW.UTF-8@latin.in`
- **Purpose:** Taiwanese Hokkien Latin collation sample.
- **Key symbols/config:** `o͘` and superscript nasal `ⁿ`.
- **Integration/Risks/Study:** Important for combining-mark and modifier-letter ordering.

### `sources/base-system/glibc/localedata/nb_NO.UTF-8.in`
- **Purpose:** Norwegian Bokmål collation sample.
- **Key symbols/config:** `Æ/Ø/Å` ordering, `aa` variants, thorn/th handling.
- **Integration/Risks/Study:** Covers traditional vs modern equivalent patterns.

### `sources/base-system/glibc/localedata/om_KE.UTF-8.in`
- **Purpose:** Oromo collation input.
- **Key symbols/config:** Digraph letters (`ch`, `dh`, `kh`, `ny`, `ph`, `sh`) with case variants.
- **Integration/Risks/Study:** Tests contraction rules.

### `sources/base-system/glibc/localedata/or_IN.UTF-8.in`
- **Purpose:** Odia collation sample.
- **Key symbols/config:** ASCII+Odia digits, full Odia alphabet, signs and vowel marks.
- **Integration/Risks/Study:** Mixed-script and Indic combining mark ordering coverage.

### `sources/base-system/glibc/localedata/os_RU.UTF-8.in`
- **Purpose:** Ossetian collation snippet.
- **Key symbols/config:** `ӕ`, `æ`, `ә` variants.
- **Integration/Risks/Study:** Small but relevant for language-specific letters.

### `sources/base-system/glibc/localedata/pl_PL.UTF-8.in`
- **Purpose:** Polish collation corpus.
- **Key symbols/config:** Extensive diacritic ordering and notable bug reference for NBSP vs space handling.
- **Integration/Risks/Study:** Includes practical regression cases (e.g., bug 388 note).

### `sources/base-system/glibc/localedata/ps_AF.UTF-8.in`
- **Purpose:** Pashto collation element list.
- **Key symbols/config:** Diacritics, Arabic joining controls (`ZWNJ/ZWJ`), Pashto-specific letters.
- **Integration/Risks/Study:** Sensitive to canonical/compatibility variants and invisible characters.

### `sources/base-system/glibc/localedata/rif_MA.UTF-8.in`
- **Purpose:** Rif Tamazight collation sample.
- **Key symbols/config:** Emphatic/diacritic Latin letters and modifier `ʷ`.
- **Integration/Risks/Study:** Minimal targeted ordering coverage.

### `sources/base-system/glibc/localedata/ro_RO.UTF-8.in`
- **Purpose:** Romanian collation input.
- **Key symbols/config:** `ă â î ș/ş ț/ţ` coexistence.
- **Integration/Risks/Study:** Useful for old/new cedilla-comma variants normalization concerns.

### `sources/base-system/glibc/localedata/ru_RU.UTF-8.in`
- **Purpose:** Russian collation sample with special letters.
- **Key symbols/config:** `ѓ/ґ`, `и/й`, `я` probes.
- **Integration/Risks/Study:** Tests specific extension ordering inside Cyrillic locale.

### `sources/base-system/glibc/localedata/sah_RU.UTF-8.in`
- **Purpose:** Sakha (Yakut) collation corpus.
- **Key symbols/config:** Cyrillic with Sakha letters (`ҕ`, `ҥ`, `ө`, `ү`, `һ`) and digraph-like rows.
- **Integration/Risks/Study:** Strong coverage for Turkic-Cyrillic ordering.

### `sources/base-system/glibc/localedata/sc_IT.UTF-8.in`
- **Purpose:** Sardinian collation sample.
- **Key symbols/config:** `ç`, `z/dz` placement.
- **Integration/Risks/Study:** Small targeted data.

### `sources/base-system/glibc/localedata/se_NO.UTF-8.in`
- **Purpose:** Northern Sami collation corpus.
- **Key symbols/config:** Many extended letters (`č`, `ŋ`, `đ`, `ŧ`, `ŋ`, `á`, etc.) and alternates.
- **Integration/Risks/Study:** Important for specialized alphabet tail ordering.

### `sources/base-system/glibc/localedata/show-ucs-data.c`
- **Purpose:** Utility to replace `<Uxxxx>` tokens with actual UTF-8 bytes in streams/files.
- **Key symbols/config:** Simple parser for `<Uhhhh>` (4 hex digits only).
- **Integration/Risks/Study:** Helpful for visualization; limitation: no support for 5/6-hex token forms.

### `sources/base-system/glibc/localedata/si_LK.UTF-8.in`
- **Purpose:** Sinhala collation dataset.
- **Key symbols/config:** Sinhala alphabet, dependent vowels, virama sequences (`්‍ය`, `්‍ර`).
- **Integration/Risks/Study:** Complex-script ordering and combining sequence behavior.

### `sources/base-system/glibc/localedata/sort-test.sh`
- **Purpose:** Harness running `collate-test` and `xfrm-test` for a locale list.
- **Key symbols/config:** Compares outputs to `.in`, emits diff on failures; tests cached and `-nocache` paths.
- **Dependencies:** Built test binaries, locale files.
- **Integration/Risks/Study:** Primary collation regression shell driver.

### `sources/base-system/glibc/localedata/sq_AL.UTF-8.in`
- **Purpose:** Albanian collation sample.
- **Key symbols/config:** Digraph letters (`dh`, `gj`, `ll`, `nj`, `rr`, `sh`, `th`, `xh`, `zh`).
- **Integration/Risks/Study:** Contraction ordering and case variants.

### `sources/base-system/glibc/localedata/sr_RS.UTF-8.in`
- **Purpose:** Serbian Latin collation corpus (same family as bs/hr).
- **Key symbols/config:** Extensive `dž/lj/nj` and compatibility letter tests.
- **Integration/Risks/Study:** Regression suite for Serbian contraction rules.

### `sources/base-system/glibc/localedata/sv_SE.ISO-8859-1.in`
- **Purpose:** Swedish ISO-8859-1 collation input.
- **Key symbols/config:** Alphabet plus Nordic tail letters (shown mojibake here).
- **Integration/Risks/Study:** Legacy encoding behavior checks.

### `sources/base-system/glibc/localedata/sv_SE.UTF-8.in`
- **Purpose:** Swedish UTF-8 collation corpus.
- **Key symbols/config:** Includes thorn/th variants and Nordic ordering (`å`, `ä`, `ö`).
- **Integration/Risks/Study:** Verifies modern Swedish sort order with extra letter variants.

### `sources/base-system/glibc/localedata/syr.UTF-8.in`
- **Purpose:** Syriac ordering list with glyph names/codes.
- **Key symbols/config:** Commented table mapping letters and code points.
- **Integration/Risks/Study:** Script-specific ordering reference; formatting is documentation-like.

### `sources/base-system/glibc/localedata/szl_PL.UTF-8.in`
- **Purpose:** Silesian collation sample.
- **Key symbols/config:** Uses nasal/long vowels and Polish diacritics.
- **Integration/Risks/Study:** Regional language ordering coverage.

### `sources/base-system/glibc/localedata/tg_TJ.UTF-8.in`
- **Purpose:** Tajik collation corpus.
- **Key symbols/config:** Cyrillic with Tajik letters (`ғ`, `ӣ`, `қ`, `ӯ`, `ҳ`, `ҷ`) and `...я` probes.
- **Integration/Risks/Study:** Validates Tajik alphabet sequencing.

### `sources/base-system/glibc/localedata/th_TH.UTF-8.in`
- **Purpose:** Thai collation stress dataset.
- **Key symbols/config:** Thai signs, vowels, tonal marks, words/phrases, numeric forms.
- **Integration/Risks/Study:** High-value for Thai collation complexity (reordering marks, dictionary order).

### `sources/base-system/glibc/localedata/tk_TM.UTF-8.in`
- **Purpose:** Turkmen collation sample including Latin and Cyrillic sets.
- **Key symbols/config:** Parallel alphabets with doubled-letter probes.
- **Integration/Risks/Study:** Cross-script ordering behavior and locale policy consistency.

### `sources/base-system/glibc/localedata/tr_TR.UTF-8.in`
- **Purpose:** Turkish collation corpus.
- **Key symbols/config:** Dotted/dotless-I, circumflexed vowels, real-word pairs.
- **Integration/Risks/Study:** Critical for Turkish case/collation correctness.

### `sources/base-system/glibc/localedata/tst-bz12701-lc.c`
- **Purpose:** Regression test for `scanf` `%lc` field-width semantics (BZ#12701).
- **Key symbols/config:** Locale `pl_PL.UTF-8`; uses guarded memory (`support_next_to_fault`) and `%n` byte-consumption checks.
- **Dependencies:** glibc support test helpers.
- **Integration/Risks/Study:** Strong parser-correctness test, including EOF boundary behavior.

### `sources/base-system/glibc/localedata/tst-bz13988.c`
- **Purpose:** Regression for localized floating parse behavior in `fa_IR.UTF-8` (BZ#13988).
- **Key symbols/config:** Uses Persian decimal separator bytes; verifies `%Ilf` fails correctly and leaves trailing input.
- **Integration/Risks/Study:** Prevents locale parsing over-acceptance.

### `sources/base-system/glibc/localedata/tst-c-utf8-consistency.c`
- **Purpose:** Ensures `C.UTF-8` matches `C`/`POSIX` for most locale data except expected codeset differences.
- **Key symbols/config:** Massive `nl_langinfo`/`nl_langinfo_l` comparison across categories and `_NL_*` items.
- **Dependencies:** `newlocale`, `freelocale`, support check macros.
- **Integration/Risks/Study:** Key invariance test for `C.UTF-8` design contract; broad change detector.

### `sources/base-system/glibc/localedata/tst-ctype-de_DE.ISO-8859-1.in`
- **Purpose:** Golden-output data for `tst-ctype` locale-specific class/mapping checks.
- **Key symbols/config:** Bitstrings for classes (`lower`, `upper`, etc.) and `tolower`/`toupper` maps.
- **Integration/Risks/Study:** Baseline oracle; appears mojibake in this view but semantically byte-based.

### `sources/base-system/glibc/localedata/tst-ctype.c`
- **Purpose:** Comprehensive `is*`/`to*` ctype correctness test.
- **Key symbols/config:** ASCII baseline assertions + locale-specific stdin-driven class/map validation via `_NL_CTYPE_CLASS`.
- **Dependencies:** `setlocale`, `nl_langinfo`, support `FAIL`.
- **Integration/Risks/Study:** Foundational ctype regression test across locales.

### `sources/base-system/glibc/localedata/tst-ctype.sh`
- **Purpose:** Driver running `tst-ctype` across selected locales.
- **Key symbols/config:** Locales: `C`, `de_DE.*`, `en_US.ANSI_X3.4-1968`, `ja_JP.EUC-JP`.
- **Integration/Risks/Study:** Aggregates output into `tst-ctype.out`; failure if any locale run fails.

### `sources/base-system/glibc/localedata/tst-digits.c`
- **Purpose:** Tests locale alternative digits in formatting and classification.
- **Key symbols/config:** Uses `test7` locale, `%I` formatting, checks `isdigit` vs `iswdigit` including subscript digits U+2080..U+2089.
- **Integration/Risks/Study:** Validates separation of narrow/wide digit handling and `printf/wprintf` consistency.

### `sources/base-system/glibc/localedata/tst-fmon.c`
- **Purpose:** Single-case `strfmon` checker.
- **Key symbols/config:** CLI args `(locale, format, value, expected)`; strict string compare.
- **Integration/Risks/Study:** Used by batch harness; simple but central comparator.

### `sources/base-system/glibc/localedata/tst-fmon.data`
- **Purpose:** Large declarative test matrix for monetary formatting.
- **Key symbols/config:** Locale/format/value/expected rows, including synthetic `tstfmon_*` locales for sign/spacing permutations.
- **Integration/Risks/Study:** Core spec-like oracle; trailing-space handling and quoting are significant.

### `sources/base-system/glibc/localedata/tst-fmon.sh`
- **Purpose:** Builds synthetic locales then executes `tst-fmon` over `tst-fmon.data`.
- **Key symbols/config:** Expects `localedef` warning exit `1` for non-ISO currency code `USC`.
- **Dependencies:** `locale/localedef`, data file, test binary.
- **Integration/Risks/Study:** Important for `strfmon` behavior matrix; unusual expected nonzero localedef return is intentional.

### `sources/base-system/glibc/localedata/tst-iconv-emojis-trans.c`
- **Purpose:** Tests emoji transliteration to ASCII.
- **Key symbols/config:** 70 emoji sequence under `en_US.UTF-8`; expects emoticon-style translits.
- **Integration/Risks/Study:** Guards transliteration table quality and iconv accounting.

### `sources/base-system/glibc/localedata/tst-iconv-math-trans.c`
- **Purpose:** Tests transliteration of mathematical bracket/operator symbols (BZ#23132).
- **Key symbols/config:** Unicode math symbols -> ASCII approximations.
- **Integration/Risks/Study:** Ensures stable translit mappings for uncommon operators.

### `sources/base-system/glibc/localedata/tst-langinfo-newlocale-static.c`
- **Purpose:** Static-link wrapper for `tst-langinfo-newlocale`.
- **Key symbols/config:** Includes implementation file directly.
- **Integration/Risks/Study:** Coverage for static runtime path.

### `sources/base-system/glibc/localedata/tst-langinfo-newlocale.c`
- **Purpose:** `newlocale` + `nl_langinfo_l` test front-end.
- **Key symbols/config:** `test_locale()` creates locale object and compares expected strings.
- **Integration/Risks/Study:** Verifies locale-object API behavior independent of global locale.

### `sources/base-system/glibc/localedata/tst-langinfo-setlocale-static.c`
- **Purpose:** Static-link wrapper for `tst-langinfo-setlocale`.
- **Key symbols/config:** Includes setlocale-based variant.
- **Integration/Risks/Study:** Static build coverage.

### `sources/base-system/glibc/localedata/tst-langinfo-setlocale.c`
- **Purpose:** `setlocale` + `nl_langinfo` test front-end.
- **Key symbols/config:** `test_locale()` sets `LC_ALL`, verifies active locale, compares item output.
- **Integration/Risks/Study:** Validates global-locale path and `nl_langinfo` consistency.

### `sources/base-system/glibc/localedata/tst-langinfo-static.c`
- **Purpose:** Static-link build variant of shared langinfo driver.
- **Key symbols/config:** Includes `tst-langinfo.c`.
- **Integration/Risks/Study:** Static runtime regression coverage.

### `sources/base-system/glibc/localedata/tst-langinfo.c`
- **Purpose:** Generic parser/driver for langinfo test vectors.
- **Key symbols/config:** Sorted `map[]` of `nl_item` names, binary search mapper, escape handling in expected strings.
- **Dependencies:** Consumed by setlocale/newlocale variants via `test_locale` callback.
- **Integration/Risks/Study:** Shared harness logic; map ordering correctness is critical for binary search behavior.

### `sources/base-system/glibc/localedata/tst-langinfo.sh`
- **Purpose:** Feeds large expected-value table into langinfo test binary.
- **Key symbols/config:** Here-doc test vectors for multiple locales/encodings/scripts.
- **Integration/Risks/Study:** Primary data-driven langinfo regression entrypoint.

### `sources/base-system/glibc/localedata/tst-leaks.c`
- **Purpose:** Memory-leak regression for repeated locale switching.
- **Key symbols/config:** Loops `setlocale` between `de_DE.ISO-8859-1` and `de_DE.UTF-8` under `mtrace`.
- **Integration/Risks/Study:** Paired with `mtrace` post-processing target; catches locale cache/resource leaks.

