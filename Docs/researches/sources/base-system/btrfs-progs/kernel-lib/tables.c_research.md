# Research: sources/base-system/btrfs-progs/kernel-lib/tables.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/btrfs-progs/kernel-lib/tables.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/btrfs-progs/kernel-lib/tables.c/chunk-c3ced116b6cc-00001-of-00002_research.md` |
| 2 | 262144-469444 | `Docs/researches/chunks/sources/base-system/btrfs-progs/kernel-lib/tables.c/chunk-c3ced116b6cc-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c3ced116b6cc-00001-of-00002`

# Chunk Research Report

## Scope
- Worker slot: `56`
- Chunk id: `chunk-c3ced116b6cc-00001-of-00002`
- Source: `sources/base-system/btrfs-progs/kernel-lib/tables.c`
- Byte range inspected: `0-262144` (inclusive start, exclusive end)
- Inspection constraint followed: only this byte slice was analyzed.

## High-level Summary
This chunk is dominated by a single large constant lookup table initializer used for RAID6 Galois-field multiplication values. The slice starts at file line 1 and ends in the middle of an inner table row (initializer is not closed in this chunk).

## Visible APIs / Symbols
1. Include dependency
- `#include "kerncompat.h"` at line 1.

2. Global data symbol
- Declaration starts at lines 3-4:
  - `const u8 __attribute__((aligned(256))) raid6_gfmul[256][256] =`
- Interpretation:
  - Element type: `u8` (8-bit unsigned type from `kerncompat.h`).
  - Storage: global, read-only (`const`) table.
  - Alignment: explicitly aligned to 256 bytes.
  - Shape: `256 x 256` bytes (full object should be 65,536 bytes when complete).

No functions, macros, or runtime APIs are defined within the visible chunk.

## Data / Configuration Observed
- Data form: nested brace initializer of hex byte constants.
- The first row (`line 6` onward) is all `0x00` values.
- The second row (`line 40` onward) is identity-like `0x00..0xff` progression.
- Subsequent rows follow deterministic finite-field multiplication patterns (typical RAID6 GF(2^8) table construction).
- Alignment directive `__attribute__((aligned(256)))` is a compile-time layout/performance configuration affecting placement and possibly vectorized access efficiency.

## Control Flow
- No runtime control flow exists in this chunk.
- Behavior is purely compile-time static data initialization.

## Structural State at Chunk End
Using only this byte slice:
- Decoded slice size: `262144` bytes.
- Visible lines inside the slice: `5551`.
- Brace-depth scan result at slice end: `final_depth = 2`.
  - Meaning: still inside outer initializer and an inner row initializer.
- Count of fully-started inner rows seen in this slice: `164` row starts.
- Last fully visible row-start lines in slice: up to line `5514`.
- Next row begins at line `5548`, but is truncated mid-line at line `5551` (`... 0xe2, 0`).

Conclusion: this chunk ends mid-initializer; declaration closure and possible subsequent declarations are out of scope and must be confirmed in chunk 2.

## Dependencies
- Direct header dependency: `kerncompat.h`.
- Implicit compiler dependency: support for GNU-style `__attribute__((aligned(...)))` syntax (or compatible handling in the build toolchain).
- Cross-file linkage dependency: consumers likely reference `raid6_gfmul` via external declarations elsewhere in the project.

## Risks / Engineering Notes
1. Portability risk
- The GNU alignment attribute may be compiler-sensitive on non-GNU-compatible toolchains.

2. Linkage consistency risk
- Since this appears to be a non-`static` global symbol, declaration consistency (`extern` type, qualifiers, dimensions) across translation units is critical.

3. Data integrity risk
- Large hand-embedded lookup tables are error-prone if regenerated or edited manually; correctness depends on exact byte values.

4. Performance/memory tradeoff
- Precomputed table avoids runtime GF multiplication cost but increases `.rodata` footprint and cache pressure.

## Unresolved Cross-Chunk References
These cannot be resolved from chunk `00001` and must be verified in chunk `00002`:
1. Completion of the current inner row that is cut off at line 5551.
2. Closure of the full `raid6_gfmul` initializer and trailing semicolon.
3. Any additional symbols/tables/functions in the remainder of `tables.c`.
4. Whether there are compile-time guards or conditional sections affecting this symbol later in file.

## Notes for Merger Stage
- Do not treat this chunk as a complete per-file analysis.
- Final per-file report should merge with chunk `chunk-c3ced116b6cc-00002-of-00002` before concluding symbol inventory and file-level behavior.

### Chunk 2: `chunk-c3ced116b6cc-00002-of-00002`

# Chunk Research Report

## Scope
- Worker slot: `68`
- Chunk id: `chunk-c3ced116b6cc-00002-of-00002`
- Source: `sources/base-system/btrfs-progs/kernel-lib/tables.c`
- Byte range inspected: `262144-469444` (inclusive start, exclusive end)
- Inspection constraint followed: only this byte slice was analyzed for findings.

## High-level Summary
This chunk finishes the large `raid6_gfmul` table that began in chunk 1, then defines four additional aligned, read-only RAID6 Galois-field lookup tables:
- `raid6_vgfmul[256][32]`
- `raid6_gfexp[256]`
- `raid6_gfinv[256]`
- `raid6_gfexi[256]`

The content is entirely static table data; no functions or runtime logic are present.

## Visible APIs / Symbols
1. Completion of prior symbol
- `raid6_gfmul[256][256]` (definition start is in chunk 1) is completed and closed in this chunk.
- Role: 8-bit GF multiplication lookup matrix used by RAID6 arithmetic.

2. New global data symbols fully visible in this chunk
- `const u8 __attribute__((aligned(256))) raid6_vgfmul[256][32]`
- `const u8 __attribute__((aligned(256))) raid6_gfexp[256]`
- `const u8 __attribute__((aligned(256))) raid6_gfinv[256]`
- `const u8 __attribute__((aligned(256))) raid6_gfexi[256]`

3. Symbol properties
- All are global (non-`static`) `const u8` data.
- All use explicit `__attribute__((aligned(256)))` alignment.

## Data / Configuration Observed
1. `raid6_vgfmul[256][32]`
- Size by declaration: `256 * 32 = 8192` bytes.
- Contains 256 rows of 32-byte vectors.
- Values exhibit deterministic GF(2^8) multiplication-derived patterns, structured for vector-friendly lookup access.

2. `raid6_gfexp[256]`
- 256-byte exponent table over RAID6 GF(2^8) field.
- Starts with power progression (`0x01, 0x02, 0x04, ...`) and cycles through field elements.

3. `raid6_gfinv[256]`
- 256-byte multiplicative inverse table for GF(2^8).
- Includes `0x00` at index 0 and inverse mappings for non-zero elements.

4. `raid6_gfexi[256]`
- 256-byte index/exponent-transform style companion lookup table (used alongside `gfexp`/`gfinv` in optimized GF operations).

5. Chunk boundary state
- The chunk begins in the middle of a row from the prior chunk’s `raid6_gfmul` initializer and later closes that initializer.
- After that closure, all four tables above are fully defined within this chunk.

## Control Flow
- No runtime control flow exists in this chunk.
- Behavior is compile-time static data initialization only.

## Dependencies
1. Type dependency
- Uses `u8` type provided via project headers (from prior file context).

2. Compiler/toolchain dependency
- Requires support for GNU-style `__attribute__((aligned(256)))` or compatible handling.

3. Cross-translation-unit dependency
- These symbols are likely consumed through external declarations in other RAID/parity code paths; type/shape consistency is required across declarations.

## Risks / Engineering Notes
1. Data integrity risk
- Large manually embedded tables are brittle; single-byte corruption can silently break parity math.

2. Portability risk
- Attribute syntax and large-alignment semantics can vary across compilers/platforms if GNU compatibility is incomplete.

3. Memory/cache tradeoff
- Precomputed tables reduce runtime GF computation cost but increase `.rodata` footprint and potential cache pressure.

4. Linkage visibility risk
- Non-`static` globals increase coupling; ABI/type mismatches in extern declarations can cause subtle bugs.

## Unresolved Cross-Chunk References
1. Prior-chunk dependency
- The opening and early body of `raid6_gfmul` are not in this chunk; only its completion is visible here.

2. No forward unresolved references in this chunk
- Within this slice, all newly introduced symbols are fully initialized and closed.
- No function bodies or additional deferred declarations appear in this chunk.

## Notes for Merger Stage
- This is chunk `00002-of-00002`; it supplies file-tail symbols and closes the `raid6_gfmul` object started in chunk 1.
- Final per-file synthesis should merge this report with chunk 1 to produce complete file-level coverage.
