# Chunk Research: `sources/base-system/glibc/iconvdata/cns11643.c` (chunk-df89cbfc9464-00001-of-00010)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/cns11643.c`
- Analyzed byte range: `0-262144` (inclusive start, exclusive end)
- This report covers only content visible in this chunk.

## High-level summary
This chunk contains:
- File header/license and generation notes.
- `#include <stdint.h>`.
- A complete definition of plane-2 mapping table:
  - `const uint16_t __cns11643l2_to_ucs4_tab[]`
- Start of plane-3 mapping table:
  - `const uint32_t __cns11643l3_to_ucs4_tab[]`
  - Table is not complete in this chunk; chunk ends mid-entry.

There are no C functions or executable control-flow constructs in this chunk. It is primarily static mapping data used by glibc iconv conversion logic elsewhere.

## Visible APIs / symbols

### 1) `__cns11643l2_to_ucs4_tab`
- Declaration starts at line 60 (byte offset ~2191 in file/chunk):
  - `const uint16_t __cns11643l2_to_ucs4_tab[] = { ... };`
- Closed in this chunk at line 1975 (byte offset ~151413).
- Data characteristics (from this chunk):
  - 7650 designated entries parsed.
  - Index range: `[0x0000 .. 0x1de1]`.
  - Indices are contiguous and unique within this table.
  - Value range observed: `[0x4e07 .. 0x9fa4]`.

### 2) `__cns11643l3_to_ucs4_tab` (partial)
- Declaration starts at line 2001 (byte offset ~152129):
  - `const uint32_t __cns11643l3_to_ucs4_tab[] = { ...`
- Not closed in this chunk.
- Parsed entries visible before truncation:
  - 5636 entries parsed.
  - Index range observed: `[0x0000 .. 0x1603]`.
  - Indices observed are contiguous and unique in visible portion.
- Contains values beyond BMP (e.g., `0x2f8af`, `0x2f921`, `0x2f9f5`, `0x2fa19`), which explains `uint32_t` element type.
- Final visible token is syntactically cut at chunk boundary (`[0x1603] = 0x456...`), so the last value cannot be considered complete/reliable from this chunk alone.

## Config/data generation notes found in comments

### Header comments
- Declares this file as "Mapping tables for CNS 11643, planes 2 to 7 handling."
- Mentions Unicode mapping inputs and manual merge process:
  - External files referenced in comments: `CNS11643.TXT`, `UNIHAN.TXT`.
  - Notes a specific manual duplicate resolution:
    - `U+5344 = plane 1, 0x243F = plane 3, 0x2138`.

### Table generation scripts (commented documentation)
- For plane 2 table:
  - Uses `grep -E '^0x2' CNS11643.TXT | awk ... | perl tab.pl`
  - `tab.pl` computes compact table index with:
    - `local($c)=hex($cns)-0x22121;`
    - index expression: `int($c / 256) * 94 + ($c & 0xff)`
- For plane 3 table:
  - Similar process using `grep -E '^0x3' ...`
  - Base changes to:
    - `local($c)=hex($cns)-0x32121;`
  - Same compact index expression.

These comments are effectively the "configuration"/build recipe for regenerating tables.

## Control flow and logic in this chunk
- No runtime C control flow (no `if`, `switch`, loops, function bodies).
- Runtime behavior implied by data-only design:
  - External conversion code likely indexes these arrays directly using precomputed CNS codepoint offsets.
- Only algorithmic logic visible is in documentation comments (Perl snippet used offline for table generation).

## Dependencies

### Direct compile dependency
- `#include <stdint.h>` for `uint16_t` / `uint32_t` types.

### Implied intra-repo/runtime dependencies
- Symbols are non-`static` globals and are likely consumed by other CNS11643/iconv conversion units (not visible in this chunk).
- Correctness depends on consistent index derivation between producer (generation script formulas) and consumer (iconv lookup logic elsewhere).

### External data/toolchain dependencies (documented, not compiled)
- Mapping source files referenced in comments:
  - Unicode mapping text files (`CNS11643.TXT`, `UNIHAN.TXT`).
- Tooling used in comments:
  - `grep`, `awk`, `sed`, `sort`, `uniq`, `perl`.

## Risks and quality observations
1. Chunk-boundary truncation risk
- The plane-3 table is cut mid-entry at chunk end, so this slice cannot independently confirm syntax or final value integrity for the trailing entry.

2. Manual-merge correctness risk
- Comments document at least one manual duplicate resolution case (`U+5344`), implying historical/manual curation points that can regress if regeneration scripts/process are rerun inconsistently.

3. Type-width sensitivity
- Plane-2 uses `uint16_t` (BMP-range values in visible data), while plane-3 uses `uint32_t` and includes non-BMP code points. Any consumer treating all tables as 16-bit would corrupt mappings for supplementary-plane code points.

4. Tight coupling to indexing formula
- The compact/no-hole layout relies on exact index math (`int($c / 256) * 94 + ($c & 0xff)`) and plane-specific bases (`0x22121`, `0x32121`). Any mismatch in consuming code causes systematic mis-indexing.

## Unresolved / cross-chunk references
These require later chunks (or other files) to resolve:

1. Completion and closure of `__cns11643l3_to_ucs4_tab`
- Need subsequent chunk(s) to confirm full table size and terminating `};`.

2. Additional tables for planes 4-7
- File header says planes 2..7; only plane-2 complete + start of plane-3 are visible here.

3. Consumer-side usage
- Need other iconv source files to verify how indices are computed and bounds-checked when reading these tables.

4. Symbol linkage/visibility expectations
- Need broader file and/or build context to confirm whether these globals are referenced directly, via generated headers, or via included C fragments.

## Concrete anchors from this chunk
- `#include <stdint.h>`: line 19.
- `__cns11643l2_to_ucs4_tab` starts: line 60.
- `__cns11643l2_to_ucs4_tab` ends (`};`): line 1975.
- Plane-3 generation comment starts: line 1977.
- `__cns11643l3_to_ucs4_tab` starts: line 2001.
- Chunk ends at line 3411 with truncated final entry.

## What is not present in this chunk
- No function definitions.
- No macros/constants besides designated initializers in tables.
- No error handling paths; this is pure data.
