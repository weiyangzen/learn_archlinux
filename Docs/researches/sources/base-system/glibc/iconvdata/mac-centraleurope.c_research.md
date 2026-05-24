# Research: sources/base-system/glibc/iconvdata/mac-centraleurope.c

Source group: `group-002311-0d260b7e41ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/iconvdata/jis0212.h`
- **Purpose:** Inline helpers for JIS X 0212 ↔ UCS-4 mapping using prebuilt index+data tables.
- **Important symbols/config:** `struct jisx0212_idx`, `__jisx0212_to_ucs_idx`, `__jisx0212_to_ucs`, `__jisx0212_from_ucs_idx`, `__jisx0212_from_ucs`, `jisx0212_to_ucs4`, `ucs4_to_jisx0212`.
- **Dependencies:** `<gconv.h>` (`__UNKNOWN_10646_CHAR`), `<stdint.h>`, `<assert.h>`.
- **Integration role:** Shared low-level routine used by iconv modules that need JIS X 0212 codepoint lookups.
- **Risks:** Pointer advance semantics (`*s += 2` only on valid mapping), sentinel `0`/unknown handling, and boundary math around `offset` and 94-cell grid.
- **Study notes:** Sparse-range lookup is index-driven (`while (idx > rp->end)`), not direct full-table addressing.

### `sources/base-system/glibc/iconvdata/jisx0213.h`
- **Purpose:** Inline conversion helpers for JIS X 0213 planes/rows/cols and reverse UCS lookup tables.
- **Important symbols/config:** `__jisx0213_to_ucs_main`, `__jisx0213_to_ucs_pagestart`, `__jisx0213_from_ucs_level1/2`, `jisx0213_to_ucs4`, `ucs4_to_jisx0213`, `jisx0213_added_in_2004_p`.
- **Dependencies:** `<stdint.h>` plus externally generated table objects.
- **Integration role:** Canonical row/column normalization and mapping logic reused by JIS X 0213 encoders/decoders.
- **Risks:** Complex row remapping ranges are easy to regress; `0x0000` is both “invalid/no mapping” and function failure signal.
- **Study notes:** Two-level reverse map (`level1` block index + `level2` offset) is a compact UCS→JIS strategy.

### `sources/base-system/glibc/iconvdata/johab.c`
- **Purpose:** Full gconv module for JOHAB↔UCS-4, including Hangul/Jamo, symbol, and Hanja handling.
- **Important symbols/config:** Static bitfield decode tables (`init/mid/final`), Jamo conversion tables, `johab_sym_hanja_to_ucs`, `CHARSET_NAME "JOHAB//"`, `FROM_LOOP`/`TO_LOOP`, macro-based loop bodies.
- **Dependencies:** `<ksc5601.h>` for symbol/Hanja cross-maps, iconv framework includes (`iconv/loop.c`, `iconv/skeleton.c`), `<gconv.h>`.
- **Integration role:** Implements runtime conversion loops used by iconv for JOHAB charset endpoints.
- **Risks:** Dense macro logic with many byte-range special cases; round-trip edge cases (compatibility Jamo vs composed syllables); strict illegal-sequence branches can break compatibility if table rules drift.
- **Study notes:** This file is a template-instantiated state machine: behavior mostly comes from loop macros and mapping tables, not standalone functions.

### `sources/base-system/glibc/iconvdata/koi-8.c`
- **Purpose:** KOI-8 conversion module wrapper around generic 8-bit converter.
- **Important symbols/config:** `CHARSET_NAME "KOI-8//"`, `HAS_HOLES 1`, include `<koi-8.h>`, include `<8bit-generic.c>`.
- **Dependencies:** KOI-8 mapping header and generic 8-bit conversion template.
- **Integration role:** Registers KOI-8 charset with iconv using shared conversion engine.
- **Risks:** “Holes” means undefined byte slots must map/error consistently.
- **Study notes:** Uses `8bit-generic.c` (not `8bit-gap.c`), so behavior may differ slightly from other single-byte modules.

### `sources/base-system/glibc/iconvdata/koi8-r.c`
- **Purpose:** KOI8-R converter wrapper.
- **Important symbols/config:** `TABLES <koi8-r.h>`, `CHARSET_NAME "KOI8-R//"`, `HAS_HOLES 0`, include `<8bit-gap.c>`.
- **Dependencies:** KOI8-R table header and 8-bit gap template.
- **Integration role:** Single-byte charset endpoint in iconv.
- **Risks:** Declaring full coverage (`HAS_HOLES 0`) requires complete 256-byte table correctness.
- **Study notes:** Typical “table + template” glibc iconv pattern.

### `sources/base-system/glibc/iconvdata/koi8-ru.c`
- **Purpose:** KOI8-RU converter wrapper.
- **Important symbols/config:** `TABLES <koi8-ru.h>`, `CHARSET_NAME "KOI8-RU//"`, `HAS_HOLES 0`.
- **Dependencies:** KOI8-RU table + `<8bit-gap.c>`.
- **Integration role:** Provides KOI8-RU support via generic single-byte machinery.
- **Risks:** Variant confusion with KOI8-R/KOI8-U if aliases/tables are misconfigured.
- **Study notes:** Minimal module; behavior is table-defined.

### `sources/base-system/glibc/iconvdata/koi8-t.c`
- **Purpose:** KOI8-T converter wrapper.
- **Important symbols/config:** `TABLES <koi8-t.h>`, `CHARSET_NAME "KOI8-T//"`, `HAS_HOLES 1`.
- **Dependencies:** KOI8-T table + `<8bit-gap.c>`.
- **Integration role:** Charset binding for KOI8-T.
- **Risks:** Undefined byte handling must stay aligned with iconv error policy.
- **Study notes:** Another direct template instantiation with sparse mapping.

### `sources/base-system/glibc/iconvdata/koi8-u.c`
- **Purpose:** KOI8-U converter wrapper.
- **Important symbols/config:** `TABLES <koi8-u.h>`, `CHARSET_NAME "KOI8-U//"`, `HAS_HOLES 0`.
- **Dependencies:** KOI8-U table + `<8bit-gap.c>`.
- **Integration role:** Adds KOI8-U conversion path in iconvdata set.
- **Risks:** Interop drift if KOI8-U table differs from external expectations.
- **Study notes:** Same generic single-byte architecture as KOI8-R/RU.

### `sources/base-system/glibc/iconvdata/ksc5601.c`
- **Purpose:** Core data tables for KS C 5601 based encodings: Hangul, symbols, Hanja, and reverse maps from UCS.
- **Important symbols/config:** `__ksc5601_hangul_to_ucs`, `__ksc5601_sym_to_ucs`, `__ksc5601_sym_from_ucs`, `__ksc5601_hanja_to_ucs`, `__ksc5601_hanja_from_ucs`; comments include table-generation scripts from mapping files.
- **Dependencies:** `ksc5601.h` for constants/types (`KSC5601_*`, `struct map`).
- **Integration role:** Shared lookup backend used by multiple converters (e.g., JOHAB, EUC-KR/ISO-2022-KR-related logic).
- **Risks:** Massive static datasets are hard to audit manually; mismatch between forward and reverse tables can break round-trip guarantees; relies on historical Unicode/KS mapping assumptions.
- **Study notes:** Comments document reproducible generation methodology (`grep/awk/perl`), useful for provenance checks and regeneration.

### `sources/base-system/glibc/iconvdata/ksc5601.h`
- **Purpose:** Inline access/conversion API for KS C 5601 tables, including UCS↔KSC helpers.
- **Important symbols/config:** `KSC5601_HANGUL/HANJA/SYMBOL`, `struct map`, `ksc5601_to_ucs4`, `ucs4_to_ksc5601_hangul`, `ucs4_to_ksc5601_hanja`, `ucs4_to_ksc5601_sym`, `ucs4_to_ksc5601`.
- **Dependencies:** `<gconv.h>`, `<stdint.h>`, external table symbols from `ksc5601.c`.
- **Integration role:** Common conversion primitive used by encoding modules that target KS C 5601 code space.
- **Risks:** Binary-search requires sorted reverse tables; pointer rollback pattern in `ksc5601_to_ucs4` is subtle; user-defined row exclusions are hardcoded.
- **Study notes:** Dispatch by Unicode range first, then specialized reverse map, minimizing search cost.

### `sources/base-system/glibc/iconvdata/latin-greek-1.c`
- **Purpose:** LATIN-GREEK-1 single-byte converter wrapper.
- **Important symbols/config:** `TABLES <latin-greek-1.h>`, `CHARSET_NAME "LATIN-GREEK-1//"`, `HAS_HOLES 1`.
- **Dependencies:** charset table + `<8bit-gap.c>`.
- **Integration role:** Provides iconv module binding for this legacy codepage.
- **Risks:** Sparse table means undefined bytes need consistent failure handling.
- **Study notes:** Pure metadata + template inclusion.

### `sources/base-system/glibc/iconvdata/latin-greek.c`
- **Purpose:** LATIN-GREEK single-byte converter wrapper.
- **Important symbols/config:** `TABLES <latin-greek.h>`, `CHARSET_NAME "LATIN-GREEK//"`, `HAS_HOLES 1`.
- **Dependencies:** mapping header + `<8bit-gap.c>`.
- **Integration role:** Registers LATIN-GREEK charset in iconvdata.
- **Risks:** Similar naming to LATIN-GREEK-1 can cause alias confusion in configuration/testing.
- **Study notes:** Behavior entirely table-driven.

### `sources/base-system/glibc/iconvdata/mac-centraleurope.c`
- **Purpose:** MAC-CENTRALEUROPE converter wrapper.
- **Important symbols/config:** `TABLES <mac-centraleurope.h>`, `CHARSET_NAME "MAC-CENTRALEUROPE//"`, `HAS_HOLES 0`.
- **Dependencies:** table header + `<8bit-gap.c>`.
- **Integration role:** Macintosh Central Europe codepage support in iconv.
- **Risks:** Full 256-byte coverage assumed; any table defect impacts deterministic conversions.
- **Study notes:** Same generic path as most 8-bit modules.

### `sources/base-system/glibc/iconvdata/mac-is.c`
- **Purpose:** MAC-IS converter wrapper.
- **Important symbols/config:** `TABLES <mac-is.h>`, `CHARSET_NAME "MAC-IS//"`, `HAS_HOLES 1`.
- **Dependencies:** mapping table + `<8bit-gap.c>`.
- **Integration role:** Adds Icelandic Mac legacy charset mapping.
- **Risks:** Sparse mapping implies potential non-roundtrip bytes.
- **Study notes:** Minimal boilerplate module.

### `sources/base-system/glibc/iconvdata/mac-sami.c`
- **Purpose:** MAC-SAMI converter wrapper.
- **Important symbols/config:** `TABLES <mac-sami.h>`, `CHARSET_NAME "MAC-SAMI//"`, `HAS_HOLES 0`.
- **Dependencies:** mapping table + `<8bit-gap.c>`.
- **Integration role:** Supports Sami Mac codepage conversions.
- **Risks:** Variant-specific charset correctness relies fully on header table quality.
- **Study notes:** No bespoke logic beyond generic template.

### `sources/base-system/glibc/iconvdata/mac-uk.c`
- **Purpose:** MAC-UK converter wrapper.
- **Important symbols/config:** `TABLES <mac-uk.h>`, `CHARSET_NAME "MAC-UK//"`, `HAS_HOLES 0`.
- **Dependencies:** mapping table + `<8bit-gap.c>`.
- **Integration role:** UK Mac single-byte charset endpoint.
- **Risks:** Alias/user expectation mismatch with “MacRoman-like” variants.
- **Study notes:** Table-driven legacy encoding support.

### `sources/base-system/glibc/iconvdata/macintosh.c`
- **Purpose:** MACINTOSH converter wrapper (classic MacRoman family entry).
- **Important symbols/config:** `TABLES <macintosh.h>`, `CHARSET_NAME "MACINTOSH//"`, `HAS_HOLES 1`.
- **Dependencies:** mapping table + `<8bit-gap.c>`.
- **Integration role:** Core Macintosh charset exposed via iconv.
- **Risks:** Sparse/undefined bytes may differ from other implementations if table diverges.
- **Study notes:** Slight comment wording notes “characters” plural; otherwise standard wrapper.

### `sources/base-system/glibc/iconvdata/mik.c`
- **Purpose:** MIK single-byte converter wrapper.
- **Important symbols/config:** `TABLES <mik.h>`, `CHARSET_NAME "MIK//"`, `HAS_HOLES 0`.
- **Dependencies:** `mik.h` + `<8bit-gap.c>`.
- **Integration role:** Adds MIK codepage support in iconvdata.
- **Risks:** Legacy charset with less common usage may have lower ecosystem test coverage.
- **Study notes:** Fully generic instantiation.

### `sources/base-system/glibc/iconvdata/nats-dano.c`
- **Purpose:** NATS-DANO converter wrapper.
- **Important symbols/config:** `TABLES <nats-dano.h>`, `CHARSET_NAME "NATS-DANO//"`, `HAS_HOLES 1`.
- **Dependencies:** table header + `<8bit-gap.c>`.
- **Integration role:** Nordic legacy charset conversion endpoint.
- **Risks:** Hole handling and aliasing with neighboring Nordic codepages.
- **Study notes:** Same conversion-template architecture.

### `sources/base-system/glibc/iconvdata/nats-sefi.c`
- **Purpose:** NATS-SEFI converter wrapper.
- **Important symbols/config:** `TABLES <nats-sefi.h>`, `CHARSET_NAME "NATS-SEFI//"`, `HAS_HOLES 1`.
- **Dependencies:** table header + `<8bit-gap.c>`.
- **Integration role:** Provides NATS-SEFI charset mapping through iconv.
- **Risks:** Sparse table and legacy usage can hide edge-case regressions.
- **Study notes:** Pure declarative wrapper.

### `sources/base-system/glibc/iconvdata/pt154.c`
- **Purpose:** PT154 converter wrapper (Cyrillic/Turkic legacy page).
- **Important symbols/config:** `TABLES <pt154.h>`, `CHARSET_NAME "PT154//"`, `HAS_HOLES 0`.
- **Dependencies:** `pt154.h` + `<8bit-gap.c>`.
- **Integration role:** Adds PT154 to glibc iconv charset catalog.
- **Risks:** Must keep full-map behavior stable for systems relying on historical PT154 mappings.
- **Study notes:** Formatting differs slightly (`CHARSET_NAME` spacing) but functionally equivalent to peers.

### `sources/base-system/glibc/iconvdata/rk1048.c`
- **Purpose:** RK1048 converter wrapper.
- **Important symbols/config:** `TABLES <rk1048.h>`, `CHARSET_NAME "RK1048//"`, `HAS_HOLES 1`.
- **Dependencies:** `rk1048.h` + `<8bit-gap.c>`.
- **Integration role:** Registers RK1048 legacy single-byte mapping.
- **Risks:** Marked sparse (`HAS_HOLES 1`), so unsupported bytes and fallback behavior matter.
- **Study notes:** Another straightforward template-based iconv module with no custom loop logic.

