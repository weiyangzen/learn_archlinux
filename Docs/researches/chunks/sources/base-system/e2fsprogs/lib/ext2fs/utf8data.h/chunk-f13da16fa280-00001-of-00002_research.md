# Chunk Research: `sources/base-system/e2fsprogs/lib/ext2fs/utf8data.h` (`chunk-f13da16fa280-00001-of-00002`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `330943` bytes.
- Chunk size observed: `262144` bytes.
- Chunk SHA-256: `605c33ebcf214d79d90d540fb25931b7c4a22f6bc1eb622acd6c9c8587a3db5b`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This header is generated data for UTF-8 normalization/casefold logic in e2fsprogs ext2fs.
- In this chunk, content is declaration-heavy and data-heavy: compile-time constants plus a large encoded byte table.
- No function bodies are present in the visible range.

## Visible APIs / declarations
Visible top-level declarations and guards:

1. Include contract guard (lines 2-4)
- `#ifndef __INCLUDED_FROM_UTF8NORM_C__`
- `#error Only nls_utf8-norm.c should include this file.`
- `#endif`

2. Version constant (line 6)
- `static const unsigned int utf8vers = 0xc0100;`

3. Age/version table (line 8)
- `static const unsigned int utf8agetab[] = { ... };`
- Contains ascending version-like markers from `0` to `0xc0100`.

4. Offset/index tables keyed by version marker
- `static const struct utf8data utf8nfdicfdata[] = { ... };` (line 34)
- `static const struct utf8data utf8nfdidata[] = { ... };` (line 60)

5. Main encoded payload
- `static const unsigned char utf8data[64256] = { ...` (starts line 86)
- Initializer does not close in this chunk.

## Visible data layout and content

### `utf8agetab[]`
- 23 entries visible.
- Ordered sequence:
`0, 0x10100, 0x20000, 0x20100, 0x30000, 0x30100, 0x30200, 0x40000, 0x40100, 0x50000, 0x50100, 0x50200, 0x60000, 0x60100, 0x60200, 0x60300, 0x70000, 0x80000, 0x90000, 0xa0000, 0xb0000, 0xc0000, 0xc0100`.

### `utf8nfdicfdata[]`
- 23 `(version, offset)` style entries.
- Pattern in visible data:
- Early versions map to offset `0`.
- `0x30200` maps to `1792`.
- `0x40000` through `0xc0100` map to `3200`.

### `utf8nfdidata[]`
- 23 `(version, offset)` style entries.
- Pattern in visible data:
- Early versions map to `896`.
- `0x30200` maps to `2496`.
- `0x40000` through `0xc0100` map to `20736`.

### `utf8data[64256]`
- Massive byte-literal initializer (hex bytes) with inline section labels.
- Visible labels in this chunk:
- `/* nfdicf_30100 */` (line 87)
- `/* nfdi_30100 */` (line 144)
- `/* nfdicf_30200 */` (line 201)
- `/* nfdi_30200 */` (line 246)
- `/* nfdicf_c0100 */` (line 291)
- `/* nfdi_c0100 */` (line 1388)
- Chunk ends in the middle of this initializer (line 3270), confirming payload continuation into chunk 2.

## Control flow (within this chunk)
- No executable control flow is defined here: no functions, loops, branches, or calls.
- Effective behavior is static initialization only.
- Runtime logic must be in the consumer (`nls_utf8-norm.c`) which interprets these tables/bytes.

## Dependencies

### Compile-time dependencies visible here
- Macro contract: `__INCLUDED_FROM_UTF8NORM_C__` must be defined by including translation unit.
- Type dependency: `struct utf8data` is used but not defined in this chunk; definition must come from the includer context.

### Runtime coupling (inferred from visible structure)
- Consumer logic must interpret `utf8data` byte encoding consistently with offsets in `utf8nfdicfdata` / `utf8nfdidata`.
- `utf8vers` and `utf8agetab` likely gate version compatibility/selection; mismatch with consumer assumptions would break normalization behavior.

## Risks and fragility
- Generated artifact risk: file explicitly says generated and not for manual editing.
- Opaque encoding risk: byte payload is compact and non-self-describing; accidental edits are difficult to review safely.
- Tight include coupling: hard compile error outside expected include path/context.
- Partial-chunk analysis risk: this chunk truncates inside an array initializer, so completeness/integrity cannot be confirmed without chunk 2.

## Unresolved cross-chunk references (must inspect `00002-of-00002`)
1. Closure of `utf8data` initializer (`};`) and any trailing declarations/macros.
2. Full extent of `nfdi_c0100` block started in this chunk.
3. End-of-array semantics (padding/sentinels/terminators if present).
4. Any post-table metadata or helper constants beyond byte `262144`.

## Evidence notes
- Total decoded lines in this chunk: `3270`.
- This chunk has unbalanced braces when considered in isolation (`{` count exceeds `}` by one), consistent with mid-initializer truncation.
- Last visible bytes terminate mid-row after `...,0xd2,0x0c,` confirming continuation.
