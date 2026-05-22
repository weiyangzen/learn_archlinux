# Chunk Research: `sources/base-system/glibc/iconvdata/big5hkscs.c` (chunk-f18f404c86db-00006-of-00006)

## Scope
- Source byte range analyzed: `1310720-1327404`.
- This appears to be the terminal section of `big5hkscs.c`.
- Content includes:
1. Tail of the reverse lookup byte table (`from_ucs4`) with many sparse `"\x00\x00"` entries and selected mapped two-byte values.
2. Full definition of `from_ucs4_idx[]` (UCS-4 range index metadata into `from_ucs4`).
3. gconv conversion configuration macros.
4. Full `BODY` logic for both conversion directions using `<iconv/loop.c>`.
5. Top-level include of `<iconv/skeleton.c>`.

## Visible APIs / Config / Data

### Static lookup index
- `from_ucs4_idx[]` is a static array of `{ from, to, offset }` triples:
  - `from`/`to`: inclusive Unicode code point ranges.
  - `offset`: base into `from_ucs4` string-table for direct index math `offset + ch - from`.
- Ranges cover BMP + supplementary planes, ending with:
  - `{ 0x2f825, 0x2f8cd, 63831 }`
  - `{ 0x2f994, 0x2f9d4, 64000 }`
- Commented generation pipeline documents reproducibility from BIG5-HKSCS mapping source via `sed | sort | perl big5.pl`.

### Conversion identity and loop wiring
- Charset name macro: `CHARSET_NAME "BIG5HKSCS//"`.
- Direction loop names:
  - `FROM_LOOP from_big5hkscs`
  - `TO_LOOP to_big5hkscs`
- Stateful behavior macros indicate both directions are implemented (`ONE_DIRECTION 0`) with init/fini generation enabled (`DEFINE_INIT 1`, `DEFINE_FINI 1`).
- Min/max I/O unit sizes defined for loop template:
  - Big5->UCS4 input 1..2 bytes, output 4..8 bytes.
  - UCS4->Big5 input fixed 4 bytes, output 1..2 bytes.

### State and flush semantics
- `PREPARE_LOOP` introduces:
  - `saved_state`
  - `int *statep = &data->__statep->__count;`
- `SAVE_RESET_STATE(Save)` snapshot/restore macro used by skeleton/loop framework.
- `EMIT_SHIFT_TO_INIT` flushes buffered state:
  - In FROM direction, outputs queued UCS-4 (4 bytes).
  - In TO direction, outputs queued 2-byte Big5 sequence.
  - On insufficient output space, sets `status = __GCONV_FULL_OUTPUT`.
- State payload packing:
  - High bits (`>> 3`) carry queued char/bytes.
  - Low 3 bits preserve framework flags.

## Control Flow (Detailed)

### 1) Big5-HKSCS -> UCS-4 (`FROM_LOOP`)
- If no queued pending UCS-4 in state:
  - Read `ch = *inptr`.
  - If lead byte `0x81..0xfe`, parse as 2-byte sequence:
    - Require second byte availability; else `__GCONV_INCOMPLETE_INPUT`.
    - Compute lookup index: `idx = (ch - 0x87) * 195 + ch2 - 0x40`.
    - Validate mapping via `big5hkscs_to_ucs[idx]` and byte ranges.
  - Invalid/missing mapping path:
    - Checks four hardcoded combining special cases by `idx`:
      - `8862` => emit `U+00CA` then `U+0304`
      - `8864` => emit `U+00CA` then `U+030C`
      - `88A3` => emit `U+00EA` then `U+0304`
      - `88A5` => emit `U+00EA` then `U+030C`
    - Otherwise triggers `STANDARD_FROM_LOOP_ERR_HANDLER(1)`.
    - For combining case, consumes 2 input bytes, emits first UCS-4 immediately, queues second if buffer lacks room.
  - If byte is `0xff`, immediate error handler.
  - Else ASCII/single-byte: consume one byte and emit same code point.
- If queued UCS-4 exists in state:
  - Clear queue bits (`*statep &= 7`) and emit queued character.
- Emits output via `put32`.
- `ONEBYTE_BODY` helper allows direct single-byte path only for `c <= 0x80`.

### 2) UCS-4 -> Big5-HKSCS (`TO_LOOP`)
- Read `ch = get32(inptr)`.
- If queued pending two-byte sequence exists (`*statep >> 3 != 0`):
  - Attempt compose with current combining mark:
    - `0x8866 + U+0304 => 0x8862`
    - `0x8866 + U+030C => 0x8864`
    - `0x88A7 + U+0304 => 0x88A3`
    - `0x88A7 + U+030C => 0x88A5`
  - On match:
    - Output combined two-byte Big5 code, clear queue, consume current UCS-4 (`inptr += 4`), continue.
  - On no match:
    - Output queued bytes first, clear queue, continue without consuming current `inptr` (so same `ch` is retried next iteration).
- If no queued state:
  - `ch <= 0x80`: output single byte ASCII.
  - Else perform range search over `from_ucs4_idx`:
    - If within range: resolve `cp = from_ucs4[offset + ch - from]`.
    - If unresolved (`cp[0] == '\0'`): run `UNICODE_TAG_HANDLER(ch,4)` then `STANDARD_TO_LOOP_ERR_HANDLER(4)`.
    - Else if `ch` is `U+00CA` or `U+00EA`, queue mapped 2-byte sequence and consume input without output (await combining mark).
    - Otherwise output 1 or 2 bytes from `cp` with output-capacity checks.
- Normal path consumes UCS-4 input by `inptr += 4`.

## Dependencies
- Internal glibc iconv framework headers/macros:
  - `<iconv/loop.c>` included twice (macro-parameterized to generate both loops).
  - `<iconv/skeleton.c>` for top-level gconv glue.
- Externally defined in other parts of this source or framework (not in this chunk):
  - `big5hkscs_to_ucs` table.
  - `from_ucs4` table body head (tail visible here).
  - Error/handler macros: `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`, `UNICODE_TAG_HANDLER`.
  - Buffer helpers/macros: `put32`, `get32`, `__glibc_likely`, `__glibc_unlikely`, `__GCONV_*` statuses.
  - gconv state/data structs (`data->__statep->__count`).

## Risks / Edge Cases Noted in This Chunk
- Sparse mapping table behavior:
  - Many entries are `"\x00\x00"`; unresolved code points intentionally fall to error handlers. Behavior depends on external handler policy (strict vs transliteration flags).
- Combining logic is hardcoded to four composed Big5 codes and two base code points (`U+00CA`, `U+00EA`):
  - Any unexpected ordering or additional combining sequences are not handled here.
- Queue/state correctness is critical:
  - Misuse of low 3 flag bits or missed clear (`&= 7`) would corrupt subsequent conversions.
- Output-boundary handling appears careful, but highly stateful branches (especially `not_combining`) rely on loop template re-entry semantics.

## Unresolved Cross-Chunk References
- Definition start and full content of `from_ucs4` (only tail visible here).
- Definition and layout assumptions for `big5hkscs_to_ucs` and its valid indexing domain.
- Macro expansions from `<iconv/loop.c>` and `<iconv/skeleton.c>` that determine final generated function signatures and dispatch behavior.
- Earlier-chunk declarations/comments potentially documenting rationale for specific special-case indices (`8862/8864/88A3/88A5`).

## Chunk-local Conclusion
- This chunk contains the core end-of-file conversion mechanics and state flush behavior for Big5-HKSCS in glibc iconv.
- It confirms bidirectional stateful handling with explicit special-case composition/decomposition logic and table-indexed mappings for general characters.
