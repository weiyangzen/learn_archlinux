# Chunk Research: `ibm1399.h` (chunk-d8148ba5d5ec-00003-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/ibm1399.h`
- Byte range analyzed: `524288-786432`
- Approximate line span in full file: `9682-13225`
- This chunk starts and ends in the middle of one large initializer.

## High-level summary
This slice is entirely data from the large reverse-encoding table:
- `static const char __ucs4_to_ibm1399db[][2]`

No new declarations, macros, structs, or executable logic begin in this range. The chunk is a contiguous interior segment of the 2-byte output mapping used by UCS4->IBM1399 double-byte conversion.

## Visible APIs / config / data

### Active table in this chunk
- In-range content is a sequence of 2-byte string literals, e.g. `"\\x4c\\xdd"`, `"\\xb9\\x9c"`, `"\\x00\\x00"` at the start (around file line 9682).
- The chunk tail lands inside a dense monotonic run ending at `"\\x73\\x84"` (around line 13224-13225), with continuation beyond this chunk.
- Structural markers (`static`, `struct`, `};`) do not appear inside the byte window itself, confirming this range is pure initializer payload.

### Quantitative characteristics (chunk-local)
- Parsed 2-byte literals in this chunk: `21254`
- `"\\x00\\x00"` entries: `7456`
- Nonzero entries: `13798`

These values indicate mixed density: substantial holes/unmapped slots plus long contiguous mapped regions.

### Notable in-range patterns
- Early portion (lines ~9682 onward): mixed sparse data with many placeholders and nonzero codes such as `0xB9xx`, `0x57xx`, `0x4xxx`, `0x5xxx`.
- Mid-to-late portion: transition into long contiguous EBCDIC-like code runs, including:
  - `0x6941..0x69FE`
  - `0x6A41..0x6AFE`
  - ...
  - `0x7241..0x72FE`
  - partial `0x7341..0x7384` before chunk end
- Each full run above spans 190 consecutive values (`0x41..0xFE`), matching typical double-byte row coverage.

## Control flow / behavior (inferred)
No runtime control statements are present in this chunk. Behavior is implied by the owning table contract:

1. Unicode scalar is first range-compressed via `__ucs4_to_ibm1399db_idx` (declared earlier in file).
2. Computed dense index addresses `__ucs4_to_ibm1399db[][2]`.
3. This chunk provides the middle portion of those 2-byte outputs.
4. `"\\x00\\x00"` entries act as unmapped placeholders that caller logic must treat as conversion failure/unassigned (policy defined outside this chunk).

## Dependencies
- Direct data ownership dependency:
  - `__ucs4_to_ibm1399db[][2]` declaration starts earlier (line ~8074, outside this chunk start).
- Indexing dependency:
  - `struct gap __ucs4_to_ibm1399db_idx[]` (earlier chunk) supplies `start/end/idx` compression metadata used to reach entries in this payload.
- Consumer dependency:
  - glibc iconv/gconv conversion code (outside this header) interprets mapped vs unmapped entries and emits output bytes.

## Risks / quality notes
1. Unmapped placeholder handling
- High frequency of `"\\x00\\x00"` means correctness relies on strict caller checks. Treating this as valid output would silently corrupt conversion.

2. Compression alignment fragility
- This payload must stay exactly aligned with `__ucs4_to_ibm1399db_idx` math. Any insertion/removal in table data without synchronized index updates will mis-map many characters.

3. Chunk-boundary opacity
- Because both start and end are mid-initializer, table ownership and closure are not visible in this chunk, increasing risk of misinterpreting local edits without adjacent chunks.

4. Data-only maintenance burden
- Large raw literal blocks are difficult to review manually; accidental byte swaps are hard to detect without automated round-trip tests.

## Unresolved cross-chunk references
1. Declaration context before this chunk
- The symbol header for the active table (`static const char __ucs4_to_ibm1399db[][2] = {`) is outside this byte range (earlier at ~8074).

2. Index/range metadata
- `__ucs4_to_ibm1399db_idx[]` and `struct gap` definitions are outside this chunk but required to interpret how these entries are addressed.

3. Table termination and follow-on structures
- This chunk ends mid-table at line ~13225; closure `};` and subsequent declarations occur in chunk `00004`.

4. Runtime semantics for unmapped entries
- Error/substitution behavior for `"\\x00\\x00"` is implemented outside this header (iconv runtime path), not visible here.

## Worker constraints compliance
- No web browsing used.
- Analysis limited to specified byte range.
- Output written only to this chunk report path.
- No per-file merged report generated.
