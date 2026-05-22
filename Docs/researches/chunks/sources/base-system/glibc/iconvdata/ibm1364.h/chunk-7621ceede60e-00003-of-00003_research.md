# Chunk Research: `sources/base-system/glibc/iconvdata/ibm1364.h` (chunk-7621ceede60e-00003-of-00003)

## Scope
- Analyzed byte range: `524288-730834` from `sources/base-system/glibc/iconvdata/ibm1364.h`.
- This is the terminal chunk of the file and includes the final `};` plus `#endif /* _IBM1364_H */`.
- Content is data-only in this range (no functions, macros, or control statements besides closing delimiters).

## Visible Structures in This Chunk
- Continues a large C array initializer of 2-byte string literals in the form `"\\xNN\\xNN"`.
- This chunk starts mid-initializer and ends at the array close; the declaration header (array name/type) is in earlier chunks.
- Final tokens present here:
  - `};`
  - `#endif /* _IBM1364_H */`

## Data Characteristics
- Parsed entries visible in this chunk: `16745` 2-byte elements.
- Zero/sentinel entries: `"\\x00\\x00"` appears `2788` times in this chunk.
- First non-zero entry in this chunk: index `2` (chunk-local) => `(0x65, 0x7c)`.
- Last non-zero entry in this chunk: index `16744` => `(0x42, 0xe0)`.

### Notable Data Regions
- **Large contiguous output-code run**:
  - Chunk-local indices `14178..16057` form a contiguous progression from `(0xD4,0x41)` through `(0xDD,0xFD)`.
  - This matches an EBCDIC-like trail-byte walk (`0x41-0x7F`, `0x81-0xFD`) across incrementing lead bytes.
  - Interpretation: this region appears to encode a large block mapping to a densely packed target code-space window.
- **Dense hole/unmapped regions**:
  - Longest zero run is length `145` at indices `16102..16246`.
  - Additional long zero runs appear earlier and near tail, indicating sparse mapping and reserved/unmapped slots.
- **Terminal mixed tail**:
  - After the contiguous run, there is a short non-zero cluster (e.g., `0x50 0x5e`, `0x50 0xd1`, ...), then another large zero block, then a final compact cluster ending with `0x42 0xe0`.

## Implied API/Behavior (from data shape)
- No callable API is declared in this chunk.
- The data layout strongly indicates it is part of lookup tables consumed by glibc `iconv` conversion logic for IBM1364.
- `"\\x00\\x00"` is used as an in-band sentinel for unmapped/invalid code points in table-driven conversion.
- The contiguous `(0xD4,0x41)..(0xDD,0xFD)` segment likely supports a fast direct mapping region (dense assigned range with few/no holes).

## Control Flow
- No executable control flow appears in this chunk.
- Only structural close-out of earlier declarations/guards:
  - Array initializer terminator `};`
  - Include guard terminator `#endif /* _IBM1364_H */`

## Dependencies
- **Upstream in same file (earlier chunks)**:
  - Array declaration name/type/constness.
  - Any companion index tables or range metadata that determine how these entries are addressed.
- **External glibc iconv framework**:
  - Generic table-walk conversion code (not in this chunk) interprets these entries and sentinel zeros.
- No includes or external symbols are directly referenced inside this chunk text.

## Risks / Maintenance Concerns
- **Silent corruption risk**: this is dense positional mapping data; any insertion/deletion/reordering breaks index semantics globally.
- **Sentinel ambiguity risk**: if a valid mapping could ever be `0x0000`, sentinel reuse would be ambiguous (depends on external conversion logic guarantees).
- **Reviewability risk**: high-volume hex literals are difficult to audit manually; accidental edits are hard to detect without automated checks.
- **Boundary risk**: this chunk starts/ends mid-structure; chunk-local edits could desynchronize with declaration size/expected table lengths defined earlier.

## Unresolved Cross-Chunk References
These are not resolvable from this byte range alone:
- Exact C identifier and type of the array being terminated here.
- Whether this is the primary mapping table or a subsidiary extension table.
- How chunk-local index positions map to source encoding code points (requires leading metadata/range tables in earlier chunks).
- Validation invariants (expected table length, legal lead/trail ranges, and fallback behavior) defined elsewhere in file/module.

## Worker Notes
- Per instruction, only this chunk report was created.
- Did not perform per-file merged reconciliation report generation.
