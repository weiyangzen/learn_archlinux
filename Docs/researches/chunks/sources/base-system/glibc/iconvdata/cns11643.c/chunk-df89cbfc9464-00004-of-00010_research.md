# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00004-of-00010)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/cns11643.c`
- Byte range analyzed: `786432-1048576` (exact slice only)
- Analysis is strictly limited to visible content within this chunk.

## High-level Summary
- This chunk is dominated by static CNS 11643 to Unicode mapping data (`uint32_t` designated initializers).
- It contains:
  - The tail section of a preceding plane table (table symbol not visible in this slice start).
  - The closing `};` of that preceding table.
  - A generator-comment block for plane 15 mappings.
  - The beginning of `const uint32_t __cns11643l15_to_ucs4_tab[]`.
- No compiled runtime conversion logic (no `if`/`switch`/loops/functions) appears in this chunk.

## Visible APIs / Symbols
- Fully visible symbol start in this chunk:
  - `const uint32_t __cns11643l15_to_ucs4_tab[]`
- Structural boundaries visible:
  - `};` closing previous table immediately before the plane-15 generator comment.
  - `__cns11643l15_to_ucs4_tab` remains open at chunk end (no closing `};` in this slice).

## Visible Config / Data Construction Metadata
A significant embedded comment documents how plane-15 table entries were generated:
- Input extraction pattern:
  - `grep -E '^0xF' CNS11643.TXT | awk '{print $1, $2}' | perl tab.pl`
- Index transform in `tab.pl`:
  - `local($c)=hex($cns)-0xF2121;`
  - emitted index: `int($c / 256) * 94 + ($c & 0xff)`
- Declared intent text says the table is compact and "contains no hole".

Implication:
- The table encodes CNS plane row/column addressing into a dense linear index used by iconv conversion logic elsewhere in the file.

## Data Characteristics Observed
- Data is expressed as designated initializers: `[0xNNNN] = 0xUCS4`.
- Values include BMP and non-BMP UCS code points (examples: `0x5301`, `0x9f99`, `0x2f8dd`, `0x26b10`).
- Slice begins mid-initializer list (first visible token is trailing data from prior table).
- Within visible `__cns11643l15_to_ucs4_tab` start, sparse spots exist where some indices are omitted (e.g., early gaps such as missing `[0x0014]`, `[0x001b]`, `[0x0021]`).
  - This is noteworthy relative to the comment claim of "no hole" and may reflect either intentional sparse designated initialization or comment imprecision.

## Control Flow (Within This Chunk)
- Compiled C control flow: none.
- Only static constant data and comments are present.
- The only algorithmic logic is documentation-only Perl in comments (generation-time, not runtime behavior).

## Dependencies
### Intra-file dependencies
- The visible table data is consumed by conversion routines/tables elsewhere in `cns11643.c` (not in this chunk).
- This chunk depends on preceding bytes for:
  - Previous table identifier and its opening declaration (not visible at chunk start).
- This chunk depends on following bytes for:
  - Remaining entries and closing `};` of `__cns11643l15_to_ucs4_tab`.
  - Any later tables and dispatch logic.

### Tooling/data dependencies (from comments)
- `CNS11643.TXT` as source mapping data.
- `grep`, `awk`, `perl`, and the shown `tab.pl` logic for regeneration.

## Risks / Maintenance Concerns
- Boundary-edit risk:
  - Because this chunk begins and ends inside table bodies, accidental edits can silently break array continuity across chunks.
- Regeneration drift risk:
  - If `CNS11643.TXT` changes or regeneration scripts differ, entries may drift without obvious local compile-time signal.
- Documentation/implementation mismatch risk:
  - Comment says "no hole" but visible designated-initializer omissions exist; maintainers could mis-assume strict density.
- Auditability risk:
  - Large numeric initializers are hard to review manually; subtle mapping errors are easy to miss.

## Unresolved Cross-chunk References
- Name and full declaration of the table closed at the top of this chunk are not visible here.
- Full extent and closing boundary of `__cns11643l15_to_ucs4_tab` are outside this chunk.
- Selector/dispatch logic that chooses this plane table during iconv conversion is not visible here.
- Any reverse-mapping tables and error/fallback behavior are not visible in this slice.

## Boundary Notes
- Start boundary: mid-entry of prior mapping table initializer list.
- Middle boundary: previous table closure `};`, then plane-15 generation comment and `__cns11643l15_to_ucs4_tab` declaration.
- End boundary: partial body of `__cns11643l15_to_ucs4_tab` ending around visible index `[0x01b2]`, with table continuing in next chunk.
