# Research: sources/base-system/glibc/iconvdata/SHIFT_JISX0213.irreversible

Source group: `group-002300-e799cea8d1f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/iconvdata/8bit-gap.c`
- **Purpose:** Generic iconv core for 8-bit charsets whose Unicode reverse map is sparse/ranged (“gaps”).
- **Key symbols/config:** `struct gap`, `TABLES`, `to_ucs4`, `from_ucs4`, `from_idx`, `HAS_HOLES`, `NONNUL`, macro-driven loops (`FROM_LOOP`/`TO_LOOP`) via `<iconv/loop.c>` and `<iconv/skeleton.c>`.
- **Dependencies/integration:** Included by per-charset wrappers (e.g., `asmo_449.c`, `brf.c`) after defining `TABLES` and charset macros.
- **Risks/study notes:** Heavy macro indirection and error-handler macros make control flow hard to audit; verify `from_idx` ordering and hole semantics when adding new generated tables.

## `sources/base-system/glibc/iconvdata/8bit-generic.c`
- **Purpose:** Generic iconv core for dense 8-bit tables (direct Unicode index, no gap search).
- **Key symbols/config:** `to_ucs4`, `from_ucs4`, `HAS_HOLES`, bounds check `ch >= sizeof(from_ucs4)/...`.
- **Dependencies/integration:** Same loop/skeleton framework as `8bit-gap.c`; used by charsets with contiguous reverse mappings.
- **Risks/study notes:** Incorrect `HAS_HOLES` or malformed `from_ucs4` can silently remap to NUL/illegal paths; table-generation correctness is critical.

## `sources/base-system/glibc/iconvdata/ARMSCII-8.irreversible`
- **Purpose:** Lists lossy reverse mappings for ARMSCII-8 round-trip tests.
- **Key data:** Byte/codepoint pairs such as punctuation remaps (`0xA4 -> U+0029`).
- **Integration/risk:** Used by table validation tooling; drift from runtime converter tables causes false test failures or unnoticed behavior changes.

## `sources/base-system/glibc/iconvdata/BIG5.irreversible`
- **Purpose:** BIG5 irreversible mapping exceptions.
- **Key data:** Includes ambiguous/compatibility forms (e.g., box-drawing, CJK variants).
- **Integration/risk:** Important for deterministic “to-charset” expectations in tests; ambiguity handling is locale-sensitive and easy to regress.

## `sources/base-system/glibc/iconvdata/BIG5HKSCS.irreversible`
- **Purpose:** BIG5-HKSCS lossy reverse-map exceptions.
- **Key data:** Primarily box-drawing alternatives.
- **Integration/risk:** Needed to stabilize round-trip expectations for HKSCS-specific mappings.

## `sources/base-system/glibc/iconvdata/BIG5HKSCS.precomposed`
- **Purpose:** Precomposed-byte to decomposed-Unicode sequences for BIG5-HKSCS.
- **Key data:** Entries like `byte -> U+00EA + combining mark`.
- **Integration/risk:** Affects normalization-sensitive conversion behavior; duplicated/overlapping entries can create precedence bugs.

## `sources/base-system/glibc/iconvdata/CP1255.irreversible`
- **Purpose:** CP1255 irreversible mappings, especially Hebrew presentation forms.
- **Key data:** Multi-byte composition patterns to single Unicode presentation code points.
- **Integration/risk:** High chance of normalization/compatibility confusion (presentation vs canonical forms).

## `sources/base-system/glibc/iconvdata/CP1258.irreversible`
- **Purpose:** CP1258 irreversible mappings for Vietnamese combining/precomposed interactions.
- **Key data:** Large set of base+diacritic byte patterns mapped to precomposed Unicode.
- **Integration/risk:** Dense table with duplicates/overlaps; small edits can break many round-trip expectations.

## `sources/base-system/glibc/iconvdata/CP932.irreversible`
- **Purpose:** CP932 irreversible exceptions (wave dash, yen/backslash, vendor extensions, NEC/IBM areas).
- **Key data:** Very large mapping list including private/use-variant blocks.
- **Integration/risk:** Historically fragile compatibility zone; regressions often appear as punctuation or legacy-Japanese mismatches.

## `sources/base-system/glibc/iconvdata/Depend`
- **Purpose:** Subdir dependency declaration (`iconv`, `localedata`).
- **Integration:** Build-order metadata for glibc make system.
- **Risk/study:** Minimal logic; wrong entries can break incremental/reproducible builds.

## `sources/base-system/glibc/iconvdata/EUC-JISX0213.precomposed`
- **Purpose:** EUC-JISX0213 precomposed-to-decomposed Unicode mappings.
- **Key data:** Kana with combining marks and phonetic/diacritic composites.
- **Integration/risk:** Works with JISX0213 mapping tables and modules; correctness depends on matching SHIFT_JISX0213 equivalents.

## `sources/base-system/glibc/iconvdata/EUC-JP-MS.irreversible`
- **Purpose:** EUC-JP-MS irreversible mappings for Microsoft/Japanese compatibility variants.
- **Key data:** ASCII-conflict characters, fullwidth/compat symbols, Roman numeral blocks.
- **Integration/risk:** Variant-specific; easy to diverge from CP932/SJIS expectations.

## `sources/base-system/glibc/iconvdata/EUC-JP.irreversible`
- **Purpose:** Core EUC-JP irreversible exceptions.
- **Key data:** `0x5C` and `0x7E` ambiguity mappings.
- **Integration/risk:** Classic yen/backslash and overline/tilde compatibility issue.

## `sources/base-system/glibc/iconvdata/EUC-KR.irreversible`
- **Purpose:** EUC-KR irreversible exception list.
- **Key data:** Won sign mapping (`0xA3DC -> U+20A9`).
- **Integration/risk:** Small but high-impact on financial text round-trips.

## `sources/base-system/glibc/iconvdata/EUC-TW.irreversible`
- **Purpose:** EUC-TW irreversible mapping exception.
- **Key data:** Single mapping for CJK ideograph variant.
- **Integration/risk:** Low volume, but indicates non-bijective plane mapping behavior.

## `sources/base-system/glibc/iconvdata/IBM1132.irreversible`
- **Purpose:** IBM1132 non-bijective exception.
- **Key data:** `0x70 -> U+006B`.
- **Risk:** Tiny list, but signals alias behavior that tests must preserve.

## `sources/base-system/glibc/iconvdata/IBM1133.irreversible`
- **Purpose:** IBM1133 irreversible exception.
- **Key data:** `0xDF -> U+006B`.
- **Risk:** Same maintenance caveat as IBM1132.

## `sources/base-system/glibc/iconvdata/IBM1160.irreversible`
- **Purpose:** IBM1160 Thai combining-tone irreversible entries.
- **Key data:** Byte values mapped to U+0E48..U+0E4B.
- **Risk:** Combining mark order/normalization can affect reversibility expectations.

## `sources/base-system/glibc/iconvdata/IBM1161.irreversible`
- **Purpose:** IBM1161 counterpart of Thai irreversible marks.
- **Key data:** Different byte assignments to U+0E48..U+0E4B.
- **Risk:** Must remain charset-specific; do not unify with IBM1160 mappings.

## `sources/base-system/glibc/iconvdata/IBM1163.irreversible`
- **Purpose:** IBM1163 irreversible exceptions.
- **Key data:** Overline and eth mappings.
- **Risk:** ASCII-adjacent symbol ambiguity.

## `sources/base-system/glibc/iconvdata/IBM1164.irreversible`
- **Purpose:** IBM1164 irreversible exceptions.
- **Key data:** Inverse-style mapping of IBM1163 pair.
- **Risk:** Easy cross-charset confusion during refactors.

## `sources/base-system/glibc/iconvdata/IBM856.irreversible`
- **Purpose:** IBM856 legacy control/graphics irreversible mapping list.
- **Key data:** Many control-area glyph aliases and duplicate mappings.
- **Risk:** Contains duplicate source bytes for different Unicode points; precedence must be stable.

## `sources/base-system/glibc/iconvdata/IBM922.irreversible`
- **Purpose:** IBM922 irreversible control/graphics alias table.
- **Key data:** Similar DOS-style symbol and box-drawing duplicates.
- **Risk:** Dense ambiguity surface; test expectations are critical for backward compatibility.

## `sources/base-system/glibc/iconvdata/ISIRI-3342.irreversible`
- **Purpose:** ISIRI-3342 irreversible exceptions (including control remaps and punctuation layout differences).
- **Key data:** Large remap range `0x80..0x9F -> C0 controls` and symbol swaps.
- **Risk:** Non-intuitive mappings; likely to break if treated as strict ASCII-superset behavior.

## `sources/base-system/glibc/iconvdata/JISX0213.TXT`
- **Purpose:** Master JIS X 0213 mapping table (large canonical source, including decomposed mappings).
- **Key data:** Hex-coded source indices to Unicode points/sequences; includes extensive BMP/SIP/CJK and compatibility mappings.
- **Dependencies/integration:** Feeds JISX0213-related modules (`libJISX0213`, EUC/SHIFT_JISX0213, ISO-2022-JP-3 paths).
- **Risks/study notes:** Extremely large and fragile; prioritize generator/validation workflows over manual editing.

## `sources/base-system/glibc/iconvdata/MISSING`
- **Purpose:** Inventory of known charsets not yet implemented or tracked as unavailable.
- **Integration:** Documentation/planning artifact for coverage gaps.
- **Risk/study:** Contains duplicates/legacy naming variants; treat as backlog reference, not authoritative build input.

## `sources/base-system/glibc/iconvdata/Makefile`
- **Purpose:** Central build/test/install orchestration for iconvdata modules and generated tables.
- **Key symbols/config:** `modules`, `gen-8bit-modules`, `gen-8bit-gap-modules`, autogenerated `iconv-rules`, shared-module deps, locale-gated tests.
- **Dependencies/integration:** Ties iconvdata to `localedata/charmaps`, helper scripts (`gen-8bit*.sh`), gconv modules/cache, and many bug/tables tests.
- **Risks/study notes:** Large declarative surface; module list and generated-table rules must stay synchronized or builds/tests silently skew.

## `sources/base-system/glibc/iconvdata/SHIFT_JISX0213.irreversible`
- **Purpose:** SHIFT_JISX0213 irreversible exceptions.
- **Key data:** `0x5C` and `0x7E` mapped to ASCII forms.
- **Risk:** Diverges intentionally from classic SJIS behavior; easy compatibility pitfall.

## `sources/base-system/glibc/iconvdata/SHIFT_JISX0213.precomposed`
- **Purpose:** SHIFT_JISX0213 precomposed-to-decomposed Unicode sequence mappings.
- **Key data:** Kana+handakuten and phonetic composite entries.
- **Integration/risk:** Must align with EUC-JISX0213 equivalents; normalization order matters.

## `sources/base-system/glibc/iconvdata/SJIS.irreversible`
- **Purpose:** SJIS irreversible mapping exceptions.
- **Key data:** ASCII-like bytes plus fullwidth currency/symbol variants.
- **Risk:** Compatibility-sensitive differences vs CP932 and SHIFT_JISX0213.

## `sources/base-system/glibc/iconvdata/TCVN5712-1.precomposed`
- **Purpose:** TCVN5712-1 precomposition mapping table (Vietnamese-focused).
- **Key data:** Base+modifier byte patterns to precomposed Unicode.
- **Risk:** Diacritic-heavy mapping; normalization regressions are common failure mode.

## `sources/base-system/glibc/iconvdata/TESTS`
- **Purpose:** Charset conversion test matrix for iconv(1)/(3) round-trip behavior.
- **Key config:** Per-line input/output stem, ASCII-subset flag, and target encodings; includes notes for special cases (e.g., CP1255/1258 composition tests).
- **Integration/risk:** Consumed by `run-iconv-test.sh`; incorrect flags/aliases create false confidence or flaky coverage.

## `sources/base-system/glibc/iconvdata/TESTS2`
- **Purpose:** Endianness-dependent test matrix (UTF-16/UTF-32 variants).
- **Key config:** Independent encoding, dependent encoding, filename stem.
- **Integration/risk:** Complements `TESTS`; small but important for BOM/endianness handling regressions.

## `sources/base-system/glibc/iconvdata/TSCII.irreversible`
- **Purpose:** TSCII irreversible exception list.
- **Key data:** `0xAD -> U+0B87`.
- **Risk:** Minimal table, but indicates non-bijective Tamil mapping edge.

## `sources/base-system/glibc/iconvdata/TSCII.precomposed`
- **Purpose:** TSCII precomposed/decomposition mappings, including Tamil conjuncts and vowel forms.
- **Key data:** Mix of single- and multi-byte source sequences to multi-codepoint Unicode sequences.
- **Risk:** Complex script shaping semantics; ordering/conjunct correctness is critical.

## `sources/base-system/glibc/iconvdata/ansi_x3.110.c`
- **Purpose:** Full custom converter for ANSI_X3.110-1983 with combining-prefix byte semantics.
- **Key symbols/config:** `to_ucs4`, `to_ucs4_comb[15][96]`, `from_ucs4[][2]`, special-case reverse mappings for symbols outside compact table.
- **Dependencies/integration:** Uses standard iconv loop/skeleton framework but embeds charset-specific stateful logic.
- **Risks/study notes:** Stateful 1- or 2-byte decode paths and many special reverse cases are high regression risk; good candidate for focused differential tests.

## `sources/base-system/glibc/iconvdata/armscii-8.c`
- **Purpose:** Dedicated ARMSCII-8 converter with explicit forward/reverse tables.
- **Key symbols/config:** `map_from_armscii_8`, `map_to_armscii_8`, special cases for `0xAB/0xBB`, Armenian punctuation handling.
- **Dependencies/integration:** Standard loop/skeleton integration; runtime module implementation for ARMSCII-8.
- **Risks/study notes:** Manual tables (not generated) require careful sync with `.irreversible` expectations.

## `sources/base-system/glibc/iconvdata/asmo_449.c`
- **Purpose:** Thin module wrapper for ASMO_449 using generic 8-bit gap engine.
- **Key config:** `TABLES <asmo_449.h>`, `CHARSET_NAME`, `HAS_HOLES=1`.
- **Dependencies/integration:** Delegates all conversion logic to `8bit-gap.c`.
- **Risk:** Correctness is table-driven; wrapper is simple but fragile to bad generated header content.

## `sources/base-system/glibc/iconvdata/brf.c`
- **Purpose:** Thin module wrapper for BRF (Braille ASCII file format mapping) via generic 8-bit gap engine.
- **Key config:** `TABLES <brf.h>`, `HAS_HOLES=1`.
- **Dependencies/integration:** Same architecture as `asmo_449.c`.
- **Risk:** Sparse table behavior depends entirely on header generation and hole handling.

## `sources/base-system/glibc/iconvdata/bug-iconv1.c`
- **Purpose:** Regression test for partial conversion on `E2BIG` (ensure correct emitted prefix data).
- **Key behavior:** Converts `eucJP -> SJIS` with intentionally short output buffer and validates emitted bytes/length.
- **Integration/risk:** Protects boundary behavior in streaming conversions; catches output-pointer/state bugs.

## `sources/base-system/glibc/iconvdata/bug-iconv10.c`
- **Purpose:** Regression test (bug 17197) to ensure stateful IBM DBCS converters do not emit spurious shift bytes.
- **Key behavior:** Two-step conversion with `E2BIG` boundary, then resume; validates in/out pointers, errno, and exact output for multiple IBM93x codepages.
- **Integration/risk:** Critical for incremental conversion correctness in stateful encodings.

## `sources/base-system/glibc/iconvdata/bug-iconv11.c`
- **Purpose:** Regression test (bug 19432) for redundant shift-sequence acceptance in IBM93x decoders.
- **Key behavior:** Feeds various `SI/SO` patterns and expects successful conversion rather than rejection.
- **Integration/risk:** Ensures robust parser state machine behavior; valuable for compatibility with noisy legacy data streams.

