# Research: sources/base-system/glibc/iconvdata/ibm866nav.c

Source group: `group-002305-0e76095e336a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/ibm1160.h`
- Purpose: Static mapping tables for IBM1160 (8-bit charset) to/from UCS-4.
- Important symbols/config: `to_ucs4[256]`, `from_idx[]`, `from_ucs4[]`; includes Thai block (`U+0E01..U+0E5B`) plus EBCDIC-style controls/punctuation and `U+20AC`.
- Dependencies/integration/risks/study notes: Consumed by `8bit-gap.c` converters; has duplicate/reused Unicode mappings (non-bijective reverse cases) and zero entries in reverse table indicating non-representable code points.

### `sources/base-system/glibc/iconvdata/ibm1161.c`
- Purpose: Declares glibc gconv module for IBM1161.
- Important symbols/config: `TABLES <ibm1161.h>`, `CHARSET_NAME "IBM1161//"`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; behavior for undefined bytes depends on hole handling and gconv error mode.

### `sources/base-system/glibc/iconvdata/ibm1161.h`
- Purpose: Bidirectional tables for IBM1161.
- Important symbols/config: ASCII-like `0x00..0x7f` with Thai at `0xa0..0xfb`, Euro at `0xde`; `from_idx` ranges cover ASCII/Latin/Thai/Euro.
- Dependencies/integration/risks/study notes: Reverse table has explicit `0x00` gaps for unmappable points; watch for duplicated Thai vowel/tone mappings reducing round-trip guarantees.

### `sources/base-system/glibc/iconvdata/ibm1162.c`
- Purpose: Converter wrapper for IBM1162.
- Important symbols/config: `TABLES <ibm1162.h>`, `CHARSET_NAME "IBM1162//"`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Routed through `8bit-gap.c`; undefined entries produce illegal/irreversible conversion paths.

### `sources/base-system/glibc/iconvdata/ibm1162.h`
- Purpose: Mapping tables for IBM1162.
- Important symbols/config: Mostly ASCII/controls plus Thai and selected punctuation (`U+2013/U+2014/U+2018..U+201D/U+2022/U+2026`) and Euro.
- Dependencies/integration/risks/study notes: Sparse non-Thai high-byte region creates hole-heavy reverse mapping; compare with `ibm1161/9030` for Thai-variant differences.

### `sources/base-system/glibc/iconvdata/ibm1163.c`
- Purpose: Converter wrapper for IBM1163.
- Important symbols/config: `TABLES <ibm1163.h>`, `CHARSET_NAME "IBM1163//"`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; full 256-byte domain reduces illegal-byte risk on source side.

### `sources/base-system/glibc/iconvdata/ibm1163.h`
- Purpose: Full IBM1163 conversion tables.
- Important symbols/config: Latin-1-like base plus Vietnamese-specific letters (`U+0102/0103/0110/0111/01A0/01A1/01AF/01B0`), combining marks (`U+0300/0301/0303/0309/0323`), and `U+20AB`.
- Dependencies/integration/risks/study notes: Multiple composed/decomposed relationships mean reverse conversion may pick single-byte fallback and lose canonical equivalence.

### `sources/base-system/glibc/iconvdata/ibm1164.c`
- Purpose: Converter wrapper for IBM1164.
- Important symbols/config: `TABLES <ibm1164.h>`, `CHARSET_NAME "IBM1164//"`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; full-byte coverage but semantic ambiguity remains from duplicate/compatibility mappings.

### `sources/base-system/glibc/iconvdata/ibm1164.h`
- Purpose: IBM1164 tables (EBCDIC-layout style with Vietnamese/Latin extensions).
- Important symbols/config: Dense custom mapping including Vietnamese letters/tones, `U+20AB`, `U+20AC`, and combining marks.
- Dependencies/integration/risks/study notes: Reverse table has many `0x00` non-mappable points and repeated Unicode targets; round-trip stability is charset-dependent.

### `sources/base-system/glibc/iconvdata/ibm1166.c`
- Purpose: Converter wrapper for IBM1166.
- Important symbols/config: `TABLES <ibm1166.h>`, `CHARSET_NAME "IBM1166//"`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; complete byte definition avoids undefined input bytes.

### `sources/base-system/glibc/iconvdata/ibm1166.h`
- Purpose: IBM1166 mapping tables (Cyrillic/Kazakh-focused).
- Important symbols/config: Includes Cyrillic core and extended letters (`U+0492/0493/049A/049B/04A2/04A3/...`) plus Euro and numero sign.
- Dependencies/integration/risks/study notes: Good for legacy Turkic Cyrillic data; verify variant-letter coverage when comparing to `ibm866/5347/1167`.

### `sources/base-system/glibc/iconvdata/ibm1167.c`
- Purpose: Converter wrapper for IBM1167.
- Important symbols/config: `TABLES <ibm1167.h>`, `CHARSET_NAME "IBM1167//"`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; full coverage with mixed script/symbol planes.

### `sources/base-system/glibc/iconvdata/ibm1167.h`
- Purpose: IBM1167 tables combining Cyrillic with box-drawing/block symbols.
- Important symbols/config: `U+2500..U+2593` graphics, quote/typography symbols, and Cyrillic upper/lowercase.
- Dependencies/integration/risks/study notes: Terminal art compatibility is strong; rendering mismatches likely in non-monospaced/Unicode-incomplete environments.

### `sources/base-system/glibc/iconvdata/ibm12712.c`
- Purpose: Converter wrapper for IBM12712.
- Important symbols/config: `TABLES <ibm12712.h>`, `CHARSET_NAME "IBM12712//"`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; holes and control-like code points require strict error handling in pipelines.

### `sources/base-system/glibc/iconvdata/ibm12712.h`
- Purpose: IBM12712 mapping tables (Hebrew-centric).
- Important symbols/config: Hebrew letters `U+05D0..U+05EA`, shekel/euro, bidi controls (`U+202A..U+202E`, `U+200E/U+200F`), punctuation.
- Dependencies/integration/risks/study notes: Bidi control characters are a security/visibility risk in text processing; audit display/log layers.

### `sources/base-system/glibc/iconvdata/ibm1364.c`
- Purpose: Core reusable stateful converter engine for IBM13xx mixed SBCS/DBCS charsets.
- Important symbols/config: Shift control (`SI=0x0F`, `SO=0x0E`), state bit enum `sb/db`, macros for table indirection (`SB_TO_UCS4`, `DB_TO_UCS4...`), optional combined-character support via `HAS_COMBINED`.
- Dependencies/integration/risks/study notes: Includes `iconv/loop.c` and `iconv/skeleton.c`; handles pending UCS-4 in state, partial input/output boundaries, and illegal sequences. Main risk is state desync around shift bytes and combined-sequence edge cases.

### `sources/base-system/glibc/iconvdata/ibm1371.c`
- Purpose: Instantiates `ibm1364.c` for IBM1371.
- Important symbols/config: Defines charset-specific macro bindings and `UCS_LIMIT 0xffff`, then `#include "ibm1364.c"`.
- Dependencies/integration/risks/study notes: Integration is macro-driven code generation; correctness depends entirely on matching symbol tables in `ibm1371.h`.

### `sources/base-system/glibc/iconvdata/ibm1388.c`
- Purpose: Instantiates stateful IBM1364 engine for IBM1388.
- Important symbols/config: Sets `DATA_HEADER`, loop names, table symbol aliases, `UCS_LIMIT 0xffff`.
- Dependencies/integration/risks/study notes: Same stateful shift semantics as `ibm1364.c`; verify DBCS table completeness for round-trip paths.

### `sources/base-system/glibc/iconvdata/ibm1390.c`
- Purpose: IBM1390 instantiation of `ibm1364.c` with combined-character handling.
- Important symbols/config: Adds `DB_TO_UCS4_COMB`, `UCS4_COMB_TO_DB`, `UCS_LIMIT 0xffffffff`.
- Dependencies/integration/risks/study notes: Supports decomposed multi-UCS output/input matching; risk is normalization-sensitive behavior and partial-combination boundaries.

### `sources/base-system/glibc/iconvdata/ibm1399.c`
- Purpose: IBM1399 instantiation of `ibm1364.c` with combined mappings.
- Important symbols/config: Same macro pattern as IBM1390 (`...COMB...`, `UCS_LIMIT 0xffffffff`).
- Dependencies/integration/risks/study notes: Shares state machine complexity and combined-sequence risks; compare table differences, not code logic.

### `sources/base-system/glibc/iconvdata/ibm16804.c`
- Purpose: Converter wrapper for IBM16804.
- Important symbols/config: `TABLES <ibm16804.h>`, `CHARSET_NAME "IBM16804//"`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; Arabic shaping/holes require careful fallback policy.

### `sources/base-system/glibc/iconvdata/ibm16804.h`
- Purpose: IBM16804 mapping tables (Arabic-focused with presentation forms).
- Important symbols/config: Arabic letters, Arabic-Indic digits, punctuation, zero-width space (`U+200B`), many `U+FE7x..U+FEFC` presentation forms, Euro.
- Dependencies/integration/risks/study notes: Presentation-form usage can break normalization/search; reverse mapping has duplicates and sparse holes.

### `sources/base-system/glibc/iconvdata/ibm256.c`
- Purpose: Wrapper for IBM256 converter.
- Important symbols/config: `TABLES <ibm256.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: `8bit-gap.c` integration; study companion header for exact repertoire and hole pattern.

### `sources/base-system/glibc/iconvdata/ibm273.c`
- Purpose: Wrapper for IBM273 converter.
- Important symbols/config: `TABLES <ibm273.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte domain via `8bit-gap.c`; mapping semantics reside in header.

### `sources/base-system/glibc/iconvdata/ibm274.c`
- Purpose: Wrapper for IBM274 converter using generic 8-bit template.
- Important symbols/config: Direct `#include <ibm274.h>`, `HAS_HOLES 1`, includes `8bit-generic.c`.
- Dependencies/integration/risks/study notes: Uses generic conversion path rather than gap-indexed helper; performance/structure differs from `8bit-gap.c` family.

### `sources/base-system/glibc/iconvdata/ibm275.c`
- Purpose: IBM275 generic wrapper.
- Important symbols/config: Includes `ibm275.h`, sets `CHARSET_NAME`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Built on `8bit-generic.c`; hole behavior driven by header tables.

### `sources/base-system/glibc/iconvdata/ibm277.c`
- Purpose: IBM277 wrapper.
- Important symbols/config: `TABLES <ibm277.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; full domain, no undefined bytes.

### `sources/base-system/glibc/iconvdata/ibm278.c`
- Purpose: IBM278 wrapper.
- Important symbols/config: `TABLES <ibm278.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: `8bit-gap.c`-based; confirm header for national variant differences.

### `sources/base-system/glibc/iconvdata/ibm280.c`
- Purpose: IBM280 wrapper.
- Important symbols/config: `TABLES <ibm280.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Same integration pattern as neighboring EBCDIC sets.

### `sources/base-system/glibc/iconvdata/ibm281.c`
- Purpose: IBM281 wrapper.
- Important symbols/config: `TABLES <ibm281.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Hole-aware conversion through `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm284.c`
- Purpose: IBM284 wrapper.
- Important symbols/config: `TABLES <ibm284.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full 256-byte mapping via `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm285.c`
- Purpose: IBM285 wrapper.
- Important symbols/config: `TABLES <ibm285.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Undefined input bytes possible; check header if strict round-trip is required.

### `sources/base-system/glibc/iconvdata/ibm290.c`
- Purpose: IBM290 wrapper.
- Important symbols/config: `TABLES <ibm290.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; likely Kana/Japanese EBCDIC variant, so validate repertoire before use.

### `sources/base-system/glibc/iconvdata/ibm297.c`
- Purpose: IBM297 wrapper.
- Important symbols/config: `TABLES <ibm297.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte mapping through `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm420.c`
- Purpose: IBM420 wrapper.
- Important symbols/config: `TABLES <ibm420.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Arabic legacy set; hole behavior and bidi implications depend on header details.

### `sources/base-system/glibc/iconvdata/ibm423.c`
- Purpose: IBM423 generic wrapper.
- Important symbols/config: Includes `ibm423.h`, `HAS_HOLES 1`, uses `8bit-generic.c`.
- Dependencies/integration/risks/study notes: Generic template; inspect table for coverage and duplicates.

### `sources/base-system/glibc/iconvdata/ibm424.c`
- Purpose: IBM424 wrapper.
- Important symbols/config: `TABLES <ibm424.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Hebrew EBCDIC family member; hole and bidi/punctuation behavior from header.

### `sources/base-system/glibc/iconvdata/ibm437.c`
- Purpose: IBM437 wrapper.
- Important symbols/config: `TABLES <ibm437.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: DOS code page with full-byte coverage; graphics-character interpretation is font-sensitive.

### `sources/base-system/glibc/iconvdata/ibm4517.c`
- Purpose: IBM4517 wrapper.
- Important symbols/config: `TABLES <ibm4517.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; shaped Arabic forms imply normalization caveats.

### `sources/base-system/glibc/iconvdata/ibm4517.h`
- Purpose: IBM4517 mapping tables (Arabic presentation-form-heavy).
- Important symbols/config: Extensive `U+FE7x..U+FEFx` usage, Arabic punctuation, Latin/EBCDIC punctuation mix.
- Dependencies/integration/risks/study notes: High compatibility with shaped legacy text but poor for modern canonical Arabic storage/search.

### `sources/base-system/glibc/iconvdata/ibm4899.c`
- Purpose: IBM4899 wrapper.
- Important symbols/config: `TABLES <ibm4899.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: `8bit-gap.c`; sparse repertoire means many irreversibles.

### `sources/base-system/glibc/iconvdata/ibm4899.h`
- Purpose: IBM4899 sparse Hebrew/EBCDIC-style tables.
- Important symbols/config: Hebrew letters at selected ranges, Euro and shekel, bidi controls (`U+200E/200F`, `U+202A..202E`), many undefined bytes.
- Dependencies/integration/risks/study notes: Very non-dense mapping; strong risk of conversion failures on arbitrary bytes.

### `sources/base-system/glibc/iconvdata/ibm4909.c`
- Purpose: IBM4909 wrapper.
- Important symbols/config: `TABLES <ibm4909.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: `8bit-gap.c`; coverage is large but not total in high-byte plane.

### `sources/base-system/glibc/iconvdata/ibm4909.h`
- Purpose: IBM4909 tables (Greek-focused, cp1253-like extension on full C0/C1 layout).
- Important symbols/config: Greek upper/lowercase and tonos forms (`U+0385..U+03CE`), Euro, quote/dash symbols.
- Dependencies/integration/risks/study notes: Some Greek code points absent (`0x00` reverse slots); round-trip not guaranteed for full Greek Unicode.

### `sources/base-system/glibc/iconvdata/ibm500.c`
- Purpose: IBM500 generic wrapper.
- Important symbols/config: Includes `ibm500.h`, `HAS_HOLES 1`, uses `8bit-generic.c`.
- Dependencies/integration/risks/study notes: EBCDIC family conversion; undefined bytes possible.

### `sources/base-system/glibc/iconvdata/ibm5347.c`
- Purpose: IBM5347 wrapper.
- Important symbols/config: `TABLES <ibm5347.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: `8bit-gap.c`; complete byte coverage for source decoding.

### `sources/base-system/glibc/iconvdata/ibm5347.h`
- Purpose: IBM5347 full mapping tables (Cyrillic with Windows-like punctuation zone).
- Important symbols/config: Cyrillic block plus symbols (`U+201A/201E/...`, Euro, `U+0490/0491`, `U+2116`).
- Dependencies/integration/risks/study notes: Good interchange with Slavic legacy data; punctuation/typography mappings can differ from `ibm866`.

### `sources/base-system/glibc/iconvdata/ibm803.c`
- Purpose: IBM803 wrapper.
- Important symbols/config: `TABLES <ibm803.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: `8bit-gap.c`; sparse Hebrew mapping requires validation before migration.

### `sources/base-system/glibc/iconvdata/ibm803.h`
- Purpose: IBM803 sparse Hebrew table set.
- Important symbols/config: Hebrew alphabet plus ASCII/punctuation core; many upper-half bytes intentionally undefined.
- Dependencies/integration/risks/study notes: High hole density means frequent illegal-input hits on arbitrary legacy bytes.

### `sources/base-system/glibc/iconvdata/ibm850.c`
- Purpose: IBM850 wrapper.
- Important symbols/config: `TABLES <ibm850.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: DOS multilingual code page path through `8bit-gap.c`; check header for exact symbol/line-art set.

### `sources/base-system/glibc/iconvdata/ibm851.c`
- Purpose: IBM851 wrapper.
- Important symbols/config: `TABLES <ibm851.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Greek DOS variant; hole handling applies.

### `sources/base-system/glibc/iconvdata/ibm852.c`
- Purpose: IBM852 wrapper.
- Important symbols/config: `TABLES <ibm852.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Central European DOS set; verify non-bijective accents.

### `sources/base-system/glibc/iconvdata/ibm855.c`
- Purpose: IBM855 wrapper.
- Important symbols/config: `TABLES <ibm855.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Cyrillic DOS mapping; compatibility differs from `ibm866`.

### `sources/base-system/glibc/iconvdata/ibm856.c`
- Purpose: IBM856 wrapper.
- Important symbols/config: `TABLES <ibm856.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Hebrew DOS set through `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm856.h`
- Purpose: IBM856 full tables with Hebrew letters and box-drawing/symbol extensions.
- Important symbols/config: Hebrew `U+05D0..U+05EA`, many line-art characters, math/symbol points, sparse high-byte holes.
- Dependencies/integration/risks/study notes: Useful for DOS UI recovery; rendering may degrade in proportional fonts and Unicode normalization workflows.

### `sources/base-system/glibc/iconvdata/ibm857.c`
- Purpose: IBM857 wrapper.
- Important symbols/config: `TABLES <ibm857.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Turkish DOS variant; hole and round-trip caveats apply.

### `sources/base-system/glibc/iconvdata/ibm858.c`
- Purpose: IBM858 wrapper.
- Important symbols/config: `TABLES <ibm858.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: IBM850-derived with Euro substitution; verify compatibility with strict CP850 expectations.

### `sources/base-system/glibc/iconvdata/ibm860.c`
- Purpose: IBM860 wrapper.
- Important symbols/config: `TABLES <ibm860.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Portuguese DOS code page; holes may affect obscure symbols.

### `sources/base-system/glibc/iconvdata/ibm861.c`
- Purpose: IBM861 wrapper.
- Important symbols/config: `TABLES <ibm861.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte Icelandic DOS set in `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm862.c`
- Purpose: IBM862 wrapper.
- Important symbols/config: `TABLES <ibm862.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte DOS Hebrew variant; distinct from sparse IBM803/4899.

### `sources/base-system/glibc/iconvdata/ibm863.c`
- Purpose: IBM863 wrapper.
- Important symbols/config: `TABLES <ibm863.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte Canadian French DOS page.

### `sources/base-system/glibc/iconvdata/ibm864.c`
- Purpose: IBM864 wrapper.
- Important symbols/config: `TABLES <ibm864.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Arabic DOS set; likely mixed presentation forms and holes.

### `sources/base-system/glibc/iconvdata/ibm865.c`
- Purpose: IBM865 wrapper.
- Important symbols/config: `TABLES <ibm865.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte Nordic DOS page.

### `sources/base-system/glibc/iconvdata/ibm866.c`
- Purpose: IBM866 wrapper.
- Important symbols/config: `TABLES <ibm866.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Standard Cyrillic DOS mapping; baseline for many RU legacy files.

### `sources/base-system/glibc/iconvdata/ibm866nav.c`
- Purpose: IBM866NAV wrapper.
- Important symbols/config: `TABLES <ibm866nav.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Variant of IBM866 for NAV-specific repertoire; compare carefully during migrations.

### `sources/base-system/glibc/iconvdata/ibm868.c`
- Purpose: IBM868 wrapper.
- Important symbols/config: `TABLES <ibm868.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Arabic DOS set with partial coverage.

### `sources/base-system/glibc/iconvdata/ibm869.c`
- Purpose: IBM869 wrapper.
- Important symbols/config: `TABLES <ibm869.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Greek DOS set; some high-byte holes.

### `sources/base-system/glibc/iconvdata/ibm870.c`
- Purpose: IBM870 generic wrapper.
- Important symbols/config: Includes `ibm870.h`, `HAS_HOLES 0`, `8bit-generic.c`.
- Dependencies/integration/risks/study notes: Generic template with full domain; EBCDIC multilingual variant.

### `sources/base-system/glibc/iconvdata/ibm871.c`
- Purpose: IBM871 generic wrapper.
- Important symbols/config: Includes `ibm871.h`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Generic 8-bit path; undefined byte behavior driven by table.

### `sources/base-system/glibc/iconvdata/ibm874.c`
- Purpose: IBM874 wrapper.
- Important symbols/config: `TABLES <ibm874.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Thai code page wrapper; compare with IBM116x/903x Thai mappings when troubleshooting.

### `sources/base-system/glibc/iconvdata/ibm875.c`
- Purpose: IBM875 wrapper.
- Important symbols/config: `TABLES <ibm875.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Greek EBCDIC variant with hole-aware conversion.

### `sources/base-system/glibc/iconvdata/ibm880.c`
- Purpose: IBM880 wrapper.
- Important symbols/config: `TABLES <ibm880.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Cyrillic EBCDIC family member; check header for exact national letters.

### `sources/base-system/glibc/iconvdata/ibm891.c`
- Purpose: IBM891 generic wrapper.
- Important symbols/config: Includes `ibm891.h`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Uses `8bit-generic.c`; sparse mappings expected.

### `sources/base-system/glibc/iconvdata/ibm901.c`
- Purpose: IBM901 wrapper.
- Important symbols/config: `TABLES <ibm901.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte mapping through `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm901.h`
- Purpose: IBM901 full mapping (Baltic/Latvian-Lithuanian oriented Latin set).
- Important symbols/config: Latin extensions (`U+0104/0105`, `U+012E/012F`, `U+0156/0157`, `U+017B/017C`, etc.), Euro at `0xA4`.
- Dependencies/integration/risks/study notes: Close sibling of IBM902/921; key study point is currency symbol position differences.

### `sources/base-system/glibc/iconvdata/ibm902.c`
- Purpose: IBM902 wrapper.
- Important symbols/config: `TABLES <ibm902.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: `8bit-gap.c` full domain.

### `sources/base-system/glibc/iconvdata/ibm902.h`
- Purpose: IBM902 full mapping tables.
- Important symbols/config: Very close to IBM901 repertoire, but `0xA4` maps to `U+00A4` (no Euro slot in that position).
- Dependencies/integration/risks/study notes: Migration risk between 901/902 is subtle character drift around currency/typography.

### `sources/base-system/glibc/iconvdata/ibm903.c`
- Purpose: IBM903 generic wrapper.
- Important symbols/config: Includes `ibm903.h`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: `8bit-generic.c`; inspect header for precise coverage.

### `sources/base-system/glibc/iconvdata/ibm9030.c`
- Purpose: IBM9030 wrapper.
- Important symbols/config: `TABLES <ibm9030.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte Thai mapping module.

### `sources/base-system/glibc/iconvdata/ibm9030.h`
- Purpose: IBM9030 tables (Thai/EBCDIC variant).
- Important symbols/config: Thai block `U+0E01..U+0E5B` plus EBCDIC-layout controls/punctuation; no Euro fallback range unlike some siblings.
- Dependencies/integration/risks/study notes: Compare against `ibm1160/1162/9066` for vendor-specific Thai differences and duplicate tone/mark mappings.

### `sources/base-system/glibc/iconvdata/ibm904.c`
- Purpose: IBM904 generic wrapper.
- Important symbols/config: Includes `ibm904.h`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Generic 8-bit path; holes imply strict error handling recommended.

### `sources/base-system/glibc/iconvdata/ibm905.c`
- Purpose: IBM905 generic wrapper.
- Important symbols/config: Includes `ibm905.h`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Another generic EBCDIC variant wrapper; table-driven behavior only.

### `sources/base-system/glibc/iconvdata/ibm9066.c`
- Purpose: IBM9066 wrapper.
- Important symbols/config: `TABLES <ibm9066.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Thai charset wrapper via `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm9066.h`
- Purpose: IBM9066 mapping tables.
- Important symbols/config: ASCII base + Thai range at `0xA0..0xFB`, includes repeats in tone marks/vowels and no Euro mapping.
- Dependencies/integration/risks/study notes: Similar structure to IBM1161; reverse-map zeros indicate unsupported code points.

### `sources/base-system/glibc/iconvdata/ibm918.c`
- Purpose: IBM918 wrapper.
- Important symbols/config: `TABLES <ibm918.h>`, `HAS_HOLES 1`.
- Dependencies/integration/risks/study notes: Arabic EBCDIC family member; hole-aware conversion.

### `sources/base-system/glibc/iconvdata/ibm921.c`
- Purpose: IBM921 wrapper.
- Important symbols/config: `TABLES <ibm921.h>`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Full-byte conversion path through `8bit-gap.c`.

### `sources/base-system/glibc/iconvdata/ibm921.h`
- Purpose: IBM921 full mapping tables.
- Important symbols/config: Baltic/Latin extension repertoire nearly aligned with IBM902, including `U+0160/0161`, `U+017D/017E`, typographic quotes.
- Dependencies/integration/risks/study notes: Key study task is diffing 901/902/921 for currency/typography assignments when preserving exact round-trip bytes.

### `sources/base-system/glibc/iconvdata/ibm922.c`
- Purpose: IBM922 wrapper.
- Important symbols/config: `TABLES <ibm922.h>`, `CHARSET_NAME "IBM922//"`, `HAS_HOLES 0`.
- Dependencies/integration/risks/study notes: Uses `8bit-gap.c`; complete 256-byte domain, with repertoire details delegated to `ibm922.h` (not included in this work item).

