# Chunk Research: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS` (chunk `chunk-c791d16f32ea-00003-of-00003`)

## Scope
- Source path: `sources/base-system/glibc/localedata/charmaps/BIG5-HKSCS`
- Byte range analyzed: `524288-593429`
- Chunk size: `69,141` bytes
- This is the final chunk and reaches file EOF (source file size is `593,429` bytes).
- Analysis is strictly limited to content visible in this byte slice.

## High-Level Role of This Chunk
This chunk is the tail of the BIG5-HKSCS charmap file. It contains:
- The end portion of the `CHARMAP` mapping table.
- The `END CHARMAP` terminator.
- The full `WIDTH` section and `END WIDTH`.

So this segment closes both the mapping data and width metadata for the file.

## Visible APIs / Config / Data Surface

### 1) Mapping row schema (CHARMAP tail)
Primary row format in this chunk:
- `<Uhhhh...>     /xLL/xTT     ANNOTATION`

Observed annotation forms:
- `<CJK>` (dominant)
- Explicit Unicode names for a small non-CJK block (box-drawing symbols and one halfwidth symbol)

Examples visible in this chunk:
- `<U8D04>     /xf0/xf4     <CJK>`
- `<U2554>     /xf9/xdd     BOX DRAWINGS DOUBLE DOWN AND RIGHT`
- `<UFFED>     /xf9/xfe     HALFWIDTH BLACK SQUARE`
- `<U0002A3A9>`-style supplementary-plane notation appears heavily in the FA-FE lead-byte region.

### 2) Section markers and file-level closure
- `END CHARMAP` appears once.
- `WIDTH` appears once.
- `END WIDTH` appears once.

This chunk provides the visible closeout markers for both sections.

### 3) WIDTH entries visible
Seven width assignments are present, all assigning width `2`:
- `<U43F0>...<U31CE> 2`
- `<U0002A3A9>...<UFF5A> 2`
- `<U4E00>...<U8FB5> 2`
- `<U30FD>...<U30F6> 2`
- `<U31CF>...<U2EE3> 2`
- `<U7881>...<U256F> 2`
- `<U4E42>...<U79D4> 2`

Note: these ranges are recorded exactly as written; several are not monotonic by scalar value (`start > end` numerically), so interpretation depends on charmap/localedef range semantics rather than naive numeric interval logic.

## Data Profile (Chunk-Local)

### Mapping counts and integrity (this chunk only)
- Total lines in chunk: `2,199`
- Complete mapping lines in this chunk: `2,153`
- One boundary-truncated carry-over line at chunk start:
  - ` /xf0/xf3     <CJK>` (Unicode key is missing in this chunk and must come from chunk `00002`)
- No duplicate Unicode keys within this chunk.
- No duplicate encoded byte pairs within this chunk.
- No replacement characters (`U+FFFD`) introduced during UTF-8 decode of this slice.

### Lead-byte coverage in this chunk
Observed lead bytes span:
- `0xF0` through `0xFE` (15 lead-byte groups, contiguous)

Per-lead behavior:
- `F1`-`F8`: full BIG5-style trail set (`0x40-0x7E`, `0xA1-0xFE`) -> `157` entries each.
- `F0`: only tail fragment here (`0xF4-0xFE`) -> `11` entries (because this chunk starts mid-block).
- `F9`: `157` entries, including the non-`<CJK>` symbol block at `F9/DD`-`F9/FE`.
- `FA`-`FE`: sparse extension regions (`152-153` entries each), with many supplementary-plane Unicode targets.

### Unicode space composition (this chunk only)
- BMP mappings: `1,865`
- Non-BMP mappings: `288`
- Min Unicode value in this chunk: `U+347A`
- Max Unicode value in this chunk: `U+2F8A6`
- No surrogate-range or private-use mappings detected in this chunk.

## Control Flow / Processing Semantics
No executable logic exists in-file, but parser-relevant flow is visible:
1. Continue consuming mapping rows in `CHARMAP` format.
2. Stop CHARMAP parsing at `END CHARMAP`.
3. Enter `WIDTH` section.
4. Apply width assignments (all `2` in this chunk).
5. Stop width parsing at `END WIDTH`.

Operationally, this chunk is the terminal state transition for the file from mapping ingestion to width metadata completion.

## Dependencies
- Depends on glibc/localedef charmap grammar support for:
  - `<U...>` Unicode tokens (4- and 8-hex forms)
  - `/xHH` byte escapes
  - Section sentinels (`END CHARMAP`, `WIDTH`, `END WIDTH`)
  - Width range syntax (`<U...>...<U...> N`)
- Depends on consumer behavior for non-monotonic-looking width ranges (must follow charmap semantics, not simplistic numeric range assumptions).
- Depends on previous chunk boundary for one truncated opening mapping line.

## Risks and Maintenance Concerns
- Boundary-fragment risk:
  - First line is incomplete in this slice (`/xf0/xf3` missing Unicode key), so per-chunk standalone parsing will fail unless chunk stitching is applied.
- Width-range interpretation risk:
  - Several width entries look numerically reversed; tooling that assumes `start <= end` numerically may mis-handle them.
- Extension-plane handling risk:
  - Heavy use of non-BMP code points in FA-FE region requires robust Unicode scalar parsing in downstream tooling.
- Data-table brittleness:
  - Large hand-maintained mapping tails are vulnerable to subtle omissions/reservations; this chunk appears internally consistent but full-file validation is still required for global guarantees.

## Unresolved Cross-Chunk References
- The missing Unicode key for chunk-start fragment ` /xf0/xf3     <CJK>` must be taken from chunk `00002`.
- Width ranges reference code points that originate earlier in the file (for example `U+43F0`, `U+31CE`, `U+2A3A9`, `U+FF5A`); correctness depends on cross-chunk presence/ordering validation.
- Global invariants (whole-file uniqueness, full forward/reverse round-trip behavior, reserved-slot policy) cannot be proven from this chunk alone and require combined analysis of chunks `00001`+`00002`+`00003`.

## Conclusion
This final chunk closes `BIG5-HKSCS` with:
- The last CHARMAP mappings (lead-byte region `F0`-`FE`, including symbol and supplementary-plane assignments),
- An explicit `END CHARMAP`,
- A complete `WIDTH` section assigning double-width (`2`) for seven declared ranges,
- And `END WIDTH` at EOF.
