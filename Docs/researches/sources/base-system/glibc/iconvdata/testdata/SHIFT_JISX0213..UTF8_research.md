# Research: sources/base-system/glibc/iconvdata/testdata/SHIFT_JISX0213..UTF8

Source group: `group-002329-ec285308ef5f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-4
- **Purpose:** Single-byte charset fixture for ISO-8859-4 round-trip/conversion tests.
- **Important symbols/config:** ASCII block is explicit; upper half appears as replacement glyphs in this view (non-UTF-8 rendering artifact).
- **Dependencies/integration:** Used by glibc `iconvdata` tests with ISO-8859-4 gconv module and UTF-8 oracle files.
- **Risks/study notes:** Visual inspection here cannot validate byte→Unicode mapping for 0xA0–0xFF; must verify by byte-level test output.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-5
- **Purpose:** ISO-8859-5 (Cyrillic) source corpus for conversion tests.
- **Important symbols/config:** ASCII preserved; high bytes rendered as `�` in this transcript.
- **Dependencies/integration:** Consumed by iconv test harness to validate ISO-8859-5 decoder/encoder behavior.
- **Risks/study notes:** Rendering loss hides actual Cyrillic mappings; rely on `.UTF8` expectations or raw bytes.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-6
- **Purpose:** ISO-8859-6 (Arabic) conversion fixture.
- **Important symbols/config:** Sparse printable region in upper half (many undefined positions), consistent with historical ISO-8859-6 holes.
- **Dependencies/integration:** Tests mapping tables and handling of undefined byte values.
- **Risks/study notes:** Undefined-byte policy (`?`, substitution, or error) is implementation-sensitive and a frequent regression point.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-7
- **Purpose:** ISO-8859-7 (Greek) mapping test data.
- **Important symbols/config:** ASCII plus populated high range; transcript shows glyph loss for many bytes.
- **Dependencies/integration:** Exercises Greek codepage table and fallback behavior.
- **Risks/study notes:** Mixed defined/undefined slots can expose differences between strict and transliterating conversions.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-8
- **Purpose:** ISO-8859-8 (Hebrew) source fixture.
- **Important symbols/config:** Includes partial high-range population and gaps; one isolated printable high-byte at line end in this rendering.
- **Dependencies/integration:** Validates Hebrew single-byte mapping logic.
- **Risks/study notes:** Directionality is not encoded at charset layer; tests cover bytes only, not bidi layout semantics.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO-8859-9
- **Purpose:** ISO-8859-9 (Latin-5/Turkish) conversion input.
- **Important symbols/config:** ASCII visible; Turkish replacements in high range are not legible in this view.
- **Dependencies/integration:** Pairs with UTF-8 expectation to verify Turkish-specific swaps vs ISO-8859-1.
- **Risks/study notes:** Common bug class: confusing ISO-8859-1/9 at positions for `Ğ/ğ`, `İ/ı`, `Ş/ş`.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO_11548-1
- **Purpose:** Raw 8-bit corpus for ISO_11548-1 (Braille pattern encoding space).
- **Important symbols/config:** Contains full byte progression including C0 controls and extended bytes.
- **Dependencies/integration:** Baseline for deterministic byte-to-Braille conversion tests.
- **Risks/study notes:** Control bytes can be mishandled by text tooling; treat as binary-safe test input.

## FILE: sources/base-system/glibc/iconvdata/testdata/ISO_11548-1..UTF8
- **Purpose:** UTF-8 oracle for `ISO_11548-1` conversion.
- **Important symbols/config:** Enumerates U+2800..U+28FF Braille patterns in order.
- **Dependencies/integration:** Expected output for iconv decode path; also useful for reverse encode checks.
- **Risks/study notes:** Any off-by-one offset instantly detectable due to contiguous codepoint sequence.

## FILE: sources/base-system/glibc/iconvdata/testdata/IT
- **Purpose:** 7-bit “IT” variant source (ASCII-like national variant set).
- **Important symbols/config:** Base file is plain ASCII grid.
- **Dependencies/integration:** Used with `IT..UTF8` to verify national replacements on specific code points.
- **Risks/study notes:** Looks identical to ASCII until decoded with the intended table; easy to misclassify.

## FILE: sources/base-system/glibc/iconvdata/testdata/IT..UTF8
- **Purpose:** UTF-8 expectation for `IT` mapping.
- **Important symbols/config:** Key substitutions include `#→£`, `@→§`, `[`/`\`/`]`-area accented Italian letters and symbols.
- **Dependencies/integration:** Regression guard for historic Italian national variant mappings.
- **Risks/study notes:** National variant conflicts with strict ASCII assumptions in parser-like consumers.

## FILE: sources/base-system/glibc/iconvdata/testdata/JIS_C6220-1969-RO
- **Purpose:** Roman set used in old JIS contexts.
- **Important symbols/config:** Source appears ASCII-like.
- **Dependencies/integration:** Compared against UTF-8 expected remaps.
- **Risks/study notes:** Critical differences are few but semantically important (`\` and `~` positions).

## FILE: sources/base-system/glibc/iconvdata/testdata/JIS_C6220-1969-RO..UTF8
- **Purpose:** UTF-8 oracle for JIS Roman remapping.
- **Important symbols/config:** Notable remaps: `\→¥`, `~→‾`.
- **Dependencies/integration:** Validates locale-legacy Japanese Roman table in iconv.
- **Risks/study notes:** Frequent mojibake source in old Japanese text pipelines.

## FILE: sources/base-system/glibc/iconvdata/testdata/JIS_C6229-1984-B
- **Purpose:** JIS variant source sample with reduced punctuation subset.
- **Important symbols/config:** Lowercase line starts with spaces (missing `` ` `` mapping slot).
- **Dependencies/integration:** Pair with UTF-8 file for bracket/currency replacements.
- **Risks/study notes:** Sparse sample can hide unmapped positions outside shown table.

## FILE: sources/base-system/glibc/iconvdata/testdata/JIS_C6229-1984-B..UTF8
- **Purpose:** UTF-8 expectation for JIS C6229-1984-B.
- **Important symbols/config:** Brackets mapped to `〈` and `〉`, backslash-like position to `¥`.
- **Dependencies/integration:** Tests specialized JIS symbol substitutions.
- **Risks/study notes:** Angle bracket substitutions can break syntax-sensitive text processing.

## FILE: sources/base-system/glibc/iconvdata/testdata/JUS_I.B1.002
- **Purpose:** Legacy Yugoslav national variant source.
- **Important symbols/config:** ASCII-looking input grid.
- **Dependencies/integration:** Decoded against UTF-8 oracle for South Slavic diacritics.
- **Risks/study notes:** Visual ASCII similarity can mask locale-dependent behavior.

## FILE: sources/base-system/glibc/iconvdata/testdata/JUS_I.B1.002..UTF8
- **Purpose:** UTF-8 expected mapping for JUS variant.
- **Important symbols/config:** Contains `Ž/ž`, `Š/š`, `Đ/đ`, `Ć/ć`, `Č/č` at punctuation slots.
- **Dependencies/integration:** Guards national replacement table correctness.
- **Risks/study notes:** Case-pair consistency is essential; one-side-only mapping indicates table defects.

## FILE: sources/base-system/glibc/iconvdata/testdata/KOI-8
- **Purpose:** KOI-8 source fixture (older Cyrillic family).
- **Important symbols/config:** Upper half shown as replacement chars here.
- **Dependencies/integration:** Used to test KOI-8 decoding path.
- **Risks/study notes:** KOI variants differ significantly; name ambiguity (`KOI-8` vs `KOI8-R`) is risky.

## FILE: sources/base-system/glibc/iconvdata/testdata/KOI-8..UTF8
- **Purpose:** UTF-8 oracle for KOI-8 mapping.
- **Important symbols/config:** Shows lowercase Cyrillic before uppercase in high range.
- **Dependencies/integration:** Validates exact byte order/mapping, not just character set membership.
- **Risks/study notes:** Ordering differences are a common mismatch when reusing KOI8-R tables.

## FILE: sources/base-system/glibc/iconvdata/testdata/KOI8-R
- **Purpose:** KOI8-R source corpus.
- **Important symbols/config:** Full 8-bit table implied; rendering masks high bytes.
- **Dependencies/integration:** Paired with UTF-8 expected output including pseudographics and Cyrillic.
- **Risks/study notes:** KOI8-R includes box-drawing/punctuation in upper area; not pure alphabetic mapping.

## FILE: sources/base-system/glibc/iconvdata/testdata/KOI8-R..UTF8
- **Purpose:** UTF-8 oracle for KOI8-R.
- **Important symbols/config:** Includes box-drawing symbols, `Ё/ё`, `©`, then Cyrillic letters.
- **Dependencies/integration:** Exercises mixed-symbol + alphabet mapping fidelity.
- **Risks/study notes:** Distinguish printable graphics vs letters; substitution policies may differ per class.

## FILE: sources/base-system/glibc/iconvdata/testdata/KSC5636
- **Purpose:** KSC5636 single-byte source fixture.
- **Important symbols/config:** ASCII-like base.
- **Dependencies/integration:** Used with UTF-8 output to verify Korean national variant symbol slot.
- **Risks/study notes:** Minimal-delta tables can regress unnoticed without explicit fixtures like this.

## FILE: sources/base-system/glibc/iconvdata/testdata/KSC5636..UTF8
- **Purpose:** UTF-8 expected output for KSC5636.
- **Important symbols/config:** Backslash position maps to `₩`.
- **Dependencies/integration:** Guards Korean won-sign remap behavior.
- **Risks/study notes:** File/path parsing can break where `\` is expected as literal backslash.

## FILE: sources/base-system/glibc/iconvdata/testdata/MIK
- **Purpose:** Source fixture for MIK encoding.
- **Important symbols/config:** Contains full 8-bit space including DEL and high range.
- **Dependencies/integration:** Input for rich Cyrillic/symbol mapping test.
- **Risks/study notes:** Non-printables and high bytes require binary-safe handling.

## FILE: sources/base-system/glibc/iconvdata/testdata/MIK..UTF8
- **Purpose:** UTF-8 oracle for MIK.
- **Important symbols/config:** Maps to Cyrillic, box-drawing, shading blocks, and math/Greek symbols.
- **Dependencies/integration:** Broad-spectrum test for mixed repertoire decoding.
- **Risks/study notes:** Good canary for table corruption because it spans multiple symbol classes.

## FILE: sources/base-system/glibc/iconvdata/testdata/MSZ_7795.3
- **Purpose:** Source for Hungarian-related legacy set.
- **Important symbols/config:** ASCII-like base table.
- **Dependencies/integration:** Compared against UTF-8 variant with national letters and currency.
- **Risks/study notes:** National replacements concentrated in punctuation slots.

## FILE: sources/base-system/glibc/iconvdata/testdata/MSZ_7795.3..UTF8
- **Purpose:** UTF-8 expected mapping for MSZ_7795.3.
- **Important symbols/config:** Includes `¤`, accented vowels (`Á/á`, `É/é`, `Ö/ö`, `Ü/ü`), and `˝`.
- **Dependencies/integration:** Validates Hungarian diacritic table.
- **Risks/study notes:** Double-acute handling (`˝`) matters for correct Hungarian typography workflows.

## FILE: sources/base-system/glibc/iconvdata/testdata/NC_NC00-10
- **Purpose:** Source fixture for NC_NC00-10 (Spanish-oriented variant).
- **Important symbols/config:** ASCII form.
- **Dependencies/integration:** Pair-tested with UTF-8 expected substitutions.
- **Risks/study notes:** Several bracket/punctuation slots are repurposed.

## FILE: sources/base-system/glibc/iconvdata/testdata/NC_NC00-10..UTF8
- **Purpose:** UTF-8 oracle for NC_NC00-10.
- **Important symbols/config:** Includes `¤`, inverted punctuation `¡/¿`, `Ñ/ñ`, accents.
- **Dependencies/integration:** Confirms Latin national variant behavior for Iberian text.
- **Risks/study notes:** Parser contexts sensitive to `[` and `]` may fail after remapping.

## FILE: sources/base-system/glibc/iconvdata/testdata/NF_Z_62-010
- **Purpose:** Source fixture for French national variant NF_Z_62-010.
- **Important symbols/config:** ASCII grid source.
- **Dependencies/integration:** Converted against UTF-8 expectation containing French letters/symbols.
- **Risks/study notes:** Legacy French variants often differ slightly from later standards.

## FILE: sources/base-system/glibc/iconvdata/testdata/NF_Z_62-010..UTF8
- **Purpose:** UTF-8 expected output for NF_Z_62-010.
- **Important symbols/config:** `£`, `à`, `ç`, `§`, `µ`, `é/ù/è`, `°`.
- **Dependencies/integration:** Regression coverage for French-specific symbol placements.
- **Risks/study notes:** Includes both letters and symbol substitutions; both classes should be asserted.

## FILE: sources/base-system/glibc/iconvdata/testdata/NF_Z_62-010_1973
- **Purpose:** 1973 revision source fixture.
- **Important symbols/config:** ASCII-looking input baseline.
- **Dependencies/integration:** Compared with revision-specific UTF-8 mapping.
- **Risks/study notes:** Close similarity to non-1973 variant can conceal subtle differences.

## FILE: sources/base-system/glibc/iconvdata/testdata/NF_Z_62-010_1973..UTF8
- **Purpose:** UTF-8 oracle for NF_Z_62-010_1973.
- **Important symbols/config:** Similar French replacements, but not identical to non-1973 variant (e.g., backtick slot behavior).
- **Dependencies/integration:** Ensures revision-specific table selection in iconv aliases.
- **Risks/study notes:** Alias resolution bugs may silently map to wrong revision.

## FILE: sources/base-system/glibc/iconvdata/testdata/NS_4551-1
- **Purpose:** Source for Norwegian/Danish variant NS_4551-1.
- **Important symbols/config:** ASCII-like grid.
- **Dependencies/integration:** Used with UTF-8 output to validate Nordic substitutions.
- **Risks/study notes:** Small substitution set (`ÆØÅ` etc.) is easy to regress.

## FILE: sources/base-system/glibc/iconvdata/testdata/NS_4551-1..UTF8
- **Purpose:** UTF-8 expected mapping for NS_4551-1.
- **Important symbols/config:** `[` `\` `]` region maps to `Æ Ø Å`; lowercase equivalents and `‾`.
- **Dependencies/integration:** Verifies national variant transformation.
- **Risks/study notes:** Overlaps with other Scandinavian sets; exact symbol at `~`/`|` slots matters.

## FILE: sources/base-system/glibc/iconvdata/testdata/NS_4551-2
- **Purpose:** NS_4551-2 source fixture.
- **Important symbols/config:** ASCII baseline.
- **Dependencies/integration:** Validated via corresponding UTF-8 mapping file.
- **Risks/study notes:** Variant differs from `-1` in symbol slots; both needed to avoid accidental conflation.

## FILE: sources/base-system/glibc/iconvdata/testdata/NS_4551-2..UTF8
- **Purpose:** UTF-8 oracle for NS_4551-2.
- **Important symbols/config:** Includes `§`, `Æ Ø Å`, lowercase forms, and `|` at final slot.
- **Dependencies/integration:** Tests alternate Norwegian mapping profile.
- **Risks/study notes:** Pipe/backtick/tilde slot semantics are integration-sensitive for scripts/config files.

## FILE: sources/base-system/glibc/iconvdata/testdata/PT
- **Purpose:** Portuguese national variant source (`PT`).
- **Important symbols/config:** ASCII-like source.
- **Dependencies/integration:** Compared with UTF-8 expected replacements.
- **Risks/study notes:** National variants can alter punctuation significant to code/text parsers.

## FILE: sources/base-system/glibc/iconvdata/testdata/PT..UTF8
- **Purpose:** UTF-8 oracle for `PT`.
- **Important symbols/config:** `§`, `Ã/Ç/Õ` and lowercase, terminal `°`.
- **Dependencies/integration:** Ensures proper Portuguese-specific mapping.
- **Risks/study notes:** Upper/lowercase paired mapping should remain symmetrical.

## FILE: sources/base-system/glibc/iconvdata/testdata/PT2
- **Purpose:** Alternative Portuguese variant source.
- **Important symbols/config:** Same ASCII scaffold as `PT`.
- **Dependencies/integration:** Paired with `PT2..UTF8`.
- **Risks/study notes:** Differentiates subtle variant behavior (notably accent symbol placements).

## FILE: sources/base-system/glibc/iconvdata/testdata/PT2..UTF8
- **Purpose:** UTF-8 expected output for `PT2`.
- **Important symbols/config:** Uses acute accent at `@` slot, plus `Ã/Ç/Õ` and lowercase; ends with `~`.
- **Dependencies/integration:** Validates variant-specific substitutions distinct from `PT`.
- **Risks/study notes:** Alias mix-ups between `PT` and `PT2` are plausible and harmful.

## FILE: sources/base-system/glibc/iconvdata/testdata/SEN_850200_B
- **Purpose:** Swedish/Finnish style national variant source (profile B).
- **Important symbols/config:** ASCII baseline.
- **Dependencies/integration:** Decoded against UTF-8 with Nordic letters.
- **Risks/study notes:** Profile letters overlap with other Scandinavian sets; exact symbol map is key.

## FILE: sources/base-system/glibc/iconvdata/testdata/SEN_850200_B..UTF8
- **Purpose:** UTF-8 oracle for profile B.
- **Important symbols/config:** `¤`, `Ä/Ö/Å`, lowercase forms, and `‾`.
- **Dependencies/integration:** Confirms SEN profile B mapping table.
- **Risks/study notes:** Symbol at `~` slot differs across national variants.

## FILE: sources/base-system/glibc/iconvdata/testdata/SEN_850200_C
- **Purpose:** SEN profile C source fixture.
- **Important symbols/config:** ASCII source grid.
- **Dependencies/integration:** Used with UTF-8 profile C expectation.
- **Risks/study notes:** Must not reuse profile B table.

## FILE: sources/base-system/glibc/iconvdata/testdata/SEN_850200_C..UTF8
- **Purpose:** UTF-8 expected mapping for profile C.
- **Important symbols/config:** Adds `É/é` and `Ü/ü` alongside `Ä/Ö/Å`.
- **Dependencies/integration:** Tests country/profile-specific extension set.
- **Risks/study notes:** Distinguishing C from B requires these extra characters.

## FILE: sources/base-system/glibc/iconvdata/testdata/SHIFT_JISX0213
- **Purpose:** Massive source corpus for SHIFT_JISX0213 decoding.
- **Important symbols/config:** Contains multi-byte ranges; many bytes render as `�` here due non-UTF-8 display and corpus size.
- **Dependencies/integration:** Stress-tests Shift_JISX0213 state/multi-byte decoder against very broad repertoire.
- **Risks/study notes:** High risk area: byte-boundary errors, plane handling, vendor extensions, and invalid sequence policy.

## FILE: sources/base-system/glibc/iconvdata/testdata/SHIFT_JISX0213..UTF8
- **Purpose:** UTF-8 oracle for SHIFT_JISX0213 corpus.
- **Important symbols/config:** Extremely broad output: ASCII, kana, kanji, symbols, phonetics, compatibility chars, and many rare/CJK extension code points.
- **Dependencies/integration:** Canonical expected decode results for full-table regression testing.
- **Risks/study notes:** Normalization-sensitive characters and rare ideographs make this a prime regression detector for table drift.

## FILE: sources/base-system/glibc/iconvdata/testdata/TCVN-5712
- **Purpose:** Vietnamese legacy TCVN-5712 source fixture.
- **Important symbols/config:** Includes control region usage and extended letters; many rendered as `�` in this view.
- **Dependencies/integration:** Paired with UTF-8 mapping for Vietnamese diacritics and additional Latin Extended chars.
- **Risks/study notes:** Combining/ordering of Vietnamese diacritics is a common failure mode.

## FILE: sources/base-system/glibc/iconvdata/testdata/TCVN-5712..UTF8
- **Purpose:** UTF-8 oracle for TCVN-5712.
- **Important symbols/config:** Rich Vietnamese precomposed letters (tone + vowel marks), plus extended Latin blocks.
- **Dependencies/integration:** Validates accurate per-byte mapping into Unicode precomposed forms.
- **Risks/study notes:** Distinguish precomposed outputs from decomposed normalization forms during assertions.

## FILE: sources/base-system/glibc/iconvdata/testdata/TSCII
- **Purpose:** Source corpus for TSCII (Tamil single-byte legacy encoding).
- **Important symbols/config:** Visual mojibake in transcript due non-UTF-8 interpretation; repeated syllabic matrix structure.
- **Dependencies/integration:** Converted against UTF-8 Tamil expected output.
- **Risks/study notes:** TSCII has contextual composition patterns; naïve byte mapping may miss canonical Tamil sequence expectations.

## FILE: sources/base-system/glibc/iconvdata/testdata/TSCII..UTF8
- **Purpose:** UTF-8 oracle for TSCII.
- **Important symbols/config:** Systematic Tamil consonant/vowel combinations, `ஸ்ரீ`, and Grantha extensions (`ஜ/ஷ/ஸ/ஹ/க்ஷ` series).
- **Dependencies/integration:** Ensures full Tamil syllabic expansion and special cluster handling.
- **Risks/study notes:** Ordering of vowel signs and ligature-like sequences is critical.

## FILE: sources/base-system/glibc/iconvdata/testdata/UTF-7
- **Purpose:** UTF-7 encoded multilingual sample with edge-case trailer.
- **Important symbols/config:** Uses `+...-` shifted sequences; includes deliberate missing final newline and explicit comment describing state-flush test.
- **Dependencies/integration:** Tests UTF-7 decoder state machine and bit-buffer flush at EOF.
- **Risks/study notes:** Stateful decoding bugs often appear at shift boundaries and unterminated lines.

## FILE: sources/base-system/glibc/iconvdata/testdata/UTF-7-IMAP
- **Purpose:** UTF-7-IMAP variant encoded sample (mailbox encoding rules).
- **Important symbols/config:** Uses `&...-` shift syntax; inline checks for literal `&-` and `-` handling; missing final EOL intentional.
- **Dependencies/integration:** Validates IMAP modified UTF-7 parser behavior and escape handling.
- **Risks/study notes:** Confusing standard UTF-7 vs IMAP variant is a classic interoperability bug.

## FILE: sources/base-system/glibc/iconvdata/testdata/UTF-7-IMAP..UTF8
- **Purpose:** UTF-8 oracle for UTF-7-IMAP input.
- **Important symbols/config:** Multilingual language-name list plus explicit expected outputs for literal shift-char tests.
- **Dependencies/integration:** Reference output for decoder correctness including edge-case comments and final line behavior.
- **Risks/study notes:** Ensures decoder returns to initial state after shifted segments and at EOF.

## FILE: sources/base-system/glibc/iconvdata/testdata/UTF-7..UTF8
- **Purpose:** UTF-8 expected output for standard UTF-7 sample.
- **Important symbols/config:** Multilingual decoded names and terminal `A≢Α`; includes missing-EOL commentary.
- **Dependencies/integration:** Oracle for UTF-7 decoding and EOF state finalization.
- **Risks/study notes:** Final non-ASCII tail verifies residual-bit flushing behavior.

## FILE: sources/base-system/glibc/iconvdata/testdata/WINDOWS-1255
- **Purpose:** Windows-1255 (Hebrew) source fixture.
- **Important symbols/config:** Hebrew text appears as replacement glyphs in this display.
- **Dependencies/integration:** Paired with UTF-8 Hebrew expected text.
- **Risks/study notes:** Cantillation/niqqud and presentation forms can be mishandled if table or normalization assumptions are wrong.

## FILE: sources/base-system/glibc/iconvdata/testdata/WINDOWS-1255..UTF8
- **Purpose:** UTF-8 oracle for Windows-1255.
- **Important symbols/config:** Hebrew words with niqqud and presentation forms (Biblical-plagues list style content).
- **Dependencies/integration:** Checks correct mapping of Hebrew letters + combining marks.
- **Risks/study notes:** Visual rendering varies by font; assertions should be codepoint-based.

## FILE: sources/base-system/glibc/iconvdata/testdata/WINDOWS-1258
- **Purpose:** Windows-1258 (Vietnamese) source sample with EOF edge case.
- **Important symbols/config:** Contains explicit comment about missing final newline; mojibake shown for Vietnamese text.
- **Dependencies/integration:** Exercises decoder and EOF state reset on last unterminated line.
- **Risks/study notes:** Windows-1258 uses combining-style behavior for some diacritics; edge handling is fragile.

## FILE: sources/base-system/glibc/iconvdata/testdata/WINDOWS-1258..UTF8
- **Purpose:** UTF-8 oracle for Windows-1258.
- **Important symbols/config:** Expected clean string `Vietnamese (Tiếng Việt)\tChào bạn`, with same missing-EOL comment.
- **Dependencies/integration:** Confirms correct Vietnamese output and end-of-input flushing.
- **Risks/study notes:** Tab-preservation and no-EOL exactness are part of expected semantics.

## FILE: sources/base-system/glibc/iconvdata/testdata/alfabeta..UTF-16.BE
- **Purpose:** UTF-16BE encoded multilingual alphabet corpus.
- **Important symbols/config:** Contains Greek, Etruscan, Latin, Cyrillic, Gothic, Hebrew sections labeled inline.
- **Dependencies/integration:** Used as input/output counterpart in UTF-16 endianness conversion tests.
- **Risks/study notes:** Display looks garbled in plain UTF-8 view; verify via code units/BOM-aware readers.

## FILE: sources/base-system/glibc/iconvdata/testdata/alfabeta..UTF-16.LE
- **Purpose:** UTF-16LE version of same `alfabeta` corpus.
- **Important symbols/config:** Same script blocks, little-endian code unit ordering.
- **Dependencies/integration:** Endianness regression pair with UTF-16BE and UTF-8 variants.
- **Risks/study notes:** BE/LE confusion and surrogate handling for non-BMP scripts are key failure points.

## FILE: sources/base-system/glibc/iconvdata/testdata/alfabeta..UTF-32.BE
- **Purpose:** UTF-32BE encoded `alfabeta` corpus.
- **Important symbols/config:** Fixed 4-byte code units across mixed BMP/non-BMP scripts.
- **Dependencies/integration:** Tests UTF-32 decoder/encoder and endianness correctness.
- **Risks/study notes:** Byte-order mistakes are easy to detect due systematic corruption pattern.

## FILE: sources/base-system/glibc/iconvdata/testdata/alfabeta..UTF-32.LE
- **Purpose:** UTF-32LE variant of `alfabeta`.
- **Important symbols/config:** Same script sequence as other `alfabeta` forms, little-endian.
- **Dependencies/integration:** Cross-validates conversion among UTF-32LE/BE, UTF-16, UTF-8.
- **Risks/study notes:** Surrogate-free UTF-32 should map directly; mismatches indicate major pipeline defects.

## FILE: sources/base-system/glibc/iconvdata/testdata/alfabeta..UTF-8
- **Purpose:** Human-readable UTF-8 canonical corpus for multiple alphabets.
- **Important symbols/config:** Greek, Etruscan, Latin, Cyrillic, Gothic, Hebrew lines with script labels.
- **Dependencies/integration:** Serves as central oracle/reference across UTF-16/UTF-32 conversion tests.
- **Risks/study notes:** Includes non-BMP code points (Etruscan/Gothic), useful for surrogate-path validation.

## FILE: sources/base-system/glibc/iconvdata/testdata/suntzus
- **Purpose:** Large plain-text stress corpus (`Sun Tzu`, ASCII-heavy prose).
- **Important symbols/config:** Long multi-line English text with punctuation, numbering, spacing, and section headers.
- **Dependencies/integration:** Likely used for throughput/regression on long-stream conversion and newline handling.
- **Risks/study notes:** Valuable for catching buffer-boundary bugs, partial-line handling, and state reset across large inputs.

