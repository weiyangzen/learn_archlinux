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
