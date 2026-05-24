# Research: sources/base-system/glibc/localedata/charmaps/JOHAB

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/localedata/charmaps/JOHAB`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/JOHAB/chunk-71d7b2df02bf-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/JOHAB/chunk-71d7b2df02bf-00002-of-00003_research.md` |
| 3 | 524288-726236 | `Docs/researches/chunks/sources/base-system/glibc/localedata/charmaps/JOHAB/chunk-71d7b2df02bf-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-71d7b2df02bf-00001-of-00003`

## CHUNK Notes: `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk 1/3)

**Purpose**
- Defines the GNU libc charmap for the `JOHAB` encoding (Korean), mapping Unicode code points (`<UXXXX>`) to encoded byte sequences (`/xHH` or `/xHH/xHH`).
- Serves as input data for locale/charset tooling, not executable logic.

**Important symbols / configuration**
- Header directives:
  - `<code_set_name> JOHAB`
  - `<comment_char> %`
  - `<escape_char> /`
  - `<mb_cur_min> 1`, `<mb_cur_max> 2` (mixed single-byte and double-byte encoding)
- Provenance note: generated from `mappings/eastasia/johab.txt` (Unicode CDROM source), indicating machine-generated mapping tables.
- `CHARMAP` block content in this chunk:
  - ASCII/control region (`U+0000..U+007F`) mostly 1-byte passthrough.
  - Notable compatibility mapping: `U+20A9 WON SIGN` at `/x5c` (instead of ASCII backslash).
  - Large contiguous Hangul Jamo/syllable mappings, starting with compatibility Jamo and then many precomposed Hangul syllables (`U+AC00` onward), continuing through this partial chunk.

**Dependencies / format coupling**
- Depends on glibc localedata charmap grammar and tools that parse it (e.g., locale build pipeline).
- Depends conceptually on Unicode↔JOHAB mapping source consistency.
- Data is tightly coupled to iconv/locale behavior for JOHAB conversions.

**Integration role**
- Used by libc locale/encoding infrastructure to compile or provide charset conversion tables.
- Critical for correct Korean text round-trip behavior in legacy JOHAB environments.

**Risks**
- High regression risk from manual edits: this is dense generated data where one byte change can silently corrupt conversions.
- The `0x5C` Won-sign mapping can break assumptions in software expecting backslash semantics.
- Because this is chunk 1/3 and ends mid-entry, completeness/uniqueness of mappings cannot be validated from this chunk alone.

**Study notes**
- Treat as generated artifact; prefer regenerating from authoritative mapping sources over hand-editing.
- For validation, later compare all chunks for:
  - duplicate byte sequences,
  - unmapped gaps for expected JOHAB ranges,
  - round-trip tests (`Unicode -> JOHAB -> Unicode`) on Hangul and ASCII edge cases.

### Chunk 2: `chunk-71d7b2df02bf-00002-of-00003`

### `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk 2/3, bytes 262144–524288)

- **Purpose**
  - This chunk is the core mapping table for JOHAB Hangul coverage: it maps Unicode code points (`<Uxxxx>`) to 2-byte encoded values (`/xNN/xNN`) with human-readable Hangul names.

- **Important symbols / format**
  - Entry format is consistent: `<U####> /x##/x## HANGUL ...`.
  - Includes both:
    - Modern Hangul syllables (e.g., `HANGUL SYLLABLE SYEO...`, `...SO...`, `...SSA...`, `...JA...`, `...HWA...`).
    - Compatibility Hangul letters (`<U3146>`..`<U314E>` seen in this chunk: SSANGSIOS, IEUNG, CIEUC, SSANGCIEUC, CHIEUCH, KHIEUKH, THIEUTH, PHIEUPH, HIEUH).
  - Byte lead ranges progress through `/xad` up to `/xd3` in this slice, with trail-byte grids (`x41`..`xfd`) arranged in patterned blocks.

- **Dependencies**
  - Depends on glibc `localedef`/charmap parser syntax being exact.
  - Consumed by locale/iconv generation paths that need JOHAB↔Unicode mappings.

- **Integration role**
  - Acts as authoritative data for conversion behavior in this encoding; any locale or conversion path referencing `JOHAB` ultimately depends on these rows for correctness.

- **Risks / quality concerns**
  - Very high sensitivity to single-line mistakes (wrong code point, wrong byte pair, duplicate/missing mapping).
  - Structural corruption risk is visible in chunk boundaries (starts mid-context with `LABLE SELT`, ends mid-entry), so full-file validation is required before judging syntax validity.
  - Manual maintenance is error-prone due to long repetitive combinatorial Hangul blocks.

- **Study notes**
  - Treat this as generated-style table data rather than handwritten logic.
  - For auditing, use automated checks for monotonic Unicode progression, duplicate byte targets, and missing expected syllable sequences.
  - Review alongside chunk 1/3 and 3/3 to confirm header/footer directives and full-table consistency.

### Chunk 3: `chunk-71d7b2df02bf-00003-of-00003`

### CHUNK Notes — `sources/base-system/glibc/localedata/charmaps/JOHAB` (chunk `...00003-of-00003`)

- **Purpose**
  - Final portion of the glibc `JOHAB` charmap table: maps Unicode code points (`<U....>`) to JOHAB 2-byte code units (`/xHH/xHH`) for conversion/localization tooling.

- **Important symbols / configuration**
  - Continues Hangul syllable mappings (e.g., `UD73F`..`UD7A3`) and then large non-Hangul blocks.
  - Includes explicit mappings for:
    - East Asian punctuation/symbols (`U3000` block, math symbols, arrows, fullwidth ASCII forms),
    - Hangul Jamo compatibility letters (`U3164`..`U318E`),
    - Roman numerals, Greek, box drawing, unit symbols, Hiragana/Katakana, Cyrillic,
    - Extensive CJK ideograph mappings (many labeled `<CJK>`),
    - CJK compatibility ideographs (`UF900`..`UFA0B` etc.).
  - Terminates mapping with `END CHARMAP`.
  - Width config at end:
    - `WIDTH`
    - `<U3133>...<U8A70> 2`
    - `END WIDTH`

- **Dependencies**
  - Consumed by glibc locale toolchain (`localedef`/charmap parser) and charset conversion paths that rely on charmap definitions.
  - Depends on strict POSIX/glibc charmap syntax correctness (`<U...>`, byte escapes, section delimiters).

- **Integration role**
  - Provides the concrete Unicode↔JOHAB mapping data that locale generation and text conversion use for Korean legacy encoding support.
  - `WIDTH` section informs character display width decisions (here, a broad range forced to width 2).

- **Risks / correctness concerns**
  - Data-file risk is primarily **mapping accuracy**: any wrong codepoint/byte pair silently corrupts conversion.
  - The broad width range may diverge from other width policies in mixed environments.
  - Many entries use generic `<CJK>` labels, so semantic verification must rely on codepoint/byte correctness, not names.
  - From this chunk alone, full-file coverage/uniqueness cannot be proven.

- **Study notes**
  - This chunk is the file tail; structural anchors are `END CHARMAP` and the final `WIDTH` block.
  - For auditing, focus on:
    - compatibility ideograph mappings (`UF9xx`/`UFA0x`),
    - transition points between script blocks,
    - consistency of lead-byte regions (`/xd9`..`/xf9`) and gaps in trail-byte slots.
