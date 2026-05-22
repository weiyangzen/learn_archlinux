# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00006-of-00010)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/cns11643.c`
- Byte range analyzed: `1310720..1572864` (length `262144` bytes)
- Approximate line coverage: `18114..22795`
- Analysis limited strictly to this chunk.

## What Is Present In This Chunk
- This chunk is a **middle segment of `__cns11643_from_ucs4p0_tab[][3]`**, the UCS plane-0 CJK ideograph reverse-mapping table (UCS -> CNS11643 code triple).
- Entries are designated initializers in the form:
  - `[0xNNNN] = "\xAA\xBB\xCC",`
- Chunk boundaries are not aligned to C syntax boundaries:
  - Starts with the tail of a prior entry value (`"\x02\x2f\x49",`) which belongs to index `0x2f5a` from the previous chunk.
  - Ends in the middle of entry `[0x577e] = "\x02\x...` and continues in the next chunk.

## Visible APIs / Config / Data
- **APIs:** None (no functions/macros declared or defined in this slice).
- **Config knobs:** None.
- **Data visible:** sparse designated-index mapping entries for `__cns11643_from_ucs4p0_tab`.

### Extracted Data Characteristics (this chunk only)
- Parsed complete entries: `9362`
- Parsed index min/max: `0x2f5b .. 0x577e`
- Index span size: `10276`
- Missing designated indices within span (holes): `914`
- Equivalent UCS code point coverage represented by these indices (table offset `+0x3400`):
  - `U+635B .. U+8B7E`

### Value-byte Distribution (first byte `AA` of `\xAA\xBB\xCC`)
- `0x01`: `2662`
- `0x02`: `4128`
- `0x03`: `2041`
- `0x04`: `400`
- `0x05`: `25`
- `0x06`: `17`
- `0x07`: `8`
- `0x0f`: `80`

Interpretation (inferred from surrounding file comments/table design): first byte encodes CNS11643 plane/group discriminator, while the latter two bytes encode row/cell-like position within that plane.

## Control Flow
- No executable logic in this chunk.
- Tokens such as `{`, `}`, `if`, `for`, `while`, `switch`, `return` are absent in the byte-sliced content.
- Behavior is declarative: runtime conversion logic elsewhere indexes this table.

## Dependencies
- **Intra-file dependencies:**
  - Depends on prior chunk for the start of the first entry and valid syntax continuity.
  - Depends on next chunk for completion of trailing entry and eventual table close.
- **Type/symbol context dependency:**
  - Table declaration and semantics are established earlier in-file at line `12655`:
    - `const char __cns11643_from_ucs4p0_tab[][3] =`
  - Generation/format comments defining index origin (`U+3400` base) are outside this chunk body.
- **Runtime dependency (not in this slice):**
  - iconv conversion routines elsewhere in glibc consume this table for Unicode->CNS11643 mapping.

## Risks / Maintenance Concerns
- **Chunk-boundary truncation:** first and last entries are partial; naive per-chunk parsers can misparse syntax or lose boundary mappings.
- **Sparse designated indices:** missing indices are intentional unmapped slots; consumers must preserve "absent means unmapped" behavior.
- **Opaque escaped triples:** accidental tooling changes (encoding normalization, escaping changes, signed-char assumptions) can silently corrupt mappings.
- **High-density static data:** manual edits have high risk of off-by-one/index misalignment and are difficult to audit visually.

## Unresolved Cross-Chunk References
- Entry `[0x2f5a]` starts in previous chunk and is only completed at the beginning of this chunk.
- Entry `[0x577e]` starts in this chunk and is completed in the next chunk.
- Table terminator (`};`) and transition to the next declaration are not present within this byte range.
- Actual call sites and error-handling behavior for unmapped indices are outside this chunk.

## Worker Conclusion
- This chunk is pure static mapping data inside `__cns11643_from_ucs4p0_tab`, covering a large mid-range of UCS plane-0 CJK ideographs.
- No control flow or API logic is introduced here; primary concerns are data integrity, boundary continuity, and preserving sparse-index semantics.
