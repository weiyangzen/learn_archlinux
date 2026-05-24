# Research: sources/base-system/glibc/iconvdata/sjis.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/sjis.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/sjis.c/chunk-683cd80678ff-00001-of-00002_research.md` |
| 2 | 262144-300181 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/sjis.c/chunk-683cd80678ff-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-683cd80678ff-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/iconvdata/sjis.c` (chunk-683cd80678ff-00001-of-00002)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/sjis.c`
- Byte range analyzed: `0-262144`
- This report covers only symbols/content visible in this byte range.

## High-level characterization
- This chunk is data-heavy and contains **static mapping tables** for Shift_JIS conversion.
- No callable functions or runtime branches are visible in this chunk.
- The visible logic is primarily in comments describing offline table generation pipelines (`grep`/`awk`/`perl`).

## Visible includes and direct dependencies
Visible at top of chunk:
- `#include <dlfcn.h>`
- `#include <stdint.h>`
- `#include <wchar.h>`

Interpretation in this chunk:
- `stdint.h` is directly relevant (`uint16_t` table element types).
- `dlfcn.h`/`wchar.h` are not exercised by runtime code in this chunk, but likely used by other parts of the same translation unit outside this byte range.

## Visible APIs / data structures
All visible top-level exported-by-file (internal linkage) symbols in this chunk are static constants:

1. `static const uint16_t cjk_block1[703]` (starts around chunk line 47)
- Dense/sparse designated-initializer table of Unicode code points.
- Commented generation rule maps SJIS range matching `^0x8[01234]..` with base `0x8140` and index formula `int(offset/256) * 192 + (offset % 256)`.
- Content includes punctuation, kana, Greek, Cyrillic, box-drawing, etc.

2. `static const uint16_t cjk_block2[94]` (starts around chunk line 205)
- Continuation table for SJIS range matching `^0x8[89]..`.
- Generation comments show base `0x8840`, with additional `-0x5f` index adjustment.

3. `static const uint16_t cjk_block3[4413]` (starts around chunk line 255)
- Large Kanji mapping table for SJIS ranges matching `^0x(8[9a-fA-F]|9.)..`.
- Generation comments show base `0x8940`, index adjustment `-0x5f`.

4. `static const uint16_t cjk_block4[2021]` (starts around full-file line ~1354; fully visible/closed within this chunk)
- Additional Kanji block for SJIS ranges matching `^0x[eE]...`.
- Generation comments show base `0xe040` and same 192-column style index projection.

5. `static const char from_ucs4_lat1[0xf8][2]` (starts around full-file line ~1886)
- Reverse mapping table (UCS-4-ish codepoint-indexed subset to 1- or 2-byte SJIS payload encoded as 2-byte strings).
- Important documented special cases:
  - Control chars `0x00..0x1f` are manually inserted because source mapping lacked them.
  - Tilde/backslash behavior is explicitly called out as problematic; implementation maps to ASCII byte values to preserve practical behavior.
  - Example visible entry: `[0x00a5] = "\\x5c\\x00"` (Yen sign mapping to `0x5c`, matching longstanding SJIS/ASCII ambiguity).

6. `static const char from_ucs4_greek[193][2]` (starts around full-file line ~1960)
- Reverse mapping table for Greek/Coptic range subset, generated via offset from `0x391`.

7. `static const char from_ucs4_cjk[32657][2]` (starts around full-file line ~2029)
- Large reverse mapping table for broad CJK/symbol space, generated via offset from `0x2010`.
- **Initializer is visible only partially in this chunk** (table starts here, continues past chunk boundary).

## Control flow and algorithmic behavior visible in this chunk
Runtime control flow:
- None (no C function bodies or conditionals visible in this byte range).

Build-time/offline generation flow (comment-documented):
- For decode tables (`cjk_block*`):
  - Filter rows from `shiftjis.txt` by SJIS byte-range regex.
  - Convert SJIS to table index using base subtraction and packed-grid projection (`*192 + mod`).
  - Emit designated initializers.
- For encode tables (`from_ucs4_*`):
  - Invert mapping pairs with `awk`, filter by Unicode range, sort unique, emit `[index] = "\\xHH\\xHH"` entries.
  - Represent single-byte codes as second byte `0x00`.

## Data semantics and design notes
- Tables are sparse via designated initializers; unspecified slots default to zero.
- `uint16_t` decode tables imply BMP-only code points for entries in these blocks.
- Reverse tables store byte pairs as C string literals containing raw escapes; this is compact but easy to misread in review.
- The chunk contains explicit comments acknowledging standard Shift_JIS ambiguity areas (tilde/backslash), indicating policy decisions embedded in static data.

## Risks and maintenance concerns
1. Ambiguous character mappings are policy-sensitive
- The documented ASCII fallback for tilde/backslash (and visible Yen/backslash overlap) can diverge from other SJIS implementations, affecting round-trip behavior.

2. Sparse designated initializers hide coverage gaps
- Default-zero holes require downstream code to correctly treat `0x0000`/`"\\x00\\x00"` as unmapped vs real mapping; misuse can cause silent mis-conversion.

3. Large manual/static tables are brittle to edit
- Hand edits are error-prone; comments indicate tables should be regenerated from upstream mapping data.

4. Chunk-boundary truncation prevents full local validation
- `from_ucs4_cjk` is not closed in this chunk, so completeness/collision properties cannot be validated without chunk 2.

## Unresolved cross-chunk references
Items requiring next chunk(s):
- Completion of `from_ucs4_cjk[32657][2]` initializer and closing brace/semicolon.
- Any subsequent reverse tables (e.g., declarations after `from_ucs4_cjk`) and runtime conversion logic that consumes these tables.
- Actual conversion functions/macros/error handling and iconv module registration likely located after this chunk.

## Boundary observations
- Chunk starts at file prologue/license/includes and contains full definitions for `cjk_block1..4`, `from_ucs4_lat1`, and `from_ucs4_greek`.
- Chunk ends mid-initializer of `from_ucs4_cjk`, with last visible entries around Unicode index corresponding to code points near `0x6cc1` offset region.

### Chunk 2: `chunk-683cd80678ff-00002-of-00002`

# Chunk Research Report

- Source: `sources/base-system/glibc/iconvdata/sjis.c`
- Chunk: `chunk-683cd80678ff-00002-of-00002`
- Byte range analyzed: `262144-300181`

## Scope Notes

This chunk begins mid-initializer (continuation of a large mapping table) and ends at file tail with loop/skeleton includes. Analysis is restricted to content visible in this byte range.

## Visible APIs / Macros / Data

1. Large designated-initializer continuation for `from_ucs4_cjk` (inferred from later references).
- Pattern: `[0xXXXX] = "\\xYY\\xZZ"` entries mapping UCS-4 code points to Shift_JIS byte sequences.
- Data spans many ranges in this chunk (e.g., keys around `0x6cc3` through `0x7f90` visible).
- Sparse mapping is represented by omitted indices and explicit `"\x00\x00"` in other arrays.

2. `static const char from_ucs4_extra[0x100][2]`.
- 256-entry table indexed by `ch - 0xff00` (confirmed by conversion logic in this chunk).
- Contains fullwidth/special mappings for Unicode block around `U+FF00..U+FFEF` and some special cases.
- Includes explicit null entries such as:
  - `[0x005e] = "\x00\x00"`
  - `[0x005f] = "\x00\x00"`
  - `[0x0060] = "\x00\x00"`
- Includes many one-byte outputs stored as `"\xNN\x00"`.

3. Converter configuration macros for glibc iconv skeleton:
- `CHARSET_NAME "SJIS//"`
- `FROM_LOOP from_sjis`
- `TO_LOOP to_sjis`
- `DEFINE_INIT 1`
- `DEFINE_FINI 1`
- `MIN_NEEDED_FROM 1`
- `MAX_NEEDED_FROM 2`
- `MIN_NEEDED_TO 4`
- `ONE_DIRECTION 0`

4. SJIS -> UCS-4 loop macro body (`FROM_LOOP`) and `ONEBYTE_BODY` fast path.
- Uses glibc loop contract macros and emits UCS-4 via `put32`.

5. UCS-4 -> SJIS loop macro body (`TO_LOOP`).
- Uses lookup tables: `from_ucs4_lat1`, `from_ucs4_greek`, `from_ucs4_cjk`, `from_ucs4_extra`.
- Emits 1 or 2 SJIS bytes based on whether `cp[1]` is zero.

6. Included generator bodies:
- `#include <iconv/loop.c>` twice (once per direction).
- `#include <iconv/skeleton.c>` for top-level gconv entrypoints.

## Control Flow (Visible)

### 1) `from_sjis` (SJIS -> UCS-4)

Per input position:
1. Read first byte as `ch = *inptr`.
2. Handle special single-byte remaps:
- `0x5c -> U+00A5` (Yen sign).
- `0x7e -> U+203E` (overline).
3. If `ch < 0x80`, map as ASCII and consume 1 byte.
4. If `0xA1 <= ch <= 0xDF`, map as halfwidth katakana via `ch += 0xFEC0` and consume 1 byte.
5. Reject illegal lead byte cases:
- `ch > 0xEA`
- `ch == 0xA0`
- `ch <= 0x80` in this branch context
- error via `STANDARD_FROM_LOOP_ERR_HANDLER(1)`.
6. Otherwise process as two-byte sequence:
- Require second byte availability or set `result = __GCONV_INCOMPLETE_INPUT` and break.
- Compute `idx = ch * 256 + ch2`.
- Reject `ch2 < 0x40`.
- Reject disallowed gaps/ranges:
  - `0x84be < idx < 0x889f`
  - `0x88fc < idx < 0x8940`
  - `0x9ffc < idx < 0xe040`
  - `idx > 0xeaa4`
- Select mapping block by `idx` range:
  - `idx <= 0x84be` -> `cjk_block1[(ch-0x81)*192 + ch2-0x40]`
  - `idx <= 0x88fc` -> `cjk_block2[(ch-0x88)*192 + ch2-0x9f]`
  - `idx <= 0x9ffc` -> `cjk_block3[(ch-0x89)*192 + ch2-0x40]`
  - else -> `cjk_block4[(ch-0xe0)*192 + ch2-0x40]`
- If mapped `ch == 0`, treat as illegal sequence (error length 2).
- Consume 2 bytes.
7. Write UCS-4 unit with `put32(outptr, ch)` and advance output by 4.

`ONEBYTE_BODY` mirrors single-byte mapping rules for fast classification:
- ASCII with the same `0x5c` and `0x7e` remaps.
- `0xA1..0xDF` -> `0xFEC0 + c`.
- otherwise `WEOF`.

### 2) `to_sjis` (UCS-4 -> SJIS)

Per UCS-4 code unit (`ch = get32(inptr)`):
1. If outside `from_ucs4_lat1` table bounds:
- `0x0391..0x0451` -> `from_ucs4_greek[ch - 0x391]`
- `0x2010..0x9fa0` -> `from_ucs4_cjk[ch - 0x02010]`
- `0xff01..0xffef` -> `from_ucs4_extra[ch - 0xff00]`
- otherwise run `UNICODE_TAG_HANDLER(ch, 4)` then set `cp = ""` (illegal unless `ch == 0`).
2. Else use `cp = from_ucs4_lat1[ch]`.
3. If `cp[0] == '\0' && ch != 0`, raise conversion error via `STANDARD_TO_LOOP_ERR_HANDLER(4)`.
4. Else emit bytes:
- always write `cp[0]`.
- if `cp[1] != '\0'`, ensure `outptr + 1 < outend`, else `result = __GCONV_FULL_OUTPUT` and break.
- write optional second byte.
5. Advance input by 4 bytes.

## Dependencies (In-File and Framework)

1. In-file data dependencies referenced in this chunk:
- `cjk_block1`, `cjk_block2`, `cjk_block3`, `cjk_block4` (used by SJIS->UCS-4 path).
- `from_ucs4_lat1`, `from_ucs4_greek`, `from_ucs4_cjk` (used by UCS-4->SJIS path).
- `from_ucs4_extra` is defined here.

2. Glibc iconv framework dependencies/macros:
- `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`
- `UNICODE_TAG_HANDLER`
- `__GCONV_INCOMPLETE_INPUT`, `__GCONV_FULL_OUTPUT`
- `put32`, `get32`
- `__glibc_unlikely`, `__builtin_expect`
- codegen includes: `<iconv/loop.c>`, `<iconv/skeleton.c>`

3. Implicit type/constant dependencies:
- `uint32_t`, `WEOF`

## Data/Behavior Observations

1. SJIS canonicalization choices are explicit in this chunk:
- Reverse solidus byte `0x5C` is interpreted as Yen sign (`U+00A5`) on decode.
- Tilde byte `0x7E` is interpreted as overline (`U+203E`) on decode.
- This is a known SJIS/JIS behavior choice and affects round-tripping vs ASCII expectations.

2. Two-byte validity is enforced by both range filters and table-zero checks.
- Even if byte shape passes range checks, zero table cell still marks it illegal.

3. `from_ucs4_extra` has deliberate holes (`\x00\x00`).
- Those map to illegal output in `to_sjis` for nonzero `ch`.

4. One-byte SJIS output in tables uses NUL-padded 2-byte slots (`"\xNN\x00"`).
- Emission logic uses `cp[1]` sentinel to decide single vs double-byte output.

## Risks / Edge Cases

1. Ambiguous glyph mapping risk by design:
- `0x5C` and `0x7E` remaps can surprise consumers expecting strict ASCII identity.

2. Boundary-sensitive index arithmetic:
- Expressions like `(ch - 0x81) * 192 + ch2 - 0x40` rely on prior range guards being exact.
- Any future edits to guards could induce out-of-range table access.

3. Sparse-table silent invalidation:
- Zero entries in mapping arrays intentionally encode invalid code points; accidental zero insertion would silently alter behavior to “illegal character”.

4. Output buffer edge condition handling:
- Two-byte emission checks only when needed (`cp[1] != '\0'`), which is correct but easy to regress if table format changes.

## Unresolved Cross-Chunk References

Because this chunk starts in the middle of a large initializer and relies on earlier declarations, these items require chunk-1 context for complete verification:

1. Full declarations and sizes of:
- `cjk_block1..4`
- `from_ucs4_lat1`
- `from_ucs4_greek`
- `from_ucs4_cjk`

2. Start boundary of the large mapping table seen at chunk head.
- This chunk begins with `, [0x6cc3] = ...`, so variable name/type is defined earlier.

3. Any file-level comments, standards references, or rationale that explain the chosen remaps and range partitions.

4. Include ordering and prior macro state before this chunk.
- This chunk assumes glibc iconv macro protocol is already in place.

## Worker Compliance

- Researched only byte range `262144-300181` of `sources/base-system/glibc/iconvdata/sjis.c`.
- Wrote output only to `Docs/researches/chunks/sources/base-system/glibc/iconvdata/sjis.c/chunk-683cd80678ff-00002-of-00002_research.md`.
- Did not run merge/reconcile steps.
