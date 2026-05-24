# Research: sources/gaming/wine/libs/icucommon/ucnvlat1.cpp

Source group: `group-020074-b098239fbd3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/icucommon/ucnvisci.cpp`

**Purpose**
- Implements ICU’s ISCII converter (`UCNV_ISCII`) for both directions: Unicode ⇄ ISCII.
- Handles ISCII’s stateful script-switching model and context-sensitive Indic shaping rules (halant/nukta/ATR/EXT behaviors).

**Important symbols/configuration**
- Core state struct: `UConverterDataISCII` (script deltas/masks, context chars, newline reset, delayed status, dynamic converter name).
- Script/language enums: `UniLang`, `ISCIILang`, `MaskEnum`; initialization via `lookupInitialData`.
- Large mapping/validation tables: `validityTable`, `fromUnicodeTable`, `toUnicodeTable`, plus `nuktaSpecialCases` and `vowelSignESpecialCases`.
- Punjabi/Gurmukhi special logic: `pnjMap`, `isPNJConsonant()`, `isPNJBindiTippi()`, plus `PNJ_ADHAK` cluster transforms.
- Compile guard: excluded if conversion/legacy conversion/HTML-only settings disable it.

**Dependencies**
- Public ICU APIs: `unicode/ucnv.h`, `unicode/ucnv_cb.h`, `unicode/utf16.h`.
- Internal ICU runtime/plumbing: `ucnv_bld.h`, `ucnv_cnv.h`, `cmemory.h`, `cstring.h`, `uassert.h`.
- Relies on `UConverter` buffers/status fields (`toUnicodeStatus`, `fromUChar32`, error buffers, offsets).

**Integration role**
- Registers implementation via `_ISCIIImpl`, metadata via `_ISCIIStaticData`, exported shared descriptor `_ISCIIData`.
- Uses ICU converter lifecycle hooks: open/close/reset/getName/safeClone/getUnicodeSet.
- Error signaling is callback-compatible ICU style: sets `UErrorCode`, fills converter staging buffers when overflow/truncation occurs.

**Risks**
- High maintenance risk: dense hand-maintained tables and multi-byte packed outputs in macros.
- Stateful + contextual logic is fragile (ATR/EXT post-context, delayed writes, newline-driven reset, surrogate handling).
- Punjabi special cases introduce cross-character rewrite behavior that is easy to regress.
- Bitmask validity model compresses multiple scripts into 8 bits; TODO in file notes maintainability concern.

**Study notes**
- Verify invariants around delayed emission (`toUnicodeStatus` + `prevToUnicodeStatus`) before refactors.
- Add/inspect tests for: script switches (`ATR`/`DEF`), `EXT` legality range, surrogate boundaries, buffer-overflow split writes, Punjabi adhak/tippi cases.
- If modifying tables, treat `validityTable` + delta math as one unit; mismatches can silently produce unassigned errors.

---

## FILE: `sources/gaming/wine/libs/icucommon/ucnvlat1.cpp`

**Purpose**
- Provides fast, table-less ICU converters for ISO-8859-1 (`UCNV_LATIN_1`) and US-ASCII (`UCNV_US_ASCII`).
- Includes optimized direct UTF-8→Latin1 / UTF-8→ASCII paths that avoid full pivoting when input is simple.

**Important symbols/configuration**
- Performance switch: `LATIN1_UNROLL_FROM_UNICODE`.
- Latin-1 path: `_Latin1ToUnicodeWithOffsets`, `_Latin1FromUnicodeWithOffsets`, `_Latin1GetNextUChar`, `ucnv_Latin1FromUTF8`.
- ASCII path: `_ASCIIToUnicodeWithOffsets`, `_ASCIIGetNextUChar`, `ucnv_ASCIIFromUTF8`.
- Shared from-Unicode function for Latin-1/ASCII (`_Latin1FromUnicodeWithOffsets`) determines max output byte via `cnv->sharedData`.
- Converter registrations: `_Latin1Impl`/`_Latin1Data` and `_ASCIIImpl`/`_ASCIIData`.

**Dependencies**
- ICU converter framework and UTF-8 helpers: `unicode/ucnv.h`, `unicode/utf8.h`, `ucnv_bld.h`, `ucnv_cnv.h`.
- Unicode set exposure: `unicode/uset.h`.
- Internal string/runtime support: `ustr_imp.h`.

**Integration role**
- Acts as high-throughput baseline single-byte codecs used by ICU conversion infrastructure.
- Implements offsets support and proper ICU error behavior (`U_BUFFER_OVERFLOW_ERROR`, `U_ILLEGAL_CHAR_FOUND`, `U_INVALID_CHAR_FOUND`).
- UTF-8 fast paths return `U_USING_DEFAULT_WARNING` to trigger fallback to standard pivoting for complex/unmappable sequences.

**Risks**
- Subtle pointer/capacity arithmetic from loop unrolling can break offsets or boundary behavior if edited carelessly.
- Coupling via `cnv->sharedData==&_Latin1Data` for max-byte rule is non-obvious.
- Fast-path fallback semantics (`U_USING_DEFAULT_WARNING`) must remain consistent or callers may mishandle partial conversion state.
- Surrogate/truncated UTF-8 handling depends on correct status fields (`toUnicodeStatus`, `toULength`, `mode`).

**Study notes**
- Regression-test both unrolled and scalar paths (small buffers, exact-fit, overflow, illegal bytes).
- Validate roundtrip + offsets for mixed ASCII/high-byte Latin-1 data.
- For UTF-8 shortcuts, focus on boundary/truncation behavior at buffer edges and fallback handoff correctness.

