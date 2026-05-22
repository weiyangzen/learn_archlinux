# Chunk Research: `sources/base-system/glibc/iconvdata/euc-jp-ms.c` (`chunk-1a8feb261367-00002-of-00002`)

## Scope
- Analyzed byte range: `262144-332424` only.
- Source file size observed locally: `332424` bytes.
- Chunk size observed: `70280` bytes.
- Chunk SHA-256: `c19f3541f39a27d82d80ef1d5f1d73af530073d2ad048d52faeb0b4da3389377`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This chunk contains the tail of large Unicode-to-EUC-JP-MS mapping data and the full conversion loop definitions for both directions (EUC-JP-MS -> UCS-4 and UCS-4 -> EUC-JP-MS).
- It also contains gconv module wiring macros and includes that instantiate loop implementations.

## Visible APIs / configuration / data
Line numbers below are within the decoded chunk text.

1. Tail of a large reverse-mapping table (declaration starts in prior chunk)
- Chunk starts mid-initializer with designated entries like `[28253] = "\\xe0\\x3a"` and continues through index `[32661]`.
- Initializer closes at line `792` with `};`.
- The declaration identifier/type for this table is not visible in this chunk (cross-chunk dependency).

2. Explicit reverse mapping arrays declared in this chunk
- `static const unsigned char from_ucs4_cjkcpt[261][2]` (line `794`)
  - Commented range: `start = 0xf929, end = 0xfa2d` (line `796`).
  - Sparse designated initializers map CJK compatibility ideographs to EUC-JP-MS byte pairs.
- `static const unsigned char from_ucs4_extra[229][2]` (line `811`)
  - Commented range: `start = 0xff01, end = 0xffe5` (line `813`).
  - Includes fullwidth punctuation/alnum mappings, halfwidth katakana entries (`0x8e`-prefixed bytes), and several special symbols.

3. gconv/iconv configuration macros
- `CHARSET_NAME "EUC-JP-MS//"` (line `872`)
- `FROM_LOOP from_eucjp_ms` (line `873`)
- `TO_LOOP to_eucjp_ms` (line `874`)
- `DEFINE_INIT 1`, `DEFINE_FINI 1` (lines `875-876`)
- Buffer size contracts:
  - `MIN_NEEDED_FROM 1`, `MAX_NEEDED_FROM 3` (lines `877-878`)
  - `MIN_NEEDED_TO 4` (line `879`)
- `ONE_DIRECTION 0` (line `880`) indicates both directions are implemented.

4. Loop code generation includes
- Forward loop macro body defined and instantiated via `#include <iconv/loop.c>` (lines `884-1076`).
- Reverse loop macro body defined and instantiated via `#include <iconv/loop.c>` (lines `1080-1163`).
- Top-level entry points are produced by `#include <iconv/skeleton.c>` (line `1167`).

## Control flow and behavior

### A) `FROM_LOOP` (`from_eucjp_ms`): EUC-JP-MS -> UCS-4
Main flow (lines `888-1074`):

1. Read first byte into `ch`.
- If `ch < 0x8e` or `0x90 <= ch <= 0x9f`: treat as single-byte and advance one byte (line `892`).
- If `ch == 0xff`: always illegal. Either raise illegal input or skip one byte when `ignore_errors_p()` is enabled, incrementing `*irreversible` (lines `894-906`).
- Otherwise parse multibyte sequence.

2. Multibyte prechecks.
- Requires at least second byte (`inptr + 1 < inend`), else `__GCONV_INCOMPLETE_INPUT` (lines `913-918`).
- Enforces second byte `>= 0xa1`, otherwise illegal/ignore path (lines `923-936`).

3. Branch by codeset.
- `ch == 0x8e`: codeset 2 half-width katakana via `jisx0201_to_ucs4(ch2)` (lines `938-955`).
- `ch == 0x8f`: 3-byte path (codeset 3 / extensions), with `mblen=3` (lines `961-1007`):
  - Invalid third byte (`0xff` or `<0xa1`) -> unknown char (lines `970-972`).
  - `ch2 <= 0xf2`: JIS X 0212 via `jisx0212_to_ucs4`, plus BROKEN BAR remap `U+00A6 -> U+FFE4` (lines `973-984`).
  - `0xf3 <= ch2 <= 0xf4`: IBM extension lookup via `cjk_block_ibm[idx]` where `idx = ((ch2-0xf3)*94 + ch3-0xa1) - (94-12)` (lines `985-998`).
  - `0xf5 <= ch2 <= 0xfe`: map into PUA range `0xe3ac + ...` (lines `999-1003`).
- `0xa1 <= ch <= 0xfe`: 2-byte path (`mblen=2`) (lines `1008-1044`):
  - `ch <= 0xa8`: lookup in `cjk_block1`.
  - `ch == 0xad`: lookup in `cjk_block2`.
  - `ch <= 0xf4`: decode with `jisx0208_to_ucs4` (JIS X 0208 codeset 1).
  - `0xf5 <= ch <= 0xfe`: map into PUA `0xe000 + ...`.

4. Common post-parse handling.
- `ch == 0` means incomplete input (lines `1048-1053`).
- `ch == __UNKNOWN_10646_CHAR` means illegal mapping; either error or skip `mblen` bytes and count irreversible conversion (lines `1054-1067`).
- On success, writes UCS-4 via `put32(outptr, ch)` and advances output by 4 bytes (lines `1072-1073`).

### B) `TO_LOOP` (`to_eucjp_ms`): UCS-4 -> EUC-JP-MS
Main flow (lines `1084-1161`):

1. Read one UCS-4 code point (`get32(inptr)`), choose mapping table / encoding strategy.
- `ch < from_ucs4_lat1 length`: direct `from_ucs4_lat1[ch]` (lines `1090`, `1122-1123`).
- Else range-based dispatch:
  - `0x0100..0x045f` -> `from_ucs4_greek`.
  - `0x2010..0x9fa5` -> `from_ucs4_cjk`.
  - `0xe000..0xe757` -> computed PUA bytes in local `pua[2]`.
  - `0xf929..0xfa2d` -> `from_ucs4_cjkcpt`.
  - `0xff01..0xffe5` -> `from_ucs4_extra`.
  - Otherwise run `UNICODE_TAG_HANDLER(ch, 4)` then set unmapped sentinel (`cp = ""`) (lines `1116-1119`).

2. Unmapped detection.
- If `cp[0] == '\0'` and `ch != 0`, it is illegal and handled by `STANDARD_TO_LOOP_ERR_HANDLER(4)` (lines `1125-1129`).

3. Emit EUC-JP-MS bytes with output-bound checks.
- Always writes first byte `cp[0]`.
- If second byte present (`cp[1] != '\0'`):
  - If `cp[1] >= 0x80`, output two-byte sequence directly (`cp[0] cp[1]`).
  - If `cp[1] < 0x80`, emit three-byte codeset-3 form: prefix `0x8f`, then `cp[0]`, then `cp[1] | 0x80` (lines `1142-1153`).
- Performs explicit `outend` capacity checks for 2-byte and 3-byte cases, returning `__GCONV_FULL_OUTPUT` on overflow (lines `1136-1148`).
- Advances input by 4 bytes per code point (line `1160`).

## Dependencies visible in this chunk
- External headers/macros/codegen files:
  - `<iconv/loop.c>`
  - `<iconv/skeleton.c>`
- External conversion helpers / tables referenced but not defined here:
  - `jisx0201_to_ucs4`, `jisx0208_to_ucs4`, `jisx0212_to_ucs4`
  - `cjk_block1`, `cjk_block2`, `cjk_block_ibm`
  - `from_ucs4_lat1`, `from_ucs4_greek`, `from_ucs4_cjk`
- External gconv/framework helpers/macros:
  - `ignore_errors_p`, `__gconv_mark_illegal_input`, `__GCONV_INCOMPLETE_INPUT`, `__GCONV_FULL_OUTPUT`
  - `STANDARD_TO_LOOP_ERR_HANDLER`, `UNICODE_TAG_HANDLER`, `put32`, `get32`, `__UNKNOWN_10646_CHAR`

## Risks and fragility in visible code/data
- Data maintenance risk: very large sparse designated tables are difficult to audit manually; wrong index/value pairs can silently alter mappings.
- Sentinel coupling risk: reverse lookup treats `cp[0] == 0` as unmapped (except NUL), so table generation must never accidentally leave valid mappings as zero-initialized holes.
- Round-trip ambiguity risk: several ranges map into PUA (`0xe000..0xe757`) and extension blocks, which can be lossy/interoperability-sensitive across non-glibc implementations.
- Strict byte filters: hard rejection of `0xff` and second-byte `<0xa1` is intentional but could reject malformed legacy data streams where other decoders are permissive.
- Boundary complexity: dual 2-byte/3-byte emit logic (`cp[1] < 0x80` -> `0x8f` prefixed form) is easy to break if upstream table conventions change.

## Unresolved cross-chunk references
Items requiring chunk `00001-of-00002` (or full file context) to fully verify:

1. Declaration head for the large mapping table that this chunk begins inside (starts mid-initializer here, closes at line `792`).
2. Definitions of `cjk_block1`, `cjk_block2`, `cjk_block_ibm`, `from_ucs4_lat1`, `from_ucs4_greek`, and `from_ucs4_cjk` used by loop bodies.
3. Include/header context that defines helper macros and conversion routines (`jisx*`, loop/skeleton integration contracts).
4. Any comments/spec notes in the first chunk that justify special-case mappings (for example BROKEN BAR remap behavior).

## Evidence notes
- Decoded chunk line count: `1168`.
- Brace count in chunk text: `{` = `39`, `}` = `40`, consistent with chunk starting in the middle of a prior initializer.
- Final line is `#include <iconv/skeleton.c>`, indicating this chunk reaches the physical end of `euc-jp-ms.c`.
