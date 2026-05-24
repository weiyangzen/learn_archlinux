# Research: sources/base-system/glibc/iconvdata/gbbig5.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/iconvdata/gbbig5.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbbig5.c/chunk-bd98d3556497-00001-of-00002_research.md` |
| 2 | 262144-344207 | `Docs/researches/chunks/sources/base-system/glibc/iconvdata/gbbig5.c/chunk-bd98d3556497-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-bd98d3556497-00001-of-00002`

# Chunk Research Report

- Worker slot: 16
- Chunk id: `chunk-bd98d3556497-00001-of-00002`
- Source path: `sources/base-system/glibc/iconvdata/gbbig5.c`
- Byte range analyzed: `0-262144`
- Bytes analyzed: `262144`
- Visible decoded lines in chunk: `3713`
- Boundary condition: chunk ends mid-initializer string literal

## Scope Guardrails

This report is restricted to the specified byte range only (`0-262144`).
No claims are made about content outside this chunk except where explicitly marked as unresolved cross-chunk dependency.

## Visible APIs / Symbols

Top-level symbols visible in this chunk:

1. `static const char __from_gb2312_to_big5 [8178][2]`
- Declared at visible line 36.
- Fully initialized and closed within this chunk (closing `};` visible at line 2320).

2. `const char __from_big5_to_gb2312 [13973][2]`
- Declaration begins at visible line 2322.
- Initializer is only partially visible in this chunk.
- Chunk truncates during entry `[0x1135] = "` on line 3713.

No functions, macros, or gconv hook entry points are visible in this chunk.

## Visible Includes / Dependencies

Visible includes:

- `#include <dlfcn.h>`
- `#include <gconv.h>`
- `#include <stdint.h>`

Chunk-local observation:

- These headers are present but not directly exercised by the visible code segment (which is purely table data).
- They imply later parts of the file likely define gconv-facing runtime logic and possibly dynamic loader interactions.

## Data / Configuration Content

### 1) `__from_gb2312_to_big5` (fully visible in this chunk)

- Declared capacity: `8178` entries of `char[2]`.
- Initialization style: sparse designated initializers (`[0xNNNN] = "\\xAA\\xBB"`).
- Parsed assigned entries in this chunk: `6846`.
- Observed index range among assigned entries: `0x0000` to `0x1ff0`.
- Density over assigned span (`0x0000..0x1ff0`, size `8177`): ~`0.837`.

Implications visible from data shape:

- Unassigned slots are zero-initialized (`\0\0`) by C static initialization rules, likely used as "no mapping" sentinel by runtime code outside this chunk.
- Mapping is not bijective in this direction; duplicate output pairs are visible for different source indices (expected for simplified/traditional correspondence compromises).

### 2) `__from_big5_to_gb2312` (partially visible in this chunk)

- Declared capacity: `13973` entries of `char[2]`.
- Parsed assigned entries before truncation: `4168`.
- Visible assigned index range: `0x0000` to `0x1135` (last one incomplete due chunk cutoff).
- Density over visible span (`0x0000..0x1135`, size `4406`): ~`0.946` for parseable assignments.

Important: this table is incomplete in this chunk; closure and remaining entries are outside scope.

## Control Flow (Chunk-Local)

No executable control flow is present in this byte range.

- No function definitions.
- No loops/branches.
- Behavior in this chunk is entirely declarative static lookup data.

Runtime usage/validation/error handling for these tables must exist in later file sections (cross-chunk).

## Risks Identified From This Chunk

1. Truncation integrity risk
- Chunk ends mid-string initializer (`[0x1135] = "`), so this chunk alone cannot be compiled or syntax-validated in isolation.

2. Sparse-table sentinel coupling risk
- Correct behavior depends on consumer logic consistently interpreting `\0\0` as unmapped/invalid entry.
- Consumer logic is not visible here, so contract cannot be verified in this chunk.

3. Reversibility/consistency risk
- Presence of many-to-one mappings in forward table means reverse mapping must be curated explicitly; automatic inversion would be incorrect.
- Any drift between forward and reverse tables would cause asymmetric conversions.

4. Manual data maintenance risk
- Very large designated-initializer tables are prone to human editing mistakes (index typo, duplicate collision, missing mapping).
- No self-check logic is visible in this chunk.

## Unresolved Cross-Chunk References

The following items require analysis of chunk `...00002-of-00002` (or full file) and are unresolved here:

1. Completion and closure of `__from_big5_to_gb2312`.
2. Any additional mapping tables beyond visible cutoff.
3. Runtime conversion routines consuming these arrays.
4. gconv module integration symbols/structures and error code behavior.
5. Exact index derivation algorithm from input code units to table offsets.

## Evidence Anchors (Within This Chunk)

- File header and conversion rationale comment: lines 1-33.
- `__from_gb2312_to_big5` declaration: line 36.
- `__from_gb2312_to_big5` close: line 2320.
- `__from_big5_to_gb2312` declaration: line 2322.
- Chunk truncation point: line 3713 at `[0x1135] = "`.

### Chunk 2: `chunk-bd98d3556497-00002-of-00002`

# Chunk Research: `sources/base-system/glibc/iconvdata/gbbig5.c` (chunk-bd98d3556497-00002-of-00002)

## Scope
- Byte range analyzed: `262144-344207` only.
- File line coverage corresponding to this byte range: approximately `3713-4971`.
- This chunk begins in the middle of an existing table entry and ends at EOF.

## What Is Visible In This Chunk
- Tail segment of a large static mapping table using designated indexes, ending at line `4773`.
- Converter configuration macros (line `4776` onward).
- Full macro-defined conversion body for GB2312 -> BIG5 (lines `4789-4876`).
- Full macro-defined conversion body for BIG5 -> GB2312 (lines `4878-4967`).
- Inclusion of iconv template files for loop and top-level wiring (`<iconv/loop.c>`, `<iconv/skeleton.c>`).

## Visible APIs / Config / Data

### Module configuration macros
Defined in this chunk (lines `4777-4786`):
- `CHARSET_NAME "EUC-CN//"`
- `FROM_LOOP from_gb2312_to_big5`
- `TO_LOOP from_big5_to_gb2312`
- `DEFINE_INIT 1`
- `DEFINE_FINI 1`
- `MIN_NEEDED_FROM 1`
- `MAX_NEEDED_FROM 2`
- `MIN_NEEDED_TO 1`
- `MAX_NEEDED_TO 2`
- `ONE_DIRECTION 0`

Implications visible from config:
- Bidirectional conversion is enabled (`ONE_DIRECTION 0`).
- Both directions can consume/produce 1-2 bytes per step.

### Mapping data visible in this chunk
- This chunk includes the tail of a designated-initializer map, ending with `};` at line `4773`.
- Entry shape: `[0xNNNN] = "\xAA\xBB"` (or occasionally one-byte/non-contiguous sparse assignments).
- By usage in loop bodies, table entries are interpreted as C strings where:
  - `cp[0] == '\0'` means unmapped.
  - `cp[1] == '\0'` means one-byte output mapping.
  - otherwise a two-byte mapping.

Tables referenced by name in this chunk:
- `__from_gb2312_to_big5` (line `4829`).
- `__from_big5_to_gb2312` (line `4920`).

## Control Flow

### 1) GB2312 -> BIG5 (`FROM_LOOP`)
Defined by macro body at lines `4795-4874`, compiled via `#include <iconv/loop.c>` at line `4876`.

Flow:
1. Read `ch = *inptr` (line `4797`).
2. If ASCII (`ch <= 0x7f`), copy one byte (lines `4799-4800`).
3. Else if lead byte in `0xa1..0xf7` (line `4801`):
   - Require second input byte, else `__GCONV_INCOMPLETE_INPUT` (lines `4808-4813`).
   - Compute index: `idx = (lead - 0xa1) * 94` then `idx += trail - 0xa1` (lines `4816`, `4826`).
   - Validate second byte `>= 0xa1`, else illegal-sequence handler (lines `4819-4824`).
   - Lookup `cp = __from_gb2312_to_big5[idx]` (line `4829`).
   - If unmapped (`cp[0] == '\0'`, line `4830`):
     - mark illegal input (`__gconv_mark_illegal_input`) and break unless `ignore_errors_p()` (lines `4834-4836`).
     - ignore-errors fallback writes BIG5 box char `A1 BC` (lines `4845-4846`), increments `*irreversible` (line `4848`), continues.
   - Else mapped:
     - if two-byte output, ensure space (lines `4853-4859`).
     - write `cp[0]` and optional `cp[1]` (lines `4862-4864`).
   - Advance input by two bytes (line `4867`).
4. Otherwise, illegal-sequence handler (lines `4869-4873`).

### 2) BIG5 -> GB2312 (`TO_LOOP`)
Defined by macro body at lines `4884-4965`, compiled via `#include <iconv/loop.c>` at line `4967`.

Flow:
1. Read `ch = *inptr` (line `4886`).
2. ASCII fast path (`ch <= 0x7f`) copies one byte (lines `4888-4889`).
3. Else if lead byte in `0xa1..0xf9` (line `4890`):
   - Require second byte, else `__GCONV_INCOMPLETE_INPUT` (lines `4897-4902`).
   - Base index: `idx = (lead - 0xa1) * 157` (line `4905`).
   - Validate and fold trail byte:
     - `0x40..0x7e` -> `idx += trail - 0x40` (lines `4908-4909`).
     - `0xa1..0xfe` -> `idx += 0x3f + (trail - 0xa1)` (lines `4910-4912`).
     - otherwise illegal-sequence handler (lines `4913-4917`).
   - Lookup `cp = __from_big5_to_gb2312[idx]` (line `4920`).
   - If unmapped (`cp[0] == '\0'`, line `4921`):
     - mark illegal input, break unless ignoring errors (lines `4925-4927`).
     - fallback emits GB box char `A1 F5` (lines `4936-4937`), increments `*irreversible` (line `4939`), continues.
   - Else mapped:
     - check capacity for optional second output byte (lines `4945-4950`).
     - write `cp[0]`, and `cp[1]` if nonzero (lines `4953-4955`).
   - Advance input by two bytes (line `4958`).
4. Otherwise illegal-sequence handler (lines `4960-4964`).

### Top-level generation
- `#include <iconv/skeleton.c>` at line `4970` creates final gconv entrypoints using these macro definitions.

## Dependencies Visible From This Chunk
- Template dependencies:
  - `<iconv/loop.c>` (line `4876`, line `4967`).
  - `<iconv/skeleton.c>` (line `4970`).
- glibc/internal helpers/macros used by loop bodies:
  - `__glibc_unlikely`, `__builtin_expect`.
  - `STANDARD_FROM_LOOP_ERR_HANDLER`.
  - `__gconv_mark_illegal_input(step_data)`.
  - `ignore_errors_p()`.
  - status codes: `__GCONV_INCOMPLETE_INPUT`, `__GCONV_FULL_OUTPUT`.
  - stream state variables expected from loop template context: `inptr`, `inend`, `outptr`, `outend`, `result`, `irreversible`.

## Risks and Notable Behaviors
- Data loss under ignore-errors mode:
  - Unmapped characters are replaced (`A1BC` BIG5 box; `A1F5` GB box) and counted via `*irreversible`.
- Strict byte-range validation:
  - Out-of-range trail bytes invoke illegal-sequence handling; callers must handle restart/error semantics.
- Table-sentinel contract is critical:
  - Logic assumes unmapped iff `cp[0] == '\0'`; malformed table content would alter behavior.
- Output buffer pressure handling:
  - Explicit two-byte capacity checks prevent overflow, but conversion may stop with `__GCONV_FULL_OUTPUT` requiring caller retry.
- Byte-range asymmetry between directions:
  - GB2312 path expects lead `A1-F7` with trail `>=A1`.
  - BIG5 path expects lead `A1-F9` and split trail ranges `40-7E` or `A1-FE`.

## Unresolved Cross-Chunk References
Not fully resolvable inside this byte range alone:
- Full declarations/bounds/provenance of `__from_gb2312_to_big5` and `__from_big5_to_gb2312` (only tail content is visible here).
- Earlier-file comments or generator notes that explain mapping source/coverage policy.
- Actual expansion behavior and wrapper logic from:
  - `iconv/loop.c`
  - `iconv/skeleton.c`
- Exact semantics of `STANDARD_FROM_LOOP_ERR_HANDLER` and error-policy helpers outside this chunk.

## Chunk-Local Conclusion
- This chunk contains the conversion engine definitions for both directions plus the end of the mapping data.
- Core behavior is table-driven with explicit handling for ASCII passthrough, multibyte validation, unmapped substitution (when ignoring errors), and bounded-output checks.
- Remaining unknowns are framework/template expansion details and mapping-table context defined outside this chunk.
