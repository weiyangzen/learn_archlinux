# Research: sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-HAND-ADD

Source group: `group-002380-e50fb975e56d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6220-1969-JP`
- **Purpose:** 7-bit Japanese Katakana set (ISO-IR-13 family) with control codes plus JIS katakana/punctuation in graphic range.
- **Important symbols/config:** Aliases (`JIS_C6220-1969`, `ISO-IR-13`, `KATAKANA`, `X0201-7`); uses `repertoiremap: mnemonic,ds`; many mnemonic names (`<Wo>`, `<A6>`, etc.).
- **Dependencies:** Parsed by glibc `localedef` charmap grammar; Unicode code points are canonical target.
- **Integration role:** Legacy Japanese locales/aliases needing half-width katakana mappings.
- **Risks:** Numerous fallback mnemonic names map to `/x00` for many ASCII symbol aliases; also duplicate symbolic entries can confuse reverse mapping assumptions.
- **Study notes:** Compare with `JIS_X0201` and `JIS_C6229-1984-KANA` for evolution from 7-bit katakana to 8-bit mixed sets.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6220-1969-RO`
- **Purpose:** Roman (ISO646-JP / ISO-IR-14) variant: ASCII-like with Japanese national replacement.
- **Important symbols/config:** Aliases (`ISO-IR-14`, `JP`, `ISO646-JP`); key replacement is `0x5C -> U+00A5` (YEN), `0x7E -> U+203E` (OVERLINE).
- **Dependencies:** Standard glibc charmap ingestion; no mnemonic repertoire map.
- **Integration role:** Base Roman side of older Japanese encodings and conversions.
- **Risks:** Backslash/Yen and tilde/overline ambiguity breaks path/text round-trips in modern UTF-8 assumptions.
- **Study notes:** Treat as national ISO646 profile, not full Japanese kana encoding.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-A`
- **Purpose:** OCR-oriented Japanese set A (ISO-IR-91), ASCII-derived with OCR symbols and Yen behavior.
- **Important symbols/config:** Aliases (`JP-OCR-A`); OCR chars at `<1h>/<2h>/<3h>/<4h>` (`U+2440..U+2443`); `0x5C -> YEN`.
- **Dependencies:** `repertoiremap: mnemonic,ds`; glibc mnemonic symbol parsing.
- **Integration role:** Supports legacy OCR data interchange locales.
- **Risks:** Alias block includes many `/x00` placeholders for names; potential confusion if tooling expects full named reverse mappings.
- **Study notes:** Distinct from plain ISO646-JP due to OCR symbols and mnemonic-heavy naming.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-B`
- **Purpose:** OCR set B Roman profile (ISO-IR-92 / JP-OCR-B).
- **Important symbols/config:** `0x5B/0x5D -> U+2329/U+232A` angle brackets; `0x5C -> YEN`.
- **Dependencies:** Standard glibc charmap parser.
- **Integration role:** Alternate OCR set used where bracket glyph semantics differ from ASCII.
- **Risks:** U+2329/U+232A normalization/compatibility issues versus mathematical angle brackets; path escaping issues via Yen/backslash swap.
- **Study notes:** Compare directly with `JIS_C6229-1984-HAND` and `...-B-ADD`.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-B-ADD`
- **Purpose:** Additional OCR-B set (ISO-IR-93) with small symbol overlay.
- **Important symbols/config:** Adds pound/currency/section and explicit backslash mapping at `0x25`; many named aliases.
- **Dependencies:** Uses `repertoiremap: mnemonic,ds`.
- **Integration role:** Supplementary mapping for OCR-B workflows needing extra symbols.
- **Risks:** Heavy `/x00` placeholder aliases + sparse graphic assignments can mislead completeness checks.
- **Study notes:** Acts like a patch table, not a full standalone printable repertoire.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-HAND`
- **Purpose:** OCR handwritten-oriented set (ISO-IR-94 / JP-OCR-HAND).
- **Important symbols/config:** Mnemonic-rich entries, angle bracket and vertical-line special placements (`0x5B/0x5D`, `0x7C`), `0x5C -> YEN`.
- **Dependencies:** `repertoiremap: mnemonic,ds`; glibc symbolic-name resolver.
- **Integration role:** Legacy OCR hand-print channel compatibility.
- **Risks:** Dense escaped mnemonic tokens (e.g. `<<//>`, `<///>>`) are parser-sensitive and easy to mis-edit.
- **Study notes:** Keep exact token spelling; tiny syntax changes can invalidate the charmap.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-HAND-ADD`
- **Purpose:** Additional table for OCR-HAND (ISO-IR-95).
- **Important symbols/config:** Minimal set adding explicit reverse-solidus at `0x25`; alias `JP-OCR-HAND-ADD`.
- **Dependencies:** `repertoiremap: mnemonic,ds`.
- **Integration role:** Supplemental symbol definition layered onto HAND profile usage.
- **Risks:** Similar `/x00` placeholder alias pattern as other `-ADD` files; reverse mapping behavior can be surprising.
- **Study notes:** Treat as augmentation table semantics rather than general-purpose charset.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_C6229-1984-KANA`
- **Purpose:** OCR kana-focused set (ISO-IR-96) with katakana/punctuation in a 7-bit-style layout.
- **Important symbols/config:** Mnemonic katakana entries (`<A6>..` etc.), corner brackets, voiced marks.
- **Dependencies:** `repertoiremap: mnemonic,ds`.
- **Integration role:** Legacy kana OCR exchange where full Roman repertoire is not primary.
- **Risks:** Many named aliases map to `/x00`; not all ASCII-named tokens are valid encoded bytes.
- **Study notes:** Close to `JIS_C6220-1969-JP` katakana block but packaged in OCR registry family.

### FILE: `sources/base-system/glibc/localedata/charmaps/JIS_X0201`
- **Purpose:** Canonical JIS X 0201 mixed set: Roman half + katakana upper half (`0xA1..0xDF`).
- **Important symbols/config:** Alias `X0201`; includes C1 controls (`0x80..0x9F`); Roman `0x5C -> YEN`, `0x7E -> OVERLINE`.
- **Dependencies:** Standard charmap parsing; widely referenced by Japanese locale definitions and iconv tables.
- **Integration role:** Foundation for pre-Shift_JIS single-byte Japanese handling.
- **Risks:** Backslash/Yen and tilde/overline confusion; C1 control presence can break text pipelines expecting pure printable extensions.
- **Study notes:** Central baseline when comparing older Japanese single-byte behavior.

### FILE: `sources/base-system/glibc/localedata/charmaps/JUS_I.B1.002`
- **Purpose:** Yugoslav ISO646 national variant (Latin, Serbo-Croatian diacritics).
- **Important symbols/config:** Aliases (`ISO646-YU`, `JS`, `YU`); national replacements at `0x40`, `0x5B..0x5E`, `0x60`, `0x7B..0x7E`.
- **Dependencies:** Standard glibc charmap loader.
- **Integration role:** Legacy Yugoslav Latin text compatibility.
- **Risks:** National replacements in ASCII punctuation slots reduce software portability.
- **Study notes:** Typical ISO646 profile pattern: keep track of replaced graphic slots.

### FILE: `sources/base-system/glibc/localedata/charmaps/JUS_I.B1.003-MAC`
- **Purpose:** Macedonian 7-bit Cyrillic layout (ISO-IR-147).
- **Important symbols/config:** Aliases (`MACEDONIAN`); Cyrillic letters occupy graphic range `0x40..0x7E`.
- **Dependencies:** Standard charmap parsing.
- **Integration role:** Legacy teletext/terminal-era Cyrillic interoperability.
- **Risks:** Non-ASCII graphic range means punctuation/code assumptions fail.
- **Study notes:** Compare with SERB variant for language-specific letter differences.

### FILE: `sources/base-system/glibc/localedata/charmaps/JUS_I.B1.003-SERB`
- **Purpose:** Serbian 7-bit Cyrillic layout (ISO-IR-146).
- **Important symbols/config:** Aliases (`SERBIAN`); differs from Macedonian set in specific letters (e.g., DJE/TSHE points).
- **Dependencies:** Standard glibc charmap parser.
- **Integration role:** Historical Serbian text compatibility.
- **Risks:** Language-specific substitutions at shared byte positions can silently corrupt cross-variant text.
- **Study notes:** Must select exact variant, not generic “JUS Cyrillic.”

### FILE: `sources/base-system/glibc/localedata/charmaps/KOI-8`
- **Purpose:** Older KOI-8 Cyrillic mapping (base form).
- **Important symbols/config:** Source credits Chernov; Cyrillic mostly in `0xC0..0xFE`, ASCII in `0x00..0x7F`.
- **Dependencies:** glibc charmap/iconv support.
- **Integration role:** Backward compatibility for historical Unix Cyrillic text.
- **Risks:** Not equivalent to KOI8-R; missing/variant positions can cause mojibake.
- **Study notes:** Prefer explicit KOI8-R/KOI8-U/RU/T when known.

### FILE: `sources/base-system/glibc/localedata/charmaps/KOI8-R`
- **Purpose:** RFC1489 KOI8-R (Russian) with pseudographic block.
- **Important symbols/config:** Adds box-drawing/math in `0x80..0xBF`; full Russian alphabet in upper half.
- **Dependencies:** RFC-based mapping consumed by iconv/localedef.
- **Integration role:** Common historical Russian Unix encoding.
- **Risks:** Visual line-drawing bytes conflict with modern UTF-8 assumptions; terminal rendering dependencies.
- **Study notes:** Distinguish from KOI8-RU/U by non-Russian letter coverage.

### FILE: `sources/base-system/glibc/localedata/charmaps/KOI8-RU`
- **Purpose:** KOI8-RU extension (draft RFC) for Russian + Ukrainian/Belarusian extras.
- **Important symbols/config:** Adds Ukrainian IE/YI/GHE-with-upturn, SHORT U, typographic quotes, numero sign.
- **Dependencies:** Based on KOI8 family conventions.
- **Integration role:** Regional supersets where KOI8-R is insufficient.
- **Risks:** Draft-source provenance and overlap with KOI8-U can create interoperability mismatches.
- **Study notes:** Byte-level differences vs KOI8-U matter; do not treat as aliases.

### FILE: `sources/base-system/glibc/localedata/charmaps/KOI8-T`
- **Purpose:** Tajik-focused KOI8 variant.
- **Important symbols/config:** Author/URL noted; includes Tajik/Cyrillic letters with descenders/macrons plus punctuation set.
- **Dependencies:** KOI8 structure + glibc loader.
- **Integration role:** Legacy Tajik text compatibility.
- **Risks:** Sparse documentation ecosystem; potential vendor variation outside this mapping.
- **Study notes:** Validate against data source expectations before conversion at scale.

### FILE: `sources/base-system/glibc/localedata/charmaps/KOI8-U`
- **Purpose:** RFC2319 KOI8-U (Ukrainian extension of KOI8-R).
- **Important symbols/config:** Explicit RFC source; adds Ukrainian letters and some symbols while keeping KOI8-R core layout.
- **Dependencies:** iconv/localedef standardized mapping.
- **Integration role:** Canonical KOI8 choice for Ukrainian legacy systems.
- **Risks:** Commonly confused with KOI8-RU; specific byte differences can corrupt text.
- **Study notes:** Good reference baseline for East Slavic KOI8 interoperability.

### FILE: `sources/base-system/glibc/localedata/charmaps/KSC5636`
- **Purpose:** Korean ISO646 national variant (`ISO646-KR`).
- **Important symbols/config:** Alias `ISO646-KR`; key national replacement `0x5C -> U+20A9` WON SIGN.
- **Dependencies:** Standard glibc charmap parser.
- **Integration role:** Roman-side compatibility in older Korean encoding stacks.
- **Risks:** Won/backslash ambiguity impacts paths/escaping.
- **Study notes:** This is not KS C 5601 multibyte Hangul; only ISO646-like single-byte profile.

### FILE: `sources/base-system/glibc/localedata/charmaps/LATIN-GREEK`
- **Purpose:** ISO-IR-19 mixed Latin/Greek 7-bit set.
- **Important symbols/config:** `0x61..0x7A` mostly reassigned to Greek capitals; `0x23 -> POUND`.
- **Dependencies:** ECMA registry profile handling in glibc.
- **Integration role:** Historical Greek data exchange in constrained environments.
- **Risks:** Major ASCII letter displacement; plain-text tools misinterpret content.
- **Study notes:** Similar theme to LATIN-GREEK-1 but different slot plan.

### FILE: `sources/base-system/glibc/localedata/charmaps/LATIN-GREEK-1`
- **Purpose:** ISO-IR-27 alternate Latin/Greek 7-bit arrangement.
- **Important symbols/config:** Greek capitals mapped into punctuation/control-adjacent positions (`0x21`, `0x3A`, `0x3F`, `0x5B..0x5F`).
- **Dependencies:** Standard charmap loader.
- **Integration role:** Another legacy Greek transport profile.
- **Risks:** Heavy punctuation reassignment causes high ambiguity in mixed-content text.
- **Study notes:** Must identify exact ISO-IR variant before conversion.

### FILE: `sources/base-system/glibc/localedata/charmaps/MAC-CENTRALEUROPE`
- **Purpose:** Macintosh Central Europe code page (alias CP1282).
- **Important symbols/config:** Header uses `<comment>` (not `<comment_char>`); dense Central European diacritics in `0x80..0xFF`.
- **Dependencies:** glibc parser tolerance for this header style; iconv tables for Mac legacy data.
- **Integration role:** Migration/decoding of old Mac CE documents.
- **Risks:** Nonstandard header token may be parser-fragile outside glibc context.
- **Study notes:** Contains many typographic symbols plus locale letters; verify round-trip requirements.

### FILE: `sources/base-system/glibc/localedata/charmaps/MAC-CYRILLIC`
- **Purpose:** Mac Cyrillic encoding (alias CP10007).
- **Important symbols/config:** Cyrillic capitals at `0x80..0x9F`, small letters at `0xE0..0xFF`, symbols in middle range.
- **Dependencies:** glibc iconv/charmap pipeline.
- **Integration role:** Decoding classic Macintosh Cyrillic files.
- **Risks:** Different from KOI8 and Windows-1251; false detection is common.
- **Study notes:** Includes Balkan/Ukrainian extensions and Apple-era typography.

### FILE: `sources/base-system/glibc/localedata/charmaps/MAC-IS`
- **Purpose:** Mac Icelandic encoding.
- **Important symbols/config:** Mostly Mac Roman core with Icelandic letters (`Þ/þ`, `Ð/ð`) and Apple private logo code (`UE01E`).
- **Dependencies:** Standard glibc mapping parser.
- **Integration role:** Legacy Icelandic Mac text conversion.
- **Risks:** Private-use Apple glyph values are non-portable.
- **Study notes:** Close to `MACINTOSH`; differs in regional letter/symbol slots.

### FILE: `sources/base-system/glibc/localedata/charmaps/MAC-SAMI`
- **Purpose:** Macintosh Sami standard (documented external source, dated 2001-07-31).
- **Important symbols/config:** Extends Mac base with Sami-specific letters (e.g., ENG, EZH variants, caron/stroke forms).
- **Dependencies:** glibc charmap parser; external standard reference noted in comments.
- **Integration role:** Legacy Sami-language Mac data support.
- **Risks:** Niche charset with limited tooling/test corpora.
- **Study notes:** Valuable for linguistic preservation data imports from older Mac systems.

### FILE: `sources/base-system/glibc/localedata/charmaps/MAC-UK`
- **Purpose:** Mac Cyrillic/Ukrainian-oriented variant marked “automatically generated from charDB.”
- **Important symbols/config:** Combines Mac-Cyrillic-like block with Ukrainian-specific letters (`U+0490/U+0491`, `U+0404/U+0454`, etc.).
- **Dependencies:** Generated mapping consumed by glibc iconv.
- **Integration role:** UK-localized Mac legacy decoding.
- **Risks:** Very close to MAC-CYRILLIC; mislabeling between the two causes subtle letter errors.
- **Study notes:** Keep provenance note (“auto-generated”) in mind when validating against Apple docs.

### FILE: `sources/base-system/glibc/localedata/charmaps/MACINTOSH`
- **Purpose:** Baseline Mac Roman encoding (alias `MAC`).
- **Important symbols/config:** Source cites early Unicode standard; includes ligatures, typographic punctuation, Apple logo private mapping.
- **Dependencies:** Core legacy iconv target in many systems.
- **Integration role:** Primary decoder for classic Western Macintosh text.
- **Risks:** Private-use character (`UE01E`) and locale-neutral assumptions can conflict with regional Mac variants.
- **Study notes:** Reference baseline for MAC-* diffs.

### FILE: `sources/base-system/glibc/localedata/charmaps/MIK`
- **Purpose:** Bulgarian MIK code page with CP437-like graphical extensions.
- **Important symbols/config:** Comments cite Wikipedia; Cyrillic blocks plus box-drawing and Greek/math symbols in high range.
- **Dependencies:** glibc charmap + UnicodeData naming alignment.
- **Integration role:** DOS-era Bulgarian text and terminal art compatibility.
- **Risks:** Mixed script/symbol high bytes complicate encoding detection.
- **Study notes:** Treat as DOS-family code page, not ISO8859/KOI8 style.

### FILE: `sources/base-system/glibc/localedata/charmaps/MSZ_7795.3`
- **Purpose:** Hungarian ISO646 national variant (`ISO646-HU`).
- **Important symbols/config:** Aliases (`HU`); national substitutions for accented vowels and double-acute accent (`0x7E -> U+02DD`).
- **Dependencies:** Standard localedef charmap parsing.
- **Integration role:** Legacy Hungarian 7-bit interchange.
- **Risks:** Replaced punctuation/ASCII slots create incompatibility with generic ASCII processing.
- **Study notes:** Useful when decoding old telecom/text archives where 7-bit national sets were mandatory.

