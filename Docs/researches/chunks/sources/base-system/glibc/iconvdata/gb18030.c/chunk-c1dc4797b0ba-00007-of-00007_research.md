# Chunk Research: `gb18030.c` (chunk-c1dc4797b0ba-00007-of-00007)

## Scope
- Source file: `sources/base-system/glibc/iconvdata/gb18030.c`
- Byte range analyzed: `1572864-1775391`
- Chunk-local size: `202,527` bytes, about `3047` decoded lines in this slice.
- Analysis is restricted to content visible inside this byte slice only.

## High-level Findings
- This final chunk contains three major parts:
1. Tail section of a large 2-byte mapping table (starts before this chunk).
2. Full definition of `static const unsigned char __ucs_to_gb18030_tab2[][2]`.
3. The conversion core macro bodies for both directions (`GB18030 -> UCS4` and `UCS4 -> GB18030`), followed by inclusion of `iconv` loop/skeleton templates.
- This is the first chunk where executable conversion control flow is visible; earlier chunks were predominantly table data.

## Visible APIs / Config / Data

### 1) Table tail from previous chunk (identifier not visible here)
- The chunk starts mid-initializer with designated entries like `[0x8f14] = "\xe0\xce"`.
- Visible designated-index span in this leading section: `0x8f14..0x9f3b` (contiguous in visible slice).
- Based on value shape (`"\xNN\xNN"`), this is a 2-byte encoded mapping table used by reverse conversion logic.
- This table’s declaration name/type is outside this chunk.

### 2) `__ucs_to_gb18030_tab2` (fully visible declaration and close in this chunk)
- Declaration at chunk line `1439`:
  - `static const unsigned char __ucs_to_gb18030_tab2[][2] =`
- Closing brace at line `2741`.
- Visible/parsed characteristics:
  - Designated indices: `0x0000..0x0f38` (contiguous, no gaps in this slice).
  - Parsed entries: `3897`.
  - Encoding modes embedded in first byte:
    - `>= 0x81`: direct 2-byte output bytes.
    - `0x01..0x80`: linearized token for 4-byte sequence generation path.
    - Special case found: `[0x07c7] = "\x00\x01"` (line ~2104), which is neither direct 2-byte nor `(0,0)` unmapped sentinel.
- This table is referenced later in the `TO_LOOP` body.

### 3) gconv configuration macros
- Starts at line `2743` comment, then macro block:
  - `CHARSET_NAME "GB18030//"` (line `2744`)
  - Loop names: `FROM_LOOP from_gb18030`, `TO_LOOP to_gb18030`
  - Directionality: `ONE_DIRECTION 0` (bidirectional)
  - Width constraints:
    - From (GB18030 input): `MIN_NEEDED_FROM 1`, `MAX_NEEDED_FROM 4`
    - To (UCS4 input): `MIN_NEEDED_TO 4`
- These macros parameterize `iconv/loop.c` and `iconv/skeleton.c` template includes.

## Control Flow (Visible)

### A) `FROM_LOOP` body (`GB18030 -> UCS4`)
- Defined from line `2760`, instantiated via `#include <iconv/loop.c>` at line `2891`.
- Flow summary:
1. Read first input byte `ch = *inptr`.
2. ASCII fast path: `ch <= 0x7f` -> consume 1 byte.
3. Reject invalid lead byte outside `0x81..0xfe`.
4. Require second byte availability, else `__GCONV_INCOMPLETE_INPUT`.
5. If second byte `0x30..0x39`: parse as 4-byte sequence.
   - Validate byte 3 in `0x81..0xfe`, byte 4 in `0x30..0x39`.
   - Compute linear index:
     - `idx = (((ch-0x81)*10 + (ch2-0x30))*126 + (ch3-0x81))*10 + (ch4-0x30)`
   - Map `idx` to UCS4 via mixed strategy:
     - direct table lookups in several ranges (`__fourbyte_to_ucs[...]`),
     - arithmetic offset ranges (e.g., `ch = idx + 0x11e`, `+0x5543`, `+0x6557`, etc.),
     - large supplementary plane range `0x2e248..0x12e247` mapped by `ch = idx - 0x1e248`.
   - If mapping result `ch==0` and source is not NUL byte, raise illegal sequence.
6. Else if second byte `>=0x40`: treat as 2-byte sequence.
   - Compute `idx = (ch - 0x81) * 192 + (ch2 - 0x40)`.
   - Validate `idx <= 0x5E7E` and lookup `__twobyte_to_ucs[idx]` not illegal sentinel.
7. Store resulting UCS4 (`uint32_t`) to output and advance output by 4 bytes.

### B) `TO_LOOP` body (`UCS4 -> GB18030`)
- Redefinition starts line `2895`, body starts `2899`, instantiated by second `#include <iconv/loop.c>` at line `3043`.
- Flow summary:
1. Read one UCS4 code point from 4-byte input unit.
2. ASCII path (`<=0x7f`): emit single byte.
3. For non-ASCII, default to 2-byte path (`len=2`) and decide mapping by range:
   - `<= 0x9FBB`: lookup `__ucs_to_gb18030_tab1[ch - 0x80]`.
   - `0x9FBC..0xD7FF`: arithmetic 4-byte index (`idx = ch - 0x5543`).
   - `0xE000..0xE864`: lookup `__ucs_to_gb18030_tab2[ch - 0xE000]`.
   - `0xE865..0xF92B`: arithmetic 4-byte index (`idx = ch - 0x6557`).
   - `0xF92C..0xFFE5`: second window into `__ucs_to_gb18030_tab2` with offset `-4295`.
   - `0xFFE6..0xFFFF`: arithmetic index (`idx = ch - 0x6604`).
   - Six explicit supplementary exceptions: `0x20087`, `0x20089`, `0x200CC`, `0x215D7`, `0x2298F`, `0x241FE`.
   - General supplementary range `0x10000..0x10FFFF`: `idx = ch + 0x1E248`.
4. Illegal/unmapped detection:
   - `len == 0` or `(len==2 && cp[0]=='\0')` -> `STANDARD_TO_LOOP_ERR_HANDLER (4)`.
5. Output emission:
   - `len==2`: emit `cp[0]`, optionally `cp[1]` if non-zero.
   - `len==4`: synthesize 4 bytes from `idx` by base-10/base-126 decomposition:
     - byte4 `(idx % 10) + 0x30`
     - byte3 `(idx/10 % 126) + 0x81`
     - byte2 `(idx/1260 % 10) + 0x30`
     - byte1 `(idx/12600) + 0x81`
6. Advance input by 4 bytes each iteration.

## Dependencies (Visible)
- Template dependencies:
  - `#include <iconv/loop.c>` (twice) for loop code generation.
  - `#include <iconv/skeleton.c>` for top-level gconv wrappers.
- Data dependencies referenced by conversion bodies:
  - `__twobyte_to_ucs` (not defined in this chunk).
  - `__fourbyte_to_ucs` (not defined in this chunk).
  - `__ucs_to_gb18030_tab1` (not defined in this chunk).
  - `__ucs_to_gb18030_tab2` (defined in this chunk).
- Macro/runtime dependencies from gconv framework:
  - `STANDARD_FROM_LOOP_ERR_HANDLER`, `STANDARD_TO_LOOP_ERR_HANDLER`.
  - `__GCONV_INCOMPLETE_INPUT`, `__GCONV_FULL_OUTPUT`.
  - branch hints: `__glibc_likely`, `__glibc_unlikely`, `__builtin_expect`.

## Risks / Edge Cases
- High complexity in piecewise index-to-codepoint mapping for 4-byte sequences; boundary mistakes would cause silent mis-mapping.
- Mixed encoding semantics inside `[2]` tables (direct bytes vs linearized 4-byte tokens) increases maintenance risk if generator/consumer assumptions diverge.
- Presence of special entry `"\x00\x01"` in `__ucs_to_gb18030_tab2` indicates sentinel-like nuanced behavior; refactors that treat only `(0,0)` as special may regress.
- Error detection relies on sentinel zero mappings with explicit NUL-byte exceptions (`ch == 0 && *inptr != '\0'`), which is subtle and easy to break.
- Output space checks differ for 2-byte and 4-byte paths; correctness depends on exact pointer arithmetic and loop template contracts.

## Unresolved Cross-Chunk References
- Preceding table declaration (the one ending with visible indices `0x8f14..0x9f3b`) is outside this chunk; name and full semantic comment not visible here.
- Definitions for `__twobyte_to_ucs`, `__fourbyte_to_ucs`, and `__ucs_to_gb18030_tab1` are outside this chunk.
- Final instantiated function symbols and registration details from `iconv/skeleton.c` are not expanded in this chunk view.

## Notes for Per-file Merger Stage
- Do not merge only this chunk in isolation: correctness reasoning for mapping tables requires reconciling earlier chunks where `__twobyte_to_ucs`, `__fourbyte_to_ucs`, and `__ucs_to_gb18030_tab1` are defined.
- Verify piecewise range boundaries in `FROM_LOOP` and `TO_LOOP` against whole-file table extents during final integrated review.
