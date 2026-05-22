# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00008-of-00010)

## Scope
- Byte range analyzed: `1835008..2097152` (262,144 bytes).
- Local chunk line count: 4,682 lines.
- Approximate global file line span for this byte window: `G27489..G32170`.
- Boundary condition: chunk starts and ends mid-line/mid-entry.

## High-level Summary
This chunk is entirely table data within the `from_ucs4` mapping area, using C designated initializers like:

- `[0xNNNN] = "\\xAA\\xBB\\xCC",`

The entire visible data belongs to the already-declared table:

- `const char __cns11643_from_ucs4p2_tab[][3]` (declaration is earlier at `G24818`, outside this chunk).

No function bodies, runtime branches, or macros are introduced in this window.

## Visible APIs / Symbols
### No new symbol declarations in this chunk
- This byte range contains only initializer entries; it does not include a `const ... =` declaration line.

### Actively populated symbol (declared earlier)
- `__cns11643_from_ucs4p2_tab[][3]` is being populated throughout the chunk.
- Evidence from file context:
  - declaration: `G24818`
  - this chunk starts with entries around key `0x1fdd/0x1fe0` and continues through key `0x54a8` (with `0x54a9` cut by chunk end).

## Data Layout and Semantics
### Entry encoding format
- Every complete entry matches: `[index] = "\\xNN\\xNN\\xNN"`.
- 3-byte payload is opaque in this slice but consistent with CNS11643 encoded triple representation used elsewhere in this file.

### Coverage statistics in this chunk
- Parsed complete entries in this byte window: **9,361**.
- First complete parsed key in-window: `0x1fe0`.
- Last complete parsed key in-window: `0x54a8`.
- The chunk includes truncated fragments at both edges:
  - Start begins with tail text: `f] = "\\x0f\\x6c\\x26",` (partial prior entry key token).
  - End stops at: `[0x54a9] = "\\x` (payload truncated).

### Observed first-byte set in payload (byte1 of `\xAA\xBB\xCC`)
- Values observed: `{0x03, 0x04, 0x05, 0x06, 0x07, 0x0f}`.
- This indicates multiple CNS planes/groups are represented in this range of the table.

### Sparsity behavior
- Indices are non-contiguous; omitted indices rely on C zero-initialization for unmapped entries.

## Control Flow
- No executable control flow appears in this chunk.
- This is static data consumed by conversion routines defined elsewhere in the file.

## Dependencies
### Direct dependencies (visible/implied)
- C designated initializer support.
- C string-escape byte literal parsing (`"\xNN"`).
- External conversion logic (outside this byte range) that indexes `__cns11643_from_ucs4p2_tab` and interprets `3-byte` entries.

### Cross-chunk structural dependency
- Table declaration and generation commentary are in earlier chunks (`G24818` and nearby comments).
- Table termination (`};`) is not in this chunk and must be resolved later.

## Risks and Maintenance Concerns
1. Boundary truncation hazards
- The chunk starts and ends inside entries; isolated edits here can easily corrupt C syntax if not checked with full-file context.

2. Unmapped-entry interpretation
- Sparse designated initializers imply zero-filled holes; consumers must treat `\x00\x00\x00` as unmapped/invalid mapping.

3. Opaque payload contract
- The meaning of payload byte-1 (`0x03/0x04/0x05/0x06/0x07/0x0f`) is not documented in this window; misuse in consumer logic could map to wrong CNS plane.

4. Large static table fragility
- Manual edits are error-prone (index ordering gaps, accidental duplicate keys, malformed escape sequences).

## Unresolved Cross-Chunk References
1. Full semantic contract for 3-byte values
- Requires locating conversion functions that decode these triples (outside this chunk).

2. Completion and closing of `__cns11643_from_ucs4p2_tab`
- This chunk is mid-table; end-of-table is in a later byte range.

3. Adjacent table boundaries
- Previous chunk contains earlier portion of same table; next chunk continues from truncated `[0x54a9]`.

4. Validation behavior
- Bounds checks and error behavior for missing entries are implemented elsewhere and not visible here.

## Concrete Anchors (global lines)
- Chunk first full visible entry line: `G27490` (`[0x1fe0] = "\\x05\\x7a\\x28", ...`).
- Nearby context just before chunk start: `G27489` contains `[0x1fdd]` and `[0x1fdf]` in full file, but chunk starts inside that line.
- Chunk last full visible entry line: `G32170` includes `[0x54a8] = "\\x05\\x34\\x33",` and starts `[0x54a9]` before truncation.

## Worker Notes
- Analysis was restricted to the specified byte range.
- No per-file merged/final report was produced.
- Only this chunk output file was added.
