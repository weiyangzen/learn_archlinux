# Research: sources/base-system/glibc/iconvdata/gbk.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/gbk.c`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbk.c/chunk-41a78a04a440-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbk.c/chunk-41a78a04a440-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbk.c/chunk-41a78a04a440-00003-of-00004_research.md` |
| 4 | 786432-965995 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbk.c/chunk-41a78a04a440-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-41a78a04a440-00001-of-00004`

# Chunk Research Report: `sources/base-system/glibc/iconvdata/gbk.c` (chunk-41a78a04a440-00001-of-00004)

## Scope
- File: `sources/base-system/glibc/iconvdata/gbk.c`
- Byte range analyzed: `0-262144`
- This report is strictly limited to content visible in this byte range.

## High-level Summary
- This chunk contains:
1. File header/license and core `#include` directives.
2. A compile-time toggle macro: `USE_PRIVATE_AREA` set to `0`.
3. The beginning and a large portion of a static lookup table declaration:
   - `static const uint16_t __gbk_to_ucs[] = { ... }`
- No conversion functions, exported symbols, or runtime control logic are visible yet in this chunk.
- The chunk ends mid-entry (`[0x3a22] = 0x`), confirming truncation inside the array initializer.

## Visible APIs / Config / Data

### Includes / dependencies
Visible includes:
- `<dlfcn.h>`
- `<gconv.h>`
- `<stdint.h>`
- `<stdlib.h>`
- `<string.h>`
- `<wchar.h>`
- `<assert.h>`

Notes from visible evidence:
- Only `stdint.h` is directly justified by visible data type usage (`uint16_t`).
- Other headers are likely used later in the file (outside this chunk) for gconv module plumbing and conversion routines.

### Compile-time configuration
- `#define USE_PRIVATE_AREA 0`

Visible comment states this controls whether GBK-only characters map via Unicode Private Use Area. In this chunk it is explicitly disabled.

### Static data structure: `__gbk_to_ucs`
- Declaration:
  - `static const uint16_t __gbk_to_ucs[] = { ... }`
- Purpose (from comment): conversion table to UCS-4 (though stored as 16-bit values in this table segment).
- Generation note included inline:
  - A Perl snippet maps GBK code points into array indices with formula:
    - `int(($g - 0x8140) / 256) * 192 + (($g - 0x8140) & 0xff)`

Observed properties in this chunk:
- Parsed complete entries in-range: `13336`
- First observed entry: `[0x0000] = 0x4e02`
- Last complete observed entry: `[0x3a21] = 0x5dcd`
- Next entry is truncated: `[0x3a22] = 0x` (incomplete)
- Sparse designated initializer usage with holes:
  - Missing index count (within `0x0000..0x3a21`): `1546`
  - Missing index segments: `162`
  - Repeating omissions include periodic boundaries such as `0x003f`, `0x00bf`, `0x00ff`, etc.
- Value range observed in this chunk:
  - min: `0x00a4`
  - max: `0xffe5`
- Content mix includes CJK ideographs and punctuation/symbol blocks (consistent with GBK repertoire mapping patterns).

## Control Flow (within this chunk)
- No executable control flow is present.
- The chunk is declarative: macro definitions and static table initialization only.

## Dependency Relationships (visible/inferred)
- `__gbk_to_ucs` is a foundational dependency for GBK decoding (byte sequence -> Unicode code point) in later conversion routines.
- `<gconv.h>` presence indicates this table is expected to be consumed by glibc gconv entrypoints in unseen portions.
- `USE_PRIVATE_AREA` likely gates alternate mapping behavior in logic outside this chunk.

## Risks / Maintenance Concerns
- Table truncation at chunk boundary means this segment alone is non-compilable if isolated; correctness must be verified with subsequent chunks.
- Manual edits are high-risk:
  - Designated-index tables can silently introduce wrong mappings when indices are shifted or sparsity assumptions are broken.
- Semantic risk in 16-bit storage:
  - The visible table uses `uint16_t`; if any mappings require non-BMP code points, handling must be validated in other chunks (none visible here).
- Config risk:
  - `USE_PRIVATE_AREA` fixed to `0` can create behavior differences vs systems expecting private-use mappings; actual impact depends on downstream logic not visible here.

## Unresolved Cross-chunk References
The following must be resolved in later chunks of the same file:
1. Completion of `__gbk_to_ucs[]` and closing `};`.
2. Any reverse mapping tables (Unicode -> GBK) and their compression/index strategy.
3. Actual gconv conversion functions/macros using this table.
4. Error handling behavior for unmapped entries and invalid byte sequences.
5. Whether `USE_PRIVATE_AREA` is referenced conditionally and how it changes mapping outcomes.
6. Module registration / symbol export glue (likely involving `<gconv.h>` and possibly `<dlfcn.h>`).

## Chunk Boundary Facts
- Total source file size: `965995` bytes (context check only).
- Chunk analyzed bytes: `262144`.
- Decoded lines in this chunk: `3399`.
- Last line content at boundary: `  [0x3a22] = 0x`
- Chunk does **not** end with newline (`endswith_newline: false`), consistent with mid-token cut.

### Chunk 2: `chunk-41a78a04a440-00002-of-00004`

# Chunk Research: `sources/base-system/glibc/iconvdata/gbk.c` (bytes 262144-524288)

## Scope
- Analyzed only byte range `262144-524288` from `sources/base-system/glibc/iconvdata/gbk.c`.
- This chunk contains:
  - Tail section of a UCS4 decode lookup table (`... = 0x....` entries), likely part of `to_ucs4` data started in a previous chunk.
  - Eight complete `from_ucs4` static mapping table declarations (`__gbk_from_ucs4_tab1` to `__gbk_from_ucs4_tab8`).
  - Beginning of `__gbk_from_ucs4_tab8` content, which is cut mid-entry at the end of this chunk.

## Visible APIs / Data Structures

### 1) Tail of decode table (`GBK -> UCS4` direction)
- Chunk starts in the middle of dense designated initializer data:
  - Form: `[0xNNNN] = 0xMMMM`
  - Example at chunk-local line 1: `[0x3a23] = 0x5371`
- This section continues through high Unicode values and includes conditional area:
  - CJK compatibility/private-style values like `0xf92c`, `0xfa0c`, etc.
  - `#if USE_PRIVATE_AREA` block maps a contiguous index run to `0xe815`..`0xe864` (chunk-local lines ~2119-2140).
  - `#else` fallback sets the last shown slot to `0x0000`.
- Table closes with `};` at chunk-local line 2144.

### 2) `from_ucs4` encode tables (`UCS4 -> GBK` direction)
The chunk defines these static arrays (all are `static const char ...[][2]`):
- `__gbk_from_ucs4_tab1` at line 2166
- `__gbk_from_ucs4_tab2` at line 2197
- `__gbk_from_ucs4_tab3` at line 2237
- `__gbk_from_ucs4_tab4` at line 2283
- `__gbk_from_ucs4_tab5` at line 2313
- `__gbk_from_ucs4_tab6` at line 2361
- `__gbk_from_ucs4_tab7` at line 2452
- `__gbk_from_ucs4_tab8` at line 2566

Observed schema:
- Keys are offsets from a base UCS4 codepoint (comment documents base for each table).
- Values are 2-byte GBK output sequences written as C string byte escapes (e.g. `"\xa1\xe8"`, `"\x81\x40"`).
- Sparse designated initializers are used; unmapped entries are implicitly zero-initialized.

## Table-generation Metadata Embedded in Chunk
Each table has a comment documenting reproducible generation from `gbk.txt` via `awk | sort | grep | perl tab.pl`.
The shared `tab.pl` logic:
- Parses `ucs4 gbk` pairs.
- Converts hex.
- Emits initializer using index `($u - BASE)` and two-byte GBK payload.

Per-table grep filters and index bases seen in this chunk:
- `tab1`: `grep -E '^0x00'`, base `0x00a4` (`$u - 0xa4`)
- `tab2`: `grep -E '^0x03'`, base `0x0391`
- `tab3`: `grep -E '^0x04'`, base `0x0401`
- `tab4`: `grep -E '^0x20'`, base `0x2010`
- `tab5`: `grep -E '^0x2[12]'`, base `0x2103`
- `tab6`: `grep -E '^0x2[4-6]'`, base `0x2460`
- `tab7`: `grep -E '^0x3[0-3]'`, base `0x3000`
- `tab8`: `grep -E '^0x[4-9]'`, base `0x4e00`

## Control Flow / Execution Logic Visible in This Chunk
- No runtime conversion functions/macros are defined in this byte range.
- The only procedural logic is inside explanatory comments (the Perl snippet) used to generate static table data offline.
- Runtime control flow is therefore implicit and external to this chunk:
  - Converter code elsewhere indexes these tables by computed UCS4 deltas.
  - Zero/default entries imply "no mapping" behavior handled by code outside this chunk.

## Dependencies (In-chunk and External)
- Compile-time symbol dependency: `USE_PRIVATE_AREA` affects a subsection of decode table data.
- Data dependency: `gbk.txt` and an external generation script (`tab.pl`) are the documented source of mapping content.
- Runtime dependency (cross-chunk / cross-file): iconv conversion logic that consumes `__gbk_to_ucs4` and `__gbk_from_ucs4_tab*` tables is not shown here.

## Data Characteristics and Semantics
- Mixed mapping bands are clearly segmented by Unicode region via table partitioning.
- `tab7` includes punctuation/CJK symbol ranges and kana-like blocks (`0x3000`-based).
- `tab8` is the main CJK ideograph-heavy region (`0x4e00` base), starts in this chunk and continues beyond chunk end.
- Some encoded bytes use GBK extended lead/trail pairs in `0x81..` range (e.g., `"\x81\x40"`), indicating non-ASCII and non-GB2312-core mappings.

## Risks / Maintenance Notes
- High risk of silent regression if table edits are made manually instead of regenerating from `gbk.txt` + script.
- Sparse designated initializers rely on implicit zero-fill; accidental base/index misalignment can corrupt many mappings without syntax errors.
- `USE_PRIVATE_AREA` branch changes mapping behavior materially; build configuration differences can produce divergent conversion outputs.
- Chunk ends mid-entry (`[0x0c29] =` without value visible), so any local-only parser/validator on this slice will fail unless chunk stitching is applied.

## Unresolved Cross-chunk References
1. Start of the decode table seen at chunk beginning is missing.
- Need previous chunk to identify official symbol name and full range metadata.

2. Continuation and closure of `__gbk_from_ucs4_tab8` are missing.
- Current chunk ends at chunk-local line 3605 with truncated initializer.
- Need next chunk for completion and any following tables/dispatch structures.

3. Runtime conversion machinery is not in this range.
- Need surrounding chunks/file sections for function-level logic, fallback/error handling, and table selection policy.

## Quick Anchors (chunk-local lines)
- Decode-table tail with `USE_PRIVATE_AREA`: ~2119-2143
- Decode-table terminator `};`: 2144
- `__gbk_from_ucs4_tab1` declaration: 2166
- `__gbk_from_ucs4_tab2` declaration: 2197
- `__gbk_from_ucs4_tab3` declaration: 2237
- `__gbk_from_ucs4_tab4` declaration: 2283
- `__gbk_from_ucs4_tab5` declaration: 2313
- `__gbk_from_ucs4_tab6` declaration: 2361
- `__gbk_from_ucs4_tab7` declaration: 2452
- `__gbk_from_ucs4_tab8` declaration: 2566
- Chunk ends during `tab8` data: 3605

### Chunk 3: `chunk-41a78a04a440-00003-of-00004`

# Chunk Research: `sources/base-system/glibc/iconvdata/gbk.c` (chunk-41a78a04a440-00003-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/gbk.c`
- Byte range analyzed: `524288-786432`
- Source line window for this byte range: approximately `7003-10696`
- Chunk-local extracted text lines: `3693`
- Constraint followed: analysis is limited to this chunk only

## Chunk Boundary Context
- The first visible token in this byte slice is a trailing value literal:
  - `"\xc3\xe4",`
- Immediately after that, regular designated entries begin at:
  - `[0x0c2a] = "\x8a\xd3"`
- This indicates the byte slice starts in the middle of a larger initializer line/object (not at a semantic boundary).
- The chunk ends at:
  - `[0x376d] = "\xca\x92",`
- The following source line (`[0x376e] ...`) is outside this chunk, confirming the end is also mid-table.

## Visible APIs / Config / Data
- APIs/functions: none visible in this range.
- Macros/config directives: none visible in this range.
- Type declarations (`static`, `const`, `struct`, `typedef`): none visible in this range.
- Visible content is exclusively mapping data entries in designated-initializer form:
  - `[0xNNNN] = "\xHH\xHH",`

### Data Characteristics (Chunk-Local)
- Parsed designated entries in chunk: `11076`
- Index coverage in visible entries:
  - first index: `0x0c2a`
  - last index: `0x376d`
- Index continuity:
  - contiguous with no gaps within this chunk (`0` missing transitions found)
- Value width:
  - every parsed value is exactly 2 output bytes (`"\xHH\xHH"`)
- Pattern notes:
  - many values are in high-byte ranges (for example prefixes like `\x8b`, `\x8c`, `\x8d`...), mixed with other byte pairs.
  - the chunk appears to be a dense table body rather than sparse exception entries.

## Control Flow
- No control flow exists in this byte window:
  - no `if`, `for`, `while`, `switch`, `return`, or function bodies.
- Runtime behavior is therefore external to this chunk; this chunk contributes static lookup data only.

## Dependencies

### Directly visible dependencies
- None in this chunk (no includes, no referenced symbols, no declarations).

### Implied dependencies
- This data belongs to a larger array/object declared outside this byte range.
- Conversion logic that consumes this table (iconv direction, validation, fallback handling) is defined in other file regions and/or shared glibc iconv framework code.

## Risks
- Data integrity risk:
  - each entry is low-level byte data; a one-byte typo silently changes conversion output.
- Boundary-edit risk:
  - because this chunk starts/ends mid-initializer, manual edits near chunk boundaries can introduce syntax issues not visible from this chunk alone.
- Semantic-audit risk:
  - no local comments or labels explain code point semantics; correctness depends on upstream generation/spec alignment.
- Review fatigue risk:
  - long, repetitive hex tables are difficult to review manually; accidental substitutions are hard to spot.

## Unresolved Cross-Chunk References
- Parent object identity is unresolved in this chunk:
  - array/symbol name not visible.
- Direction semantics are unresolved in this chunk:
  - cannot determine locally whether mapping is Unicode->GBK, GBK->Unicode, or a subtable used by one of those paths.
- Table lifecycle wiring is unresolved in this chunk:
  - no local visibility into how the table is registered/selected by iconv module descriptors.
- Structural delimiters are unresolved in this chunk:
  - opening `{` and closing `};` of the parent initializer are outside this byte window.

## Evidence Anchors
- Start of in-range source lines includes `[0x0c2a]` around file line `7004`.
- End of in-range source lines includes `[0x376d]` at file line `10695`; `[0x376e]` begins on line `10696` and lies beyond this chunk boundary.

### Chunk 4: `chunk-41a78a04a440-00004-of-00004`

# Chunk Research: `sources/base-system/glibc/iconvdata/gbk.c` (chunk-41a78a04a440-00004-of-00004)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/gbk.c`
- Byte range analyzed: `786432-965995`
- Approximate line span in file: `10696-13498`
- Analysis constraint: only content visible in this chunk

## What Is In This Chunk
- This chunk closes the large Unicode-to-GBK mapping table that was already in progress from earlier chunks.
  - Visible tail segment: designated indices from `0x376e` through `0x51a5` (contiguous in this visible segment).
  - Ends with `};`, then immediately defines additional specialized mapping tables.
- New table declarations in this chunk:
  - `__gbk_from_ucs4_tab9` for Unicode private-use range offset from `0xe7c7` (guarded by `#if USE_PRIVATE_AREA`) at `gbk.c:12956`.
  - `__gbk_from_ucs4_tab10` for range offset from `0xfa0c` at `gbk.c:13014`.
  - `__gbk_from_ucs4_tab11` for range offset from `0xfe30` at `gbk.c:13044`.
  - `__gbk_from_ucs4_tab12` for fullwidth punctuation/Latin range offset from `0xff01` at `gbk.c:13086`.
- This chunk also contains the conversion framework wiring and both conversion loop bodies:
  - Charset and direction macros (`CHARSET_NAME`, `FROM_LOOP`, `TO_LOOP`, size constraints) at `gbk.c:13124-13132`.
  - GBK -> UCS4 loop body at `gbk.c:13135-13213`.
  - UCS4 -> GBK loop body at `gbk.c:13216-13494`.
  - Final integration include `#include <iconv/skeleton.c>` at `gbk.c:13498`.

## Visible APIs / Config / Data
- **Module/config macros visible** (`gbk.c:13124-13132`):
  - `CHARSET_NAME "GBK//"`
  - `FROM_LOOP from_gbk`, `TO_LOOP to_gbk`
  - `MIN_NEEDED_FROM 1`, `MAX_NEEDED_FROM 2`
  - `MIN_NEEDED_TO 4` (UCS4 bytes)
  - `ONE_DIRECTION 0` (both directions enabled)
- **Generated-table provenance comments**:
  - `tab9` generation recipe references `gbk.txt | sort | grep '^0xE[78]' | perl tab.pl`.
  - `tab10`, `tab11`, `tab12` include analogous recipe comments with different Unicode filters.
- **Data shape visible**:
  - All mapping tables use designated initializers with two-byte string payloads (`"\xHH\xHH"`).
  - Sparse entries are intentional (unset indices imply empty/zero-initialized entries).
  - `tab9` is compile-time gated by `USE_PRIVATE_AREA` inside its initializer.

## Control Flow (Visible)
### 1) GBK -> UCS4 (`FROM_LOOP`) (`gbk.c:13140-13204`)
- Reads first input byte into `ch`.
- Fast path: ASCII (`<= 0x7f`) maps directly and consumes 1 byte.
- Special single-byte exception:
  - `0x80` maps to Unicode Euro sign `U+20AC` (`gbk.c:13150-13154`).
- Otherwise treats byte as multibyte lead:
  - Rejects lead byte out of `0x81..0xfe`.
  - Requires second byte availability; otherwise returns `__GCONV_INCOMPLETE_INPUT`.
  - Validates second byte with explicit checks:
    - must be `>= 0x40`
    - additionally if lead is `0xfe`, second byte must be `<= 0xa0` (table coverage bound)
  - Computes lookup index: `idx = (ch - 0x81) * 192 + (ch2 - 0x40)`.
  - Fetches `ch = __gbk_to_ucs[idx]`.
  - If lookup result is zero while original lead byte was non-zero, triggers illegal-input handler.
- Writes UCS4 with `put32(outptr, ch)` and advances output by 4 bytes.

### 2) UCS4 -> GBK (`TO_LOOP`) (`gbk.c:13221-13492`)
- Reads one UCS4 code point via `get32(inptr)`.
- Fast path: ASCII (`<= 0x7f`) outputs one byte directly.
- Non-ASCII path uses a large `switch(ch)` with mixed strategies:
  - Direct table lookups (`tab1..tab12` depending on Unicode range).
  - Fixed literal mappings for selected scalars (e.g., diacritics, symbols, compatibility ideographs).
  - Algorithmic two-byte synthesis for contiguous box-drawing/block ranges.
  - Private-use handling: range `0xe7c7 ... 0xe864` maps via `tab9` only if `USE_PRIVATE_AREA`, else forced invalid (`"\0\0"`).
  - Euro sign exception maps `U+20AC -> 0x80`.
  - Default branch calls `UNICODE_TAG_HANDLER(ch, 4)` then sets empty mapping.
- After switch:
  - Empty mapping (`cp[0] == '\0'` and `ch != 0`) -> illegal-output handler.
  - Two-byte output needs capacity check (`outptr + 1 < outend`), otherwise `__GCONV_FULL_OUTPUT`.
  - Writes first byte and optional second byte.
- Advances input by 4 bytes per UCS4 code point.

## Dependencies (Observed / Implied)
- **Direct symbol dependencies visible in this chunk**:
  - Data tables from earlier chunks: `__gbk_from_ucs4_tab1..tab8` and reverse map `__gbk_to_ucs`.
  - Conversion helper macros/functions from iconv infrastructure:
    - `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`
    - `UNICODE_TAG_HANDLER`
    - `put32`, `get32`, `__GCONV_INCOMPLETE_INPUT`, `__GCONV_FULL_OUTPUT`
  - Compiler/GLIBC branch prediction macros: `__builtin_expect`, `__glibc_likely`, `__glibc_unlikely`.
- **File-level framework dependencies visible**:
  - `#include <iconv/loop.c>` twice (once per direction body instantiation).
  - `#include <iconv/skeleton.c>` for top-level gconv plumbing.
- **Build/config dependency**:
  - `USE_PRIVATE_AREA` changes behavior and data availability for private-use mappings.

## Risks and Maintenance Notes
- **Dense table correctness risk**:
  - The tail of the large table and sparse specialized tables are high-volume literal data; a single byte typo silently changes mapping semantics.
- **Range/offset coupling risk**:
  - Each `case A...B` depends on exact offset arithmetic into a corresponding table (`ch - A`). Off-by-one edits can corrupt mappings or cause invalid fallbacks.
- **Conditional behavior risk (`USE_PRIVATE_AREA`)**:
  - Private-use range either maps or hard-fails depending on compile-time flag; behavior differences across builds are intentional but can surprise downstream consumers.
- **Validation subtlety in GBK second byte checks**:
  - The code enforces `ch2 >= 0x40` and caps only the `0xfe` lead branch via table-coverage rule. Remaining invalid second-byte combinations rely on zero entries in `__gbk_to_ucs` plus post-lookup illegal checks.
- **Comment typo risk (non-functional)**:
  - Reverse-direction Euro comment says `CP396` at `gbk.c:13304` while forward comment says `CP936`; likely documentation inconsistency only.

## Unresolved Cross-Chunk References
- `__gbk_to_ucs` declaration, size, and full coverage are outside this chunk.
- `__gbk_from_ucs4_tab1` through `__gbk_from_ucs4_tab8` declarations are outside this chunk.
- Definition site/value of `USE_PRIVATE_AREA` is outside this chunk.
- Exact top-level init/fini and gconv module registration code generated by `skeleton.c` is not visible here.
- Earlier chunk context is required to fully document where the large table that ends near `gbk.c:12992` begins and how its full Unicode span is partitioned.

## Chunk-Local Integrity Observations
- This final chunk transitions from pure data to executable conversion logic.
- The file appears structurally complete within this range:
  - closes remaining data table(s),
  - defines both directional loop bodies,
  - includes loop/skeleton glue.
- No merge/reconcile output was produced here (per worker constraints); only this chunk report file was added.
