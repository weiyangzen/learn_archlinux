# Chunk Research: `sources/base-system/glibc/iconvdata/cp932.c` (`chunk-d2c26238de19-00002-of-00002`)

## Scope
- Analyzed byte range: `262144-325765` only.
- Source file size observed locally: `325765` bytes.
- Chunk size observed: `63621` bytes.
- Chunk SHA-256: `eadf0bc6414dc673500e6e95969a58467bac7f64565ad064c1ef7b230c1be326`.
- Decoded line span in full file: `3710-4726`.
- This report is intentionally limited to content visible in this chunk.

## High-level role of this chunk
- Finishes the large `from_ucs4_cjk` reverse mapping table.
- Defines two additional reverse tables used by UCS-4 -> CP932 conversion:
  - `from_ucs4_cjkcpt` (CJK compatibility ideographs in `0xf929..0xfa2d`).
  - `from_ucs4_extra` (fullwidth/halfwidth and extra symbols in `0xff01..0xffe5`).
- Defines conversion configuration macros and both iconv loop bodies:
  - CP932 -> UCS-4 (`from_cp932`).
  - UCS-4 -> CP932 (`to_cp932`).
- Includes glibc iconv loop/skeleton templates that materialize the final gconv entry points.

## Visible APIs / config / declarations

1. Data tables completed/declared in this chunk
- Tail of `static const char from_ucs4_cjk[32657][2]` ends at line 4448 with closing `};`.
- `static const char from_ucs4_cjkcpt[261][2]` at line 4450.
- `static const char from_ucs4_extra[229][2]` at line 4467.

2. gconv/config macros (lines 4528-4536)
- `#define CHARSET_NAME "CP932//"`
- `#define FROM_LOOP from_cp932`
- `#define TO_LOOP to_cp932`
- `#define DEFINE_INIT 1`
- `#define DEFINE_FINI 1`
- `#define MIN_NEEDED_FROM 1`
- `#define MAX_NEEDED_FROM 2`
- `#define MIN_NEEDED_TO 4`
- `#define ONE_DIRECTION 0`

3. Loop template integration
- First direction includes `#include <iconv/loop.c>` at line 4653.
- Reverse direction includes `#include <iconv/loop.c>` at line 4721.
- Final wrapper inclusion `#include <iconv/skeleton.c>` at line 4725.

## Visible data details

### 1) Tail of `from_ucs4_cjk`
- This chunk starts in the middle of that initializer and carries it to completion.
- It contains dense designated assignments such as `[24782] = "\\x96\\x45"` through `[32656] = "\\xea\\x9e"`.
- Sparse slots remain implicitly `{0,0}` via C static initialization (unmapped sentinel behavior used later by conversion logic).

### 2) `from_ucs4_cjkcpt[261][2]`
- Commented range: `start = 0xf929, end = 0xfa2d`.
- Sparse mapping with explicit entries for a subset of that compatibility range.
- Encoded outputs are two-byte CP932 sequences, many in extension zones (`0xfa`, `0xfb`, `0xfc`).

### 3) `from_ucs4_extra[229][2]`
- Commented range: `start = 0xff01, end = 0xffe5`.
- Includes fullwidth punctuation/latin/digits and halfwidth katakana byte mappings.
- Contains many one-byte outputs represented as `"\xNN\x00"` (second byte NUL).
- Also includes special mappings in `0x81xx` and `0xfa5x` regions.

## Control flow and conversion behavior

## CP932 -> UCS-4 loop (`FROM_LOOP`, lines ~4542-4651)
- Reads first input byte as `ch = *inptr`.
- Branching behavior:
  - `ch < 0x80`: ASCII fast path, consume 1 byte.
  - `0xa1 <= ch <= 0xdf`: halfwidth katakana path, maps with `ch += 0xfec0`, consume 1 byte.
  - Single-byte illegal when `ch == 0xa0`, `ch <= 0x80` (excluding ASCII path already handled), or `ch > 0xfc`.
- For 2-byte candidates:
  - Requires second byte, else returns `__GCONV_INCOMPLETE_INPUT`.
  - Validates second byte and disallowed holes/ranges via `idx = ch * 256 + ch2` checks.
  - Dispatches by `idx` range to mapping sources:
    - `cjk_block1` for `<= 0x84be`
    - `cjk_block2` for `<= 0x879c`
    - `cjk_block3` for `<= 0x88fc`
    - `cjk_block4` for `<= 0x9ffc`
    - `cjk_block5` for `<= 0xeaa4`
    - `cjk_block6` for `<= 0xeefc`
    - Formulaic PUA mapping for `<= 0xf9fc`:
      - `ch = (ch - 0xf0) * 188 + ch2 - ((ch2 < 0x7f) ? 0x40 : 0x41) + 0xe000`
    - `cjk_block7` otherwise (up to legal max `0xfc4b`).
  - If resolved `ch == 0`, treats as illegal/unmapped.
- Error policy:
  - If not ignoring errors: call `__gconv_mark_illegal_input(step_data)` and break.
  - If ignoring errors: advance input (`+1` for certain illegal cases, `+2` when illegal detected after double-byte decode), increment `*irreversible`, continue.
- Emits UCS-4 via `put32(outptr, ch)` and advances `outptr += 4`.

## UCS-4 -> CP932 loop (`TO_LOOP`, lines ~4660-4719)
- Reads codepoint with `get32(inptr)`.
- Lookup strategy:
  - If `ch` fits `from_ucs4_lat1` size: direct table lookup.
  - Else test ranges in order:
    - Greek `0x0391..0x0451` -> `from_ucs4_greek`.
    - CJK `0x2010..0x9fa0` -> `from_ucs4_cjk`.
    - PUA `0xe000..0xe757` -> synthesized CP932 lead/trail bytes using 188-cell arithmetic.
    - CJK compatibility `0xf929..0xfa2d` -> `from_ucs4_cjkcpt`.
    - Extra `0xff01..0xffe5` -> `from_ucs4_extra`.
    - Otherwise invokes `UNICODE_TAG_HANDLER(ch, 4)` then marks as illegal by using empty mapping.
- If `cp[0] == '\0'` and `ch != 0`: treated as illegal/unmapped and handled by `STANDARD_TO_LOOP_ERR_HANDLER(4)`.
- Writes one or two CP932 bytes depending on whether `cp[1]` is NUL.
- Checks output capacity before writing second byte; on overflow returns `__GCONV_FULL_OUTPUT`.
- Always consumes 4-byte UCS-4 input (`inptr += 4`) per successful iteration.

## Dependencies visible from this chunk
- Internal tables referenced but declared outside this chunk (earlier lines):
  - `cjk_block1..cjk_block7`
  - `from_ucs4_lat1`, `from_ucs4_greek`, `from_ucs4_cjk` (begins earlier, ends in this chunk)
- glibc iconv infrastructure/macros and helpers:
  - `ignore_errors_p`, `__gconv_mark_illegal_input`, `STANDARD_TO_LOOP_ERR_HANDLER`, `UNICODE_TAG_HANDLER`, `put32`, `get32`, `__GCONV_*` result codes.
- Template files:
  - `<iconv/loop.c>`
  - `<iconv/skeleton.c>`

## Risks and fragility observed
- Boundary-heavy legality checks:
  - Multiple excluded subranges for double-byte input; a single off-by-one would silently alter acceptance/rejection behavior.
- Sparse table sentinel coupling:
  - `ch == 0` (decoded path) and `cp[0] == '\0'` (reverse path) are used as unmapped indicators; this depends on strict table correctness.
- Irreversible conversion paths:
  - Ignore-errors mode increments `*irreversible`; data loss is expected and caller-visible but easy to overlook in integrations.
- PUA arithmetic path sensitivity:
  - Both directions use custom 188-step formulas around `0xe000`/`0xf0..0xf9` ranges; mismatched formulas would break round-trip behavior for vendor extension characters.
- Extension-byte compatibility risk:
  - Mappings include bytes in `0xfa`/`0xfb`/`0xfc` zones that may behave differently in non-glibc CP932 implementations.

## Unresolved cross-chunk references
- This chunk references major tables whose full declarations are outside this byte range (`cjk_block1..7`, `from_ucs4_lat1`, `from_ucs4_greek`, and the earlier portion of `from_ucs4_cjk`).
- The chunk begins mid-initializer (first visible token is a trailing `",`), so the immediate preceding entry is only available in chunk 1.
- Full behavior of macros/functions used in loop bodies depends on glibc template/infra headers and included files outside this source chunk.

## Notes on chunk integrity
- This is the terminal chunk for the file and ends cleanly with `#include <iconv/skeleton.c>`.
- Unlike chunk 1, brace structure is balanced within this range after accounting for its mid-initializer start and normal closure of subsequent declarations/macros.
