# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00002-of-00003`)

## Scope
- Source path: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `262144-524288`
- Chunk size: `262,144` bytes
- Analysis constraint: only content visible inside this byte slice is considered.

## High-Level Role of This Chunk
This chunk is a mid-section of the BIG5-HKSCS charmap `CHARMAP` table, containing mostly Unicode-to-double-byte mapping rows. It is data-only (no procedural code), and appears to be a sequential mapping region across lead bytes roughly from `0xbb` through `0xf0`.

## Visible APIs / Config / Data Structures

### 1) Row format contract used throughout
The dominant line format in this slice is:
- `<Uhhhh...>     /xLL/xTT     ANNOTATION`

Where:
- `<U...>` is the Unicode scalar (4 to 8 hex digits observed in this chunk).
- `/xLL/xTT` is the encoded BIG5-HKSCS byte pair (lowercase hex in-file).
- `ANNOTATION` is usually `<CJK>`, but may be a descriptive Unicode name.

### 2) Structural statistics (from this chunk only)
- Total lines in extracted slice: `8283`
- Complete mapping rows: `8281`
- Incomplete/truncated rows: `2`
  - First line is missing its Unicode key: `   /xbb/xe9     <CJK>`
  - Last line is cut after Unicode key: `<U8CFE>`
- No duplicate encoded byte pairs detected within this chunk.
- No duplicate Unicode keys detected within this chunk.
- Encoded pairs are monotonic non-decreasing across visible complete rows.
- Trail-byte set matches BIG5-style legal trail regions observed in-file (`0x40-0x7e`, `0xa1-0xfe`), with no out-of-pattern trail bytes in this slice.

### 3) Annotation/content composition
- `<CJK>` rows: `7950`
- Non-`<CJK>` named rows: `331`
- Unique non-`<CJK>` names in this chunk: `331` (all unique in this slice)

Representative non-`<CJK>` blocks visible:
- Enclosed/number forms:
  - `CIRCLED DIGIT ONE..TEN` (`/xc6/xa1`..`/xc6/xaa`)
  - `PARENTHESIZED DIGIT ONE..TEN` (`/xc6/xab`..`/xc6/xb4`)
  - `SMALL ROMAN NUMERAL ONE..TEN` (`/xc6/xb5`..`/xc6/xbe`)
- Kangxi/CJK radicals and compatibility forms (e.g., `KANGXI RADICAL SHORT THREAD`, `CJK RADICAL ...`, `CJK COMPATIBILITY IDEOGRAPH-FA0C`, `CJK COMPATIBILITY IDEOGRAPH-FA0D`)
- Kana iteration and voiced marks (`U30FD`, `U30FE`, `U309D`, `U309E`, `U309B`, `U309C`)
- Cyrillic block (capital and small letters) in contiguous encoded region
- Misc symbols (`NUMERO SIGN`, `TELEPHONE SIGN`, fullwidth punctuation, arrows)
- Extended Latin phonetic letters (`U0283`, `U0250`, `U025B`, `U0254`, `U0275`, etc.)

### 4) Unicode width variations
Both BMP and supplementary-plane code points appear in this slice, e.g.:
- BMP example: `<U31CF> ...`
- Supplementary examples: `<U000200CC> ...`, `<U0002008A> ...`, `<U00027607> ...`

This indicates parser/consumer support for variable-length Unicode notation is required.

## Control Flow / Processing Semantics (Data-Driven)
There is no executable control flow in this chunk itself. Effective runtime behavior comes from downstream consumers (e.g., charmap parsers/localedef tooling) that:
1. Read each mapping row,
2. Parse Unicode key + encoded byte pair,
3. Register forward/reverse conversion tables,
4. Resolve symbolic annotations (primarily informational here).

Within this chunk, data ordering is sequential by encoded byte pair, which implies table-like lookup generation rather than algorithmic branching.

## Dependencies

### Immediate dependencies implied by format
- A POSIX/glibc charmap parser that understands:
  - `<U...>` Unicode tokens,
  - byte escape tokens of form `/xHH`,
  - free-form trailing annotation text.
- A consumer that supports both BMP and non-BMP Unicode keys in charmap input.

### Cross-file/runtime dependency context (not inspected here)
- Actual validation rules (e.g., duplicate handling, strictness on malformed lines) are implemented outside this file, likely in localedef/charmap parsing logic.

## Risks and Maintenance Hotspots
- Boundary truncation risk in chunked workflows:
  - This slice starts and ends with incomplete lines; naive per-chunk parsing can misreport errors unless boundary stitching is applied.
- Mixed annotation styles:
  - Most rows use `<CJK>`, but named rows use full descriptive text; fragile parsers that assume only `<...>` tags can fail.
- Supplementary-plane key handling:
  - Parsers restricted to 4-hex Unicode tokens would reject valid rows like `<U000200CC>`.
- Compatibility ideographs present:
  - Normalization-sensitive consumers may need explicit policy when round-tripping compatibility code points.

## Unresolved Cross-Chunk References
Because this is `00002-of-00003`, several items require adjacent chunks for full validation:
- The first row in this slice is partial and depends on chunk `00001` for its Unicode key.
- The final row (`<U8CFE>`) is partial and depends on chunk `00003` for encoded bytes and annotation.
- Presence/location of section delimiters and file-level metadata (`CHARMAP` start/end and header directives) cannot be confirmed from this slice alone.
- Global uniqueness/consistency (entire file, not just this slice) cannot be proven without combining all chunks.

## Conclusion
This chunk is a large, ordered mapping segment of BIG5-HKSCS with predominantly `<CJK>` mappings plus several concentrated blocks of named symbols/scripts. It is structurally consistent in-row, with exactly two chunk-boundary truncations and no in-slice mapping collisions.
