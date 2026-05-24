# Research: sources/base-system/glibc/iconvdata/euc-jp-ms.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/euc-jp-ms.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/euc-jp-ms.c/chunk-1a8feb261367-00001-of-00002_research.md` |
| 2 | 262144-332424 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/euc-jp-ms.c/chunk-1a8feb261367-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1a8feb261367-00001-of-00002`

# Chunk Research: `sources/base-system/glibc/iconvdata/euc-jp-ms.c` (`chunk-1a8feb261367-00001-of-00002`)

## Scope
- Analyzed byte range: `0-262144` only.
- Source file size observed locally: `332424` bytes.
- Chunk size: `262144` bytes.
- Chunk SHA-256: `ee78a68ec9a0299b6a7984a1a03a55fc02c6702b476a436f0c4bf66cbd0b345f`.
- This report is intentionally limited to content visible in this chunk.

## High-level role
- This slice contains the start of glibc EUC-JP-MS mapping data.
- Content is declaration/data-heavy: static mapping tables from EUC-JP(-MS) codepoints and UCS-4 ranges.
- No conversion loop implementation or `gconv` skeleton wiring is visible in this chunk.

## Visible APIs / config / declarations

### Header dependencies
- `#include <dlfcn.h>`
- `#include <stdint.h>`
- `#include <gconv.h>`
- `#include <jis0201.h>`
- `#include <jis0208.h>`
- `#include <jis0212.h>`

These indicate integration with glibc gconv internals and JIS mapping headers, even though executable conversion code is not yet present in this chunk.

### Visible top-level data declarations
1. `static const uint16_t cjk_block1[752]` (starts line 26, closed line 122)
2. `static const uint16_t cjk_block2[94]` (starts line 124, closed line 138)
3. `static const uint16_t cjk_block_ibm[268]` (starts line 140, closed line 157)
4. `static const unsigned char from_ucs4_lat1[256][2]` (starts line 159, closed line 243)
5. `static const unsigned char from_ucs4_greek[864][2]` (starts line 245, closed line 350)
6. `static const unsigned char from_ucs4_cjk[32662][2]` (starts line 352, continues beyond this chunk; not closed here)

## Data content and structure

### `cjk_block1` / `cjk_block2` / `cjk_block_ibm`
- These are 16-bit Unicode lookup blocks for multibyte EUC-JP-MS regions.
- `cjk_block1` includes common punctuation, kana, Greek/Cyrillic, box drawing, etc., with explicit `0x0000` holes for unmapped positions.
- `cjk_block2` includes enclosed alphanumerics, SI/unit symbols, and assorted compatibility symbols, again with holes.
- `cjk_block_ibm` has an explicit range note `start = 0x8ff3f3, end = 0x8ff4fe` and includes IBM extension mappings (including compatibility ideographs such as `0xFAxx` / `0xF9xx`).

### `from_ucs4_lat1[256][2]`
- Reverse mapping table for UCS-4 range comment `start = 0x0000, end = 0x00ff`.
- Uses sparse designated initializers (`[index] = "\\xHH\\xHH"`); unassigned elements default to zero.
- Observed behavior in visible entries:
- ASCII and control codes are mostly direct 1-byte mappings (`"\\xNN\\x00"`).
- Some Latin-1 characters map to EUC-JP multibyte sequences (e.g., currency/symbol codepoints).
- Some values reflect encoding compatibility behavior (e.g., `U+00A5` mapped to `"\\x5c\\x00"`, i.e., backslash byte), which is historically common in Japanese encodings.

### `from_ucs4_greek[864][2]`
- Reverse mapping table for range comment `start = 0x0100, end = 0x045f`.
- Also sparse designated-initializer style.
- Encodes Greek/Cyrillic and related points into EUC-JP-MS two-byte sequences where available.

### `from_ucs4_cjk[32662][2]` (partial in this chunk)
- Very large reverse mapping table with range comment `start = 0x2010, end = 0x9fa5`.
- Dense long initializer with many sparse designated indices.
- Includes references to multiple byte planes/zones (`0xA1..`, `0xAD..`, `0xF3..`, etc.), indicating a merged map across standard and vendor-extension regions.
- This chunk ends mid-entry in this table.

## Control flow (within this chunk)
- No function bodies, loops, branches, or calls are visible in the analyzed byte range.
- Runtime control flow is deferred to later parts of the file (outside this chunk), likely where `gconv` loop macros and skeleton are defined.

## Dependencies and coupling
- Compile-time coupling to glibc iconv infrastructure via `gconv.h` and expected use of iconv loop/skeleton macros later.
- Compile-time coupling to JIS table headers (`jis0201.h`, `jis0208.h`, `jis0212.h`) for canonical character set mapping support.
- Data-format coupling: downstream conversion code must interpret `"\\xHH\\xHH"` payload entries consistently (`second byte == 0` meaning single-byte output vs. two-byte output).

## Risks and fragility
1. Sparse initializer semantics are easy to misread.
- Uninitialized slots are intentional zeros; accidental edits can silently alter fallback behavior.

2. Compatibility mappings can be surprising.
- Historical compatibility behavior (e.g., Yen/backslash style substitutions) may cause round-trip surprises for callers expecting strict Unicode fidelity.

3. Vendor extension complexity.
- IBM extension block and `0xFAxx`/`0xF9xx` compatibility ideographs introduce interoperability edge cases across different EUC-JP implementations.

4. Large static table maintenance burden.
- Very large generated/static mapping regions are difficult to audit manually and prone to unnoticed regressions if edited by hand.

## Unresolved cross-chunk references
The following must be resolved by inspecting `chunk-1a8feb261367-00002-of-00002`:
1. Completion and closure of `from_ucs4_cjk[32662][2]` (this chunk stops mid-literal).
2. Any additional mapping tables after `from_ucs4_cjk` (e.g., further extension tables).
3. Actual EUC-JP-MS conversion control logic/macros (`FROM_LOOP`, `TO_LOOP`, `iconv/loop.c`, `iconv/skeleton.c`) not visible here.
4. Error-handling behavior for unmapped/illegal sequences, which cannot be assessed from this chunk alone.

## Evidence notes
- Decoded line count within this byte slice: `3764` lines.
- Structural clue of truncation: brace counts in-slice are unbalanced (`{` = 6, `}` = 5), matching one open declaration (`from_ucs4_cjk`) without closure.
- Last visible line is truncated:
- `3764:   [28252] = "\\x`
- Confirms chunk boundary cuts through an initializer entry.

### Chunk 2: `chunk-1a8feb261367-00002-of-00002`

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
