# Research: sources/base-system/glibc/iconvdata/big5.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/big5.c`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5.c/chunk-6bc524493916-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5.c/chunk-6bc524493916-00002-of-00003_research.md` |
| 3 | 524288-602302 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/big5.c/chunk-6bc524493916-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6bc524493916-00001-of-00003`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5.c` (chunk `chunk-6bc524493916-00001-of-00003`)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/big5.c`
- Analyzed byte range: `0-262144`
- This report is limited to content fully or partially visible inside this chunk only.

## High-level purpose seen in this chunk
- This chunk begins the GNU libc Big5 conversion implementation file and is dominated by static mapping data.
- It contains:
1. Header/license text and includes.
2. A large forward mapping table `big5_to_ucs` (Big5 code points mapped to Unicode/UCS values).
3. The start of reverse mapping data `from_ucs4_tab1` (Unicode to Big5), truncated at chunk end.

## Visible APIs / symbols
- Included headers:
1. `<dlfcn.h>`
2. `<gconv.h>`
3. `<stdint.h>`
4. `<stdlib.h>`
5. `<string.h>`
6. `<wchar.h>`

- File-scope symbols visible in this chunk:
1. `static const uint16_t big5_to_ucs[13973]` (starts around line 36 in extracted chunk view).
2. `static const char from_ucs4_tab1[256][2]` (starts around line 3544 in extracted chunk view; incomplete in this chunk).

- No callable function definitions are visible in this byte range.
- No macros, structs, or enums are introduced in this visible segment.

## Data structures and encoding details
### 1) `big5_to_ucs[13973]`
- Type: `uint16_t` array.
- Purpose: direct table lookup from normalized Big5 code-space index to BMP Unicode code point.
- Values are sparse-initialized (`[index] = value`) and include punctuation, symbols, kana/phonetics, Greek letters, CJK ideographs, and line-drawing characters.
- Table generation instructions are documented in comments above the array:
1. Parse the `BIG5` charmap.
2. Compute an index using an algorithm that remaps Big5 lead/trail bytes into a compact linear index.

- Indexing formula shown in comment script (`segA.pl`):
1. `big5 = hex(code) - 0xa140`
2. `ridx = int(big5 / 256) * 157`
3. If `(big5 % 256) > 0x3e`, add `(big5 % 256) - 0x22`; else add `(big5 % 256)`.

- Observations relevant to correctness:
1. `uint16_t` constrains mapped Unicode values to BMP (`<= 0xFFFF`), consistent with Big5 repertoire expectations.
2. Sparse designated initializers imply unspecified entries default to `0`; downstream logic likely treats `0` as unmapped/sentinel (confirmation requires later chunks where lookup logic exists).
3. Some indices are intentionally skipped (e.g., visible jump from `[407]` to `[441]`), reinforcing sparse unmapped regions.

### 2) `from_ucs4_tab1[256][2]` (partial)
- Type: 256 entries, each two-byte string literal.
- Comment states this is a block starting at `U+0000` containing all `U+00XX`.
- Encoding convention inferred from values:
1. `"\x00\x00"` appears to mean no mapping / unmapped for many entries.
2. ASCII range maps as `"\xNN\x00"` (single-byte identity-like mapping with zero second byte).
3. Some Latin-1 entries map to explicit Big5 multibyte pairs (e.g., visible `"\xa1\xb1"`, `"\xa1\xc2"`, `"\xa2\x58"`, etc.).

- The table is cut off mid-entry at chunk boundary, so this symbol’s full content is unresolved here.

## Control flow visible in this chunk
- No runtime control flow (no functions/branches/loops) is present in this byte span.
- The only algorithmic flow visible is in comments describing offline table-generation scripting.

## Dependencies and integration points
- This file clearly participates in glibc gconv/iconv modules due to `<gconv.h>` inclusion and mapping table naming.
- Runtime conversion loops and registration hooks are not visible in this chunk; expected in later chunks.
- `big5_to_ucs` and `from_ucs4_tab1` are static data dependencies for those conversion loops.

## Risks and maintenance concerns (within visible chunk)
1. **Sentinel ambiguity risk**: Sparse arrays default missing entries to zero; if conversion code does not carefully distinguish valid `U+0000` vs unmapped sentinel, behavior could be incorrect. (Need later chunk confirmation of guard logic.)
2. **Regeneration fragility**: Table build process depends on external tools/scripts (`grep`, `sed`, `perl segA.pl`) described only in comments; reproducibility may vary across environments if script/version differs.
3. **Data integrity sensitivity**: Large manual/static tables are hard to review; a single index/value shift can silently corrupt mappings.
4. **Chunk-boundary truncation risk for analysis**: `from_ucs4_tab1` is incomplete here; any conclusions about reverse mapping coverage are provisional.

## Unresolved cross-chunk references
These require chunk `00002` / `00003` to resolve:
1. Completion of `from_ucs4_tab1` and any additional `from_ucs4_*` tables.
2. Any Unicode-to-Big5 dispatch structures selecting among multiple blocks.
3. Actual conversion functions/macros using `big5_to_ucs` and reverse tables.
4. Error-handling semantics for unmappable code points and invalid byte sequences.
5. Module registration boilerplate for glibc gconv (if present in later parts).

## What is definitively established from this chunk
1. File starts with Big5 conversion mapping infrastructure and glibc/legal headers.
2. Full declaration and apparent completion of `big5_to_ucs[13973]` exists within this chunk.
3. Reverse mapping table section begins (`from_ucs4_tab1`) but is not complete in this chunk.
4. No executable conversion logic is visible yet in byte range `0-262144`.

### Chunk 2: `chunk-6bc524493916-00002-of-00003`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5.c` (chunk-6bc524493916-00002-of-00003)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/big5.c`
- Byte range analyzed: `262144-524288` (exact slice only)
- This chunk starts and ends in the middle of larger data blocks.

## High-level Summary
- This slice is data-centric and defines `UCS-4 -> Big5` lookup tables.
- No function bodies, branching logic, or runtime API entrypoints are defined in this chunk.
- The chunk begins with the tail of a prior table (likely from earlier chunk) and then introduces a generation comment and multiple `static const` mapping tables.
- The large CJK table `from_ucs4_tab12` begins here but is not completed within this slice.

## Visible APIs / Symbols
Visible static symbols in this range:
- `static const char from_ucs4_tab2[][2]` (U+02C7..U+02D9)
- `static const char from_ucs4_tab3[][2]` (U+0391..U+03C9)
- `static const char from_ucs4_tab4[][2]` (U+2013..U+203B)
- `static const char from_ucs4_tab5[][2]` (U+2160..U+2169)
- `static const char from_ucs4_tab6[][2]` (U+2190..U+2199)
- `static const char from_ucs4_tab7[][2]` (U+2215..U+2267)
- `static const char from_ucs4_tab8[][2]` (U+2500..U+2642)
- `static const char from_ucs4_tab9[][2]` (U+3000..U+3029)
- `static const char from_ucs4_tab10[][2]` (U+3105..U+3129)
- `static const char from_ucs4_tab11[][2]` (U+338E..U+33D5)
- `static const char from_ucs4_tab12[][2]` (U+4E00..U+9FA4), partial in this chunk

Characteristics:
- Each entry is 2 bytes (`char[2]`) representing Big5 code units.
- Sparse designated initializers are used (`[offset] = "\\x..\\x.."`); omitted indices are zero-initialized.
- Zero (`"\x00\x00"`) is semantically used as “no mapping” in related glibc iconv table patterns.

## Config / Data Generation Notes Embedded in Source
A long source comment documents the generator workflow for these tables:
- Pipeline based on `grep`, `sort`, and `perl segB2.pl` against a `BIG5` charmap.
- Per-range generation commands for tabs 2..15 are listed.
- Specific code points are intentionally called out as “Separate” and handled elsewhere:
  - `U20AC`, `U2103`, `U2105`, `U2109`
  - `U2295`, `U2299`, `U22A5`, `U22BF`
  - `U32A3`
  - `UFA0C`, `UFA0D`
- Embedded `segB2.pl` sketch shows transformation details:
  - Parses `<U....>` and Big5 bytes.
  - Emits `from_ucs4_tabN[][2]` with index = `ucs4 - ubegin`.
  - Emits 1-byte Big5 as first byte + trailing zero; otherwise 2-byte split.

Implication:
- This chunk preserves provenance and regeneration reproducibility assumptions directly in code comments.

## Control Flow (Within This Chunk)
- No runtime control flow in compiled C logic is present.
- Only static initializers and comments are present.
- Effective lookup behavior is deferred to conversion code in other parts/chunks that index these tables by range and offset.

## Dependencies
Intra-file / logical dependencies visible from this slice:
- The table names (`from_ucs4_tab*`) imply a dispatcher/conversion routine elsewhere in `big5.c` that:
  - chooses a table by Unicode range,
  - computes offset,
  - checks for nonzero mapping bytes,
  - emits Big5 output bytes.
- The chunk depends on data defined before this slice:
  - it starts mid-table with trailing entries and closing `};`.
- It also depends on data/code after this slice:
  - `from_ucs4_tab12` is incomplete at the chunk end.
  - additional tables (`from_ucs4_tab13`..`tab15`) and/or range-dispatch metadata are not visible here.

Toolchain/development dependency notes from comment text:
- Historical generator commands reference external tools (`grep`, `sort`, `perl`) and script `segB2.pl`.
- These are documentation-time dependencies, not runtime dependencies of compiled glibc.

## Data Patterns and Semantics
- Dense representation for huge Unicode ranges using sparse designated initializers.
- Observed coverage includes:
  - punctuation/symbol blocks (02C7..33D5 ranges),
  - major CJK Unified Ideographs start (`4E00`) onward via `from_ucs4_tab12`.
- Multiple entries use lead bytes in `0xA1..0xFE` consistent with Big5 two-byte zones.
- Presence of many holes (unset indices) indicates deliberate non-roundtrip points.

## Risks and Maintenance Concerns
- Regeneration drift risk:
  - If charmap/generation script behavior changes, table byte values can drift silently without structured verification.
- Sparse-table correctness risk:
  - Off-by-one in range boundaries or index arithmetic in consuming code (outside this chunk) would yield wrong mappings.
- Ambiguity risk for special “Separate” code points:
  - Since exceptions are documented but not represented in this table slice, correctness relies on out-of-slice handling.
- Partial-slice review risk:
  - This chunk ends before table closure and before any dispatcher logic, so local verification of lookup fallback/error semantics is impossible here.

## Unresolved Cross-Chunk References
Items that cannot be resolved within this byte range alone:
- The identity and declaration of the preceding table whose tail appears at chunk start.
- The completion of `from_ucs4_tab12` and whether it closes in next chunk.
- Definitions of `from_ucs4_tab13`, `from_ucs4_tab14`, `from_ucs4_tab15` referenced by generator notes.
- Any range-dispatch metadata structure(s) binding Unicode ranges to `from_ucs4_tabN` arrays.
- Runtime conversion routines that consume these arrays (error handling, fallback policy, output bounds checks).
- Explicit handling of “Separate” code points listed in comments.

## Boundary Notes
- Start boundary: begins mid-entry (`x00\\x00",`) followed by a table tail and `};`.
- End boundary: still inside `from_ucs4_tab12` entry list (no closing `};` visible in this chunk).

## Practical Takeaway for Repository Research
- This chunk is authoritative mapping data for Big5 encoding output from UCS-4 code points.
- Behavioral understanding requires stitching with adjacent chunks for:
  - full table completion,
  - special-case mappings,
  - conversion control logic.

### Chunk 3: `chunk-6bc524493916-00003-of-00003`

# Chunk Research: `sources/base-system/glibc/iconvdata/big5.c` (chunk-6bc524493916-00003-of-00003)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/big5.c`
- Byte range analyzed: `524288-602302`
- This is the final chunk and reaches end-of-file (`602302` bytes total).
- The chunk starts mid-initializer (continuation from previous chunk) and then contains full conversion-loop macro bodies.

## High-level Summary
- This slice closes `from_ucs4_tab12` (U+4E00..U+9FA4), defines `from_ucs4_tab13..from_ucs4_tab15`, and then defines the glibc iconv loop configuration/macros for both directions:
1. `from_big5` (Big5 -> UCS4)
2. `to_big5` (UCS4 -> Big5)
- It includes the loop framework twice via `<iconv/loop.c>` and final top-level glue via `<iconv/skeleton.c>`.
- Unlike chunk 1/2, this chunk includes actual runtime control flow (via macro `BODY` blocks).

## Visible APIs / conversion configuration
Visible preprocessor contract (file-local gconv wiring):
- `CHARSET_NAME "BIG5//"`
- `FROM_LOOP from_big5`
- `TO_LOOP to_big5`
- `DEFINE_INIT 1`, `DEFINE_FINI 1`
- `MIN_NEEDED_FROM 1`, `MAX_NEEDED_FROM 2` (Big5 input width)
- `MIN_NEEDED_TO 4` (UCS4 input width for reverse direction)
- `ONE_DIRECTION 0`

Per-loop setup in this chunk:
1. Big5 -> UCS4 section:
- `MIN_NEEDED_INPUT MIN_NEEDED_FROM`
- `MAX_NEEDED_INPUT MAX_NEEDED_FROM`
- `MIN_NEEDED_OUTPUT MIN_NEEDED_TO`
- `LOOPFCT FROM_LOOP`
- `BODY` implements decode path.
- `ONEBYTE_BODY` accepts `c <= 0x80`, otherwise `WEOF`.

2. UCS4 -> Big5 section:
- `MIN_NEEDED_INPUT MIN_NEEDED_TO`
- `MIN_NEEDED_OUTPUT MIN_NEEDED_FROM`
- `MAX_NEEDED_OUTPUT MAX_NEEDED_FROM`
- `LOOPFCT TO_LOOP`
- `BODY` implements encode path.

Framework includes visible:
- `#include <iconv/loop.c>` (after each direction)
- `#include <iconv/skeleton.c>` (toplevel wrapper generation)

## Data structures in this chunk

### 1) Tail and closure of `from_ucs4_tab12`
- The chunk begins inside the existing table initializer and ends that table at line-visible `};`.
- This completes the declared range `U+4E00..U+9FA4` (declared in prior chunk).
- Sparse designated initializers remain the representation model; unmapped entries are implicit zero-initialized.

### 2) `from_ucs4_tab13[][2]` (U+F6B1..U+F848)
- Declared as `static const char from_ucs4_tab13[][2]`.
- Comment labels range as `U+F6B1 - U+F848`.
- Entries are densely populated over offsets `0x0000..0x0197`.
- Byte pairs progress through Big5 high-byte blocks (e.g., `0xC6A1..`, including legal trail-byte jumps around Big5 gaps such as `0x7E -> 0xA1`).

### 3) `from_ucs4_tab14[][2]` (U+FE30..U+FE6B)
- Declared as `static const char from_ucs4_tab14[][2]`.
- Contains punctuation/presentation-form style mappings with sparse holes.
- Representative mappings include `U+FE30 -> "\xA1\x4A"`, etc.

### 4) `from_ucs4_tab15[][2]` (U+FF01..U+FFE5)
- Declared as `static const char from_ucs4_tab15[][2]`.
- Contains fullwidth/halfwidth compatibility block mappings (again sparse, designated offsets).
- Includes fullwidth digits/letters/symbol offsets and selected compatibility points near end.

## Control flow semantics visible in this chunk

## 1) Big5 -> UCS4 (`from_big5` BODY)
Observed decode algorithm:
1. Read first byte: `uint32_t ch = *inptr`.
2. If lead byte in `0xA1..0xF9`, treat as 2-byte sequence.
3. Require second byte availability, else `result = __GCONV_INCOMPLETE_INPUT`.
4. Compute base index: `idx = (ch - 0xA1) * 157`.
5. Validate second byte:
- `0x40..0x7E` => `idx += ch2 - 0x40`
- `0xA1..0xFE` => `idx += 0x3F + (ch2 - 0xA1)`
- otherwise illegal => `STANDARD_FROM_LOOP_ERR_HANDLER (1)`
6. Lookup Unicode: `ch = big5_to_ucs[idx]`.
7. If lookup returns `0`, treat as undefined mapping => `STANDARD_FROM_LOOP_ERR_HANDLER (2)`.
8. Advance input by 2 bytes.
9. Else if initial byte `<= 0x80`, consume as single-byte path (`++inptr`).
10. Else invalid leading byte => `STANDARD_FROM_LOOP_ERR_HANDLER (1)`.
11. Emit UCS4 with `put32(outptr, ch)` and `outptr += 4`.

Notable behavioral detail:
- Single-byte acceptance condition is `<= 0x80` (includes `0x80`, not just 7-bit ASCII).

## 2) UCS4 -> Big5 (`to_big5` BODY)
Observed encode algorithm:
1. Read UCS4 scalar: `uint32_t ch = get32(inptr)`.
2. If `ch` is within `from_ucs4_tab1` bounds, use `cp = from_ucs4_tab1[ch]`.
3. Otherwise dispatch by `switch (ch)` over explicit ranges/singletons:
- `0x02C7..0x02D9` -> `from_ucs4_tab2`
- `0x0391..0x03C9` -> `from_ucs4_tab3`
- `0x2013..0x203B` -> `from_ucs4_tab4`
- singletons: `0x20AC`, `0x2103`, `0x2105`, `0x2109`, `0x2295`, `0x2299`, `0x22A5`, `0x22BF`, `0x32A3`, `0xFA0C`, `0xFA0D`
- `0x2160..0x2169` -> `from_ucs4_tab5`
- `0x2190..0x2199` -> `from_ucs4_tab6`
- `0x2215..0x2267` -> `from_ucs4_tab7`
- `0x2500..0x2642` -> `from_ucs4_tab8`
- `0x3000..0x3029` -> `from_ucs4_tab9`
- `0x3105..0x3129` -> `from_ucs4_tab10`
- `0x338E..0x33D5` -> `from_ucs4_tab11`
- `0x4E00..0x9FA4` -> `from_ucs4_tab12`
- `0xF6B1..0xF848` -> `from_ucs4_tab13`
- `0xFE30..0xFE6B` -> `from_ucs4_tab14`
- `0xFF01..0xFFE5` -> `from_ucs4_tab15`
- default: `UNICODE_TAG_HANDLER(ch, 4)`, then force failure by `cp = ""`.
4. If `cp[0] == '\0' && ch != 0`, treat as unmappable => `STANDARD_TO_LOOP_ERR_HANDLER (4)`.
5. Otherwise verify output room when 2-byte sequence (`cp[1] != '\0'`); if insufficient set `result = __GCONV_FULL_OUTPUT` and break.
6. Write first byte always, second byte conditionally.
7. Advance input by 4 bytes.

NUL behavior:
- Guard `&& ch != 0` preserves a valid mapping for `U+0000` despite `cp[0] == 0`.

## Dependencies (visible and implied)

Intra-file dependencies resolved outside this chunk:
- `big5_to_ucs` (defined in chunk 1) is required by decode path.
- `from_ucs4_tab1..from_ucs4_tab12` (defined in chunk 1/2, tab12 closed here) are required by encode path.

Framework/macros not defined in this chunk (from glibc iconv infrastructure):
- `put32`, `get32`
- `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`
- `UNICODE_TAG_HANDLER`
- `__glibc_unlikely`, `__builtin_expect`
- loop/toplevel generation in `<iconv/loop.c>` and `<iconv/skeleton.c>`

## Risks and edge cases in visible logic
1. Sentinel collision discipline is critical:
- Unmapped entries rely on zero initialization (`cp[0] == 0` or table value `0`).
- Code explicitly special-cases `ch == 0`; mistakes in this pattern elsewhere could mis-handle NUL.

2. Byte-class boundary sensitivity:
- Big5 trail-byte validation is strict to two legal intervals; any arithmetic drift would corrupt indexing.

3. Acceptance of single-byte `0x80`:
- Decoder treats `<= 0x80` as single-byte pass-through; this is broader than pure ASCII and may be surprising to consumers expecting strict 7-bit pass-through.

4. Output-space checks are asymmetric by byte width:
- Reverse path must reserve second output byte only when needed; bug here would cause boundary overwrite or premature failure.

5. Large table coupling risk:
- `switch` ranges must stay consistent with table declarations and offsets; off-by-one errors would silently remap characters.

## Unresolved cross-chunk / cross-file references
Remaining references not fully inspectable within this chunk alone:
1. Exact contents of `from_ucs4_tab1..from_ucs4_tab11` are mostly in earlier chunks (used here, not redefined).
2. Complete `from_ucs4_tab12` begins in chunk 2 and only closes here.
3. Definitions of error-handler and tagging macros come from glibc iconv framework headers/includes, not this chunk text.
4. Final externally visible symbol/function names emitted by `<iconv/skeleton.c>` are generated indirectly and not explicitly spelled out in this slice.

## Boundary Notes
- Start boundary: mid-entry continuation of prior table initializer (`from_ucs4_tab12`).
- End boundary: clean end-of-file after second `loop.c` include and final `#include <iconv/skeleton.c>`.
