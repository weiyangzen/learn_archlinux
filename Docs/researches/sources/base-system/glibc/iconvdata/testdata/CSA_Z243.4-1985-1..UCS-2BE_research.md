# Research: sources/base-system/glibc/iconvdata/testdata/CSA_Z243.4-1985-1..UCS-2BE

Source group: `group-002315-3f8542fbc2ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/iconvdata/testdata/ANSI_X3.4-1968`
- **Purpose:** ASCII (US-ASCII) printable set fixture for iconv regression tests.
- **Important symbols/config:** 0x20–0x7E printable grid only; no high-bit bytes.
- **Dependencies/integration:** Baseline source for many legacy 7-bit conversions.
- **Risks:** Any unintended edit (spacing/order) breaks byte-position assumptions.
- **Study notes:** Use as canonical “known-good” reference when comparing other charsets.

## `sources/base-system/glibc/iconvdata/testdata/BIG5HKSCS`
- **Purpose:** Raw BIG5-HKSCS test corpus (byte-oriented side) for Traditional Chinese/HKSCS mapping validation.
- **Important symbols/config:** Very large multibyte repertoire; snippet shows many replacement glyphs from display decoding.
- **Dependencies/integration:** Paired with `BIG5HKSCS..UTF8` to verify decode path and table completeness.
- **Risks:** File is encoding-sensitive; opening/saving in UTF-8 mode can corrupt original bytes.
- **Study notes:** Treat as opaque bytes; validate with iconv round-trips, not visual inspection.

## `sources/base-system/glibc/iconvdata/testdata/BIG5HKSCS..UTF8`
- **Purpose:** Expected Unicode output for BIG5-HKSCS decoding tests.
- **Important symbols/config:** Contains BMP + supplementary CJK, radicals, punctuation, kana, Cyrillic, Arabic, etc.
- **Dependencies/integration:** Golden output for source file `BIG5HKSCS`.
- **Risks:** Unicode normalization/editor substitutions can silently alter expected results.
- **Study notes:** Diff failures here usually indicate mapping table regressions, not parser logic.

## `sources/base-system/glibc/iconvdata/testdata/BRF`
- **Purpose:** BRF (Braille ASCII format) source mapping fixture.
- **Important symbols/config:** Limited ASCII symbol set arranged in BRF-specific code assignments.
- **Dependencies/integration:** Paired with `BRF..UTF8` for Braille pattern conversion checks.
- **Risks:** BRF is semantically positional; symbol swaps break interpretation.
- **Study notes:** Not generic ASCII meaning; characters represent Braille cells.

## `sources/base-system/glibc/iconvdata/testdata/BRF..UTF8`
- **Purpose:** Expected Unicode Braille patterns for BRF decoding.
- **Important symbols/config:** Uses U+2800 block (Braille Patterns) with specific BRF mappings.
- **Dependencies/integration:** Golden output for `BRF` tests.
- **Risks:** Font/rendering issues can hide incorrect code points.
- **Study notes:** Verify code points, not visual dot shape alone.

## `sources/base-system/glibc/iconvdata/testdata/BS_4730`
- **Purpose:** Source fixture for UK variant (BS 4730) mapping.
- **Important symbols/config:** ASCII-like grid prior to variant substitutions.
- **Dependencies/integration:** Compared against `BS_4730..UTF8`.
- **Risks:** Easy to confuse with pure ASCII due near-identical layout.
- **Study notes:** Differences are in specific code positions, not whole-table structure.

## `sources/base-system/glibc/iconvdata/testdata/BS_4730..UTF8`
- **Purpose:** Unicode expectation for BS 4730 decode.
- **Important symbols/config:** Notable substitutions include `£` and overline `‾` positions.
- **Dependencies/integration:** Golden file for `BS_4730`.
- **Risks:** Misplaced national variant symbols cause subtle locale regressions.
- **Study notes:** Check exact replacement slots rather than eyeballing “looks similar.”

## `sources/base-system/glibc/iconvdata/testdata/CP1250`
- **Purpose:** Windows-1250 source bytes fixture.
- **Important symbols/config:** 0x00–0xFF byte map; high half contains Central European characters.
- **Dependencies/integration:** Paired with `CP1250..UTF8`.
- **Risks:** Text viewers may show `�` for undecodable bytes, masking true content.
- **Study notes:** Always validate by byte values, not rendered glyphs.

## `sources/base-system/glibc/iconvdata/testdata/CP1250..UTF8`
- **Purpose:** Expected Unicode mapping for CP1250.
- **Important symbols/config:** Central European letters (`Ł`, `Š`, `Ő`, `Ű`, etc.) and punctuation (`„`, `…`, `™`).
- **Dependencies/integration:** Golden decode target for CP1250 tests.
- **Risks:** Confusion with ISO-8859-2 due overlap but not identical mappings.
- **Study notes:** Pay attention to C1 range (0x80–0x9F), where Windows pages diverge most.

## `sources/base-system/glibc/iconvdata/testdata/CP1251`
- **Purpose:** Windows-1251 source bytes fixture.
- **Important symbols/config:** Cyrillic-focused byte page with extra symbols.
- **Dependencies/integration:** Paired with `CP1251..UTF8`.
- **Risks:** Similarity to KOI8/ISO Cyrillic can lead to wrong table being tested.
- **Study notes:** Keep code-page identity explicit in test names and logs.

## `sources/base-system/glibc/iconvdata/testdata/CP1251..UTF8`
- **Purpose:** Expected Unicode mapping for CP1251 decode.
- **Important symbols/config:** Full Russian alphabet plus Ukrainian/Serbian extensions and symbols like `№`.
- **Dependencies/integration:** Golden output for CP1251.
- **Risks:** Small per-language letters (`Ґ`, `Ї`, `Љ`) are high-value regression indicators.
- **Study notes:** Use targeted asserts on distinctive non-Russian letters.

## `sources/base-system/glibc/iconvdata/testdata/CP1252`
- **Purpose:** Windows-1252 source fixture (Western Europe).
- **Important symbols/config:** High bytes include printable punctuation instead of C1 controls.
- **Dependencies/integration:** Paired with `CP1252..UTF8`.
- **Risks:** Often mistaken for ISO-8859-1; that mismatch causes mojibake.
- **Study notes:** Critical range is 0x80–0x9F (`€`, smart quotes, etc.).

## `sources/base-system/glibc/iconvdata/testdata/CP1252..UTF8`
- **Purpose:** Unicode expectation for CP1252.
- **Important symbols/config:** Distinctive chars `€`, `Œ/œ`, `Š/š`, `Ÿ`, smart punctuation.
- **Dependencies/integration:** Baseline for many legacy web/text decode paths.
- **Risks:** Missing one “smart quote” mapping breaks real-world text decoding.
- **Study notes:** This file is a common regression canary.

## `sources/base-system/glibc/iconvdata/testdata/CP1253`
- **Purpose:** Windows-1253 source fixture (Greek).
- **Important symbols/config:** Greek letter coverage plus punctuation/control-range mappings.
- **Dependencies/integration:** Paired with `CP1253..UTF8`.
- **Risks:** Gaps/unassigned slots in this page can be mishandled.
- **Study notes:** Track accented Greek capitals/smalls separately.

## `sources/base-system/glibc/iconvdata/testdata/CP1253..UTF8`
- **Purpose:** Expected Unicode output for CP1253.
- **Important symbols/config:** Greek alphabet + tonos/dialytika combinations and punctuation.
- **Dependencies/integration:** Golden decode reference for Greek Windows page.
- **Risks:** Combining-mark handling and legacy punctuation slots are fragile.
- **Study notes:** Confirm special slots like `΅`, `Ά`, `Ώ`.

## `sources/base-system/glibc/iconvdata/testdata/CP1254`
- **Purpose:** Windows-1254 source fixture (Turkish).
- **Important symbols/config:** Latin page with Turkish-specific substitutions.
- **Dependencies/integration:** Paired with `CP1254..UTF8`.
- **Risks:** Can be confused with CP1252 because only a few positions differ.
- **Study notes:** Turkish dotted/dotless I and G-breve are key checks.

## `sources/base-system/glibc/iconvdata/testdata/CP1254..UTF8`
- **Purpose:** Unicode expectation for CP1254.
- **Important symbols/config:** `Ğ/ğ`, `İ/ı`, `Ş/ş` among standard Western set.
- **Dependencies/integration:** Golden table for Turkish Windows decoding.
- **Risks:** I/i case-related chars frequently regress in locale work.
- **Study notes:** Validate those four letters first in failure triage.

## `sources/base-system/glibc/iconvdata/testdata/CP1255`
- **Purpose:** Windows-1255 source fixture (Hebrew).
- **Important symbols/config:** Hebrew letters + niqqud + bidi markers in high range.
- **Dependencies/integration:** Paired with `CP1255..UTF8`.
- **Risks:** Directionality controls may be lost by tools that strip “invisible” chars.
- **Study notes:** Preserve exact bytes and verify final two bidi marks.

## `sources/base-system/glibc/iconvdata/testdata/CP1255..UTF8`
- **Purpose:** Unicode expectation for CP1255 decode.
- **Important symbols/config:** Hebrew base letters, diacritics (`ְ`…`ֿ`), punctuation (`״`, `׳`), LRM/RLM.
- **Dependencies/integration:** Golden mapping for Hebrew tests.
- **Risks:** Editors may reorder or normalize combining marks.
- **Study notes:** Test canonical order expectations explicitly.

## `sources/base-system/glibc/iconvdata/testdata/CP1256`
- **Purpose:** Windows-1256 source fixture (Arabic).
- **Important symbols/config:** Arabic script + Persian/Urdu additions in single-byte page.
- **Dependencies/integration:** Paired with `CP1256..UTF8`.
- **Risks:** Rendering-only review is unreliable due shaping/context effects.
- **Study notes:** Verify by codepoint list, not displayed ligatures.

## `sources/base-system/glibc/iconvdata/testdata/CP1256..UTF8`
- **Purpose:** Unicode expectation for CP1256 decode.
- **Important symbols/config:** Arabic letters, punctuation (`، ؛ ؟`), extended letters (`پ چ ژ گ`), bidi marks.
- **Dependencies/integration:** Golden decode target for Arabic Windows page.
- **Risks:** High chance of regressions in non-Arabic extension letters.
- **Study notes:** Include extension-letter assertions in smoke tests.

## `sources/base-system/glibc/iconvdata/testdata/CP1257`
- **Purpose:** Windows-1257 source fixture (Baltic).
- **Important symbols/config:** Baltic diacritics and punctuation allocations.
- **Dependencies/integration:** Paired with `CP1257..UTF8`.
- **Risks:** Overlaps with CP1250/CP1252 can hide wrong-table selection bugs.
- **Study notes:** Use Baltic-specific letters to distinguish pages.

## `sources/base-system/glibc/iconvdata/testdata/CP1257..UTF8`
- **Purpose:** Unicode expectation for CP1257.
- **Important symbols/config:** Baltic letters (`Ā Ē Ģ Ķ Ļ Ņ Ū Ž`, etc.), `Ø/ø` slots.
- **Dependencies/integration:** Golden mapping for Baltic Windows decode.
- **Risks:** Some symbol positions are non-intuitive compared with other CP125x.
- **Study notes:** Check both uppercase and lowercase Baltic pairs.

## `sources/base-system/glibc/iconvdata/testdata/CP1258`
- **Purpose:** Windows-1258 source fixture (Vietnamese-capable Latin page).
- **Important symbols/config:** Base Latin + tone/diacritic marks used in composition.
- **Dependencies/integration:** Paired with `CP1258..UTF8`.
- **Risks:** Combining-mark sequencing issues can break Vietnamese rendering.
- **Study notes:** Distinguish precomposed letters vs combining accents.

## `sources/base-system/glibc/iconvdata/testdata/CP1258..UTF8`
- **Purpose:** Unicode expectation for CP1258 decode.
- **Important symbols/config:** `Ă/ă`, `Ơ/ơ`, `Ư/ư`, combining grave/hook/dot/tilde marks, `₫`.
- **Dependencies/integration:** Golden mapping for Vietnamese Windows page.
- **Risks:** Normalization-sensitive comparisons may fail if composed/decomposed mismatch.
- **Study notes:** Keep tests normalization-aware but byte-strict for iconv mapping.

## `sources/base-system/glibc/iconvdata/testdata/CP770`
- **Purpose:** Legacy DOS Baltic page source fixture.
- **Important symbols/config:** Single-byte 8-bit map with box-drawing region.
- **Dependencies/integration:** Paired with `CP770..UTF8`.
- **Risks:** Terminal/codepage assumptions can corrupt non-ASCII bytes.
- **Study notes:** Includes control-like position where display may differ (`0x7F` shown as non-DEL glyph).

## `sources/base-system/glibc/iconvdata/testdata/CP770..UTF8`
- **Purpose:** Unicode expectation for CP770 decode.
- **Important symbols/config:** Baltic letters + box-drawing + math symbols.
- **Dependencies/integration:** Golden map used to validate DOS code page conversion.
- **Risks:** Box-drawing chars often broken by font fallback, hiding incorrect code points.
- **Study notes:** Validate by codepoint identity for line-art symbols.

## `sources/base-system/glibc/iconvdata/testdata/CP771`
- **Purpose:** DOS Cyrillic/Baltic hybrid source fixture.
- **Important symbols/config:** Byte map containing Cyrillic + pseudographics.
- **Dependencies/integration:** Paired with `CP771..UTF8`.
- **Risks:** Easy to mix with nearby DOS pages (772/866 variants).
- **Study notes:** Table-specific placement, not script presence, determines correctness.

## `sources/base-system/glibc/iconvdata/testdata/CP771..UTF8`
- **Purpose:** Expected Unicode decode for CP771.
- **Important symbols/config:** Upper/lower Cyrillic blocks, box drawing, and Baltic letters.
- **Dependencies/integration:** Golden output for CP771 conversion path.
- **Risks:** Mixed-script rows make partial-diff debugging noisy.
- **Study notes:** Anchor checks on sentinel characters per block.

## `sources/base-system/glibc/iconvdata/testdata/CP772`
- **Purpose:** DOS code page source fixture (variant with Cyrillic + Baltic/pseudographics).
- **Important symbols/config:** Single-byte table data.
- **Dependencies/integration:** Paired with `CP772..UTF8`.
- **Risks:** Similarity to CP771/773 invites accidental cross-wiring.
- **Study notes:** Keep per-page fingerprint tests.

## `sources/base-system/glibc/iconvdata/testdata/CP772..UTF8`
- **Purpose:** Expected Unicode mapping for CP772.
- **Important symbols/config:** Cyrillic + box drawing + Baltic letters + punctuation symbols.
- **Dependencies/integration:** Golden decode table for CP772.
- **Risks:** Special symbols (`„`, `“`, math signs) can be mapped incorrectly if copied from another page.
- **Study notes:** Compare against CP771/773 diffs to isolate wrong-page usage.

## `sources/base-system/glibc/iconvdata/testdata/CP773`
- **Purpose:** DOS Baltic source fixture.
- **Important symbols/config:** Byte page with Baltic emphasis and DOS graphics.
- **Dependencies/integration:** Paired with `CP773..UTF8`.
- **Risks:** Confusable with CP775-family style mappings.
- **Study notes:** Use Baltic letters with ogonek/caron as discriminators.

## `sources/base-system/glibc/iconvdata/testdata/CP773..UTF8`
- **Purpose:** Expected Unicode output for CP773.
- **Important symbols/config:** Latvian/Lithuanian letters, box-drawing set, math block.
- **Dependencies/integration:** Golden mapping for CP773 decode.
- **Risks:** Apostrophe-like punctuation slot (`’`) and currency/symbol slots are regression-prone.
- **Study notes:** Validate both alphabetic and pseudographic regions.

## `sources/base-system/glibc/iconvdata/testdata/CP774`
- **Purpose:** DOS Baltic/Turkic-region source fixture.
- **Important symbols/config:** Extended bytes represent mixed Latin diacritics and symbols.
- **Dependencies/integration:** Paired with `CP774..UTF8`.
- **Risks:** Regional variants of DOS pages are often mislabeled in downstream docs.
- **Study notes:** Keep fixture name authoritative; avoid alias assumptions.

## `sources/base-system/glibc/iconvdata/testdata/CP774..UTF8`
- **Purpose:** Expected Unicode mapping for CP774.
- **Important symbols/config:** Western accented letters + Baltic set + pseudographics + Greek/math block.
- **Dependencies/integration:** Golden decode target for CP774.
- **Risks:** Multi-script high range increases chance of partial table corruption.
- **Study notes:** Spot-check one symbol from each sub-block.

## `sources/base-system/glibc/iconvdata/testdata/CSA_Z243.4-1985-1`
- **Purpose:** Canadian national variant source fixture (7-bit style grid).
- **Important symbols/config:** ASCII-like printable table.
- **Dependencies/integration:** Paired with UCS-2BE expected output file.
- **Risks:** Variant-specific substitutions are easy to miss in plain text view.
- **Study notes:** Interpretation depends on paired Unicode output.

## `sources/base-system/glibc/iconvdata/testdata/CSA_Z243.4-1985-1..UCS-2BE`
- **Purpose:** Expected decode output encoded in UCS-2 big-endian bytes.
- **Important symbols/config:** Shows 2-byte code units; includes replacement markers for non-ASCII variant slots.
- **Dependencies/integration:** Golden output for `CSA_Z243.4-1985-1`.
- **Risks:** Endianness and NUL bytes make normal text editors unsafe.
- **Study notes:** Treat as binary test vector, not human-edited text.

## `sources/base-system/glibc/iconvdata/testdata/CSA_Z243.4-1985-2`
- **Purpose:** Second CSA variant source fixture.
- **Important symbols/config:** Same visible 7-bit layout as variant -1.
- **Dependencies/integration:** Paired with UCS4 expected output.
- **Risks:** Visual similarity can hide variant-specific mapping behavior.
- **Study notes:** Differences appear only in conversion expectations.

## `sources/base-system/glibc/iconvdata/testdata/CSA_Z243.4-1985-2..UCS4`
- **Purpose:** Expected decode output in 4-byte UCS-4 units.
- **Important symbols/config:** 32-bit code units with explicit NUL padding.
- **Dependencies/integration:** Golden output for `CSA_Z243.4-1985-2`.
- **Risks:** Tools may trim NULs or reinterpret as UTF-32 text incorrectly.
- **Study notes:** Verify byte-for-byte including endian/order.

## `sources/base-system/glibc/iconvdata/testdata/DIN_66003`
- **Purpose:** German national variant source fixture.
- **Important symbols/config:** ASCII-like source before variant substitutions.
- **Dependencies/integration:** Paired with `DIN_66003..UTF8`.
- **Risks:** Mistaking it for pure ASCII misses locale differences.
- **Study notes:** National variant behavior centers on punctuation-letter slots.

## `sources/base-system/glibc/iconvdata/testdata/DIN_66003..UTF8`
- **Purpose:** Unicode expectation for DIN 66003 decode.
- **Important symbols/config:** German replacements (`§`, `ÄÖÜ`, `äöü`, `ß`) in ASCII-adjacent positions.
- **Dependencies/integration:** Golden output for DIN tests.
- **Risks:** These slot shifts can break legacy terminal/text workflows.
- **Study notes:** Compare directly against ASCII to see exact deltas.

## `sources/base-system/glibc/iconvdata/testdata/DS_2089`
- **Purpose:** Danish/Norwegian variant source fixture.
- **Important symbols/config:** ASCII-like printable set.
- **Dependencies/integration:** Paired with `DS_2089..UTF8`.
- **Risks:** Tiny symbol differences can be overlooked during review.
- **Study notes:** Keep national variants in dedicated tests (as here).

## `sources/base-system/glibc/iconvdata/testdata/DS_2089..UTF8`
- **Purpose:** Unicode expectation for DS 2089 decode.
- **Important symbols/config:** `Æ Ø Å` and lowercase variants in expected slots.
- **Dependencies/integration:** Golden mapping for Scandinavian variant handling.
- **Risks:** Misassignment of `Å/Æ/Ø` ordering is a common legacy bug.
- **Study notes:** Validate both case rows.

## `sources/base-system/glibc/iconvdata/testdata/ES`
- **Purpose:** Spanish national variant source fixture.
- **Important symbols/config:** ASCII-like source grid.
- **Dependencies/integration:** Paired with `ES..UTF8`.
- **Risks:** Similarity to `ES2` may cause wrong fixture pairing.
- **Study notes:** Must be interpreted with its specific expected file.

## `sources/base-system/glibc/iconvdata/testdata/ES..UTF8`
- **Purpose:** Unicode expectation for one Spanish variant.
- **Important symbols/config:** Includes `£`, `§`, inverted punctuation, `Ñ/ñ`, `ç`, degree sign.
- **Dependencies/integration:** Golden output for `ES`.
- **Risks:** Variant-specific punctuation positions differ from other Iberian sets.
- **Study notes:** Check row-by-row with `ES2..UTF8` to avoid conflation.

## `sources/base-system/glibc/iconvdata/testdata/ES2`
- **Purpose:** Alternate Spanish source fixture.
- **Important symbols/config:** Same visible source grid as `ES`.
- **Dependencies/integration:** Paired with `ES2..UTF8`.
- **Risks:** Wrong expected-file linkage gives misleading failures.
- **Study notes:** Variant identity comes from mapped output, not source text.

## `sources/base-system/glibc/iconvdata/testdata/ES2..UTF8`
- **Purpose:** Unicode expectation for second Spanish variant.
- **Important symbols/config:** Distinct symbols (`•`, `Ç`, acute/diaeresis marks) and Spanish letters/punctuation.
- **Dependencies/integration:** Golden decode target for `ES2`.
- **Risks:** Close-but-not-equal to `ES..UTF8`; easy to regress by copy/paste.
- **Study notes:** Maintain explicit fixture pair naming in tests.

## `sources/base-system/glibc/iconvdata/testdata/EUC-CN`
- **Purpose:** Raw EUC-CN source corpus for GB2312/EUC-CN decoding validation.
- **Important symbols/config:** Huge multibyte dataset; snippet display shows undecodable placeholders.
- **Dependencies/integration:** Paired with `EUC-CN..UTF8`.
- **Risks:** Any encoding conversion by editor/tooling can destroy byte structure.
- **Study notes:** Handle as binary-ish reference; compare via iconv output diffs.

## `sources/base-system/glibc/iconvdata/testdata/EUC-CN..UTF8`
- **Purpose:** Expected Unicode expansion for EUC-CN source.
- **Important symbols/config:** Very broad repertoire: Chinese ideographs, punctuation, kana, Greek/Cyrillic, box drawing, symbols.
- **Dependencies/integration:** Golden decode output for EUC-CN.
- **Risks:** Massive table means small accidental edits are hard to notice.
- **Study notes:** Use chunked/hash-based verification in addition to visual diff.

## `sources/base-system/glibc/iconvdata/testdata/EUC-JISX0213`
- **Purpose:** Raw EUC-JISX0213 source corpus for Japanese multibyte mapping tests.
- **Important symbols/config:** Contains ASCII lead plus extensive multibyte zones (shown as placeholders in prompt).
- **Dependencies/integration:** Validates JIS X 0213 decode paths/tables in iconvdata.
- **Risks:** Extremely sensitive to byte integrity and plane/row boundaries.
- **Study notes:** Best analyzed with dedicated encoding-aware tools; plain-text view is insufficient.

