# Research: sources/base-system/glibc/stdlib/tst-strtod-round-data

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/stdlib/tst-strtod-round-data`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/stdlib/tst-strtod-round-data/chunk-7ce624d6f92a-00001-of-00002_research.md` |
| 2 | 262144-438243 | `Docs/researches/chunks/sources/base-system/glibc/stdlib/tst-strtod-round-data/chunk-7ce624d6f92a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ce624d6f92a-00001-of-00002`

## CHUNK: `sources/base-system/glibc/stdlib/tst-strtod-round-data` (bytes 0–262144)

### Purpose
This chunk is a **test-vector dataset** for `strtod`-family rounding tests (inferred from filename `tst-strtod-round-data`). It contains thousands of numeric literals designed to stress decimal/hex parsing and rounding behavior at edge boundaries.

### Important symbols / configuration patterns
- No code symbols; content is line-based numeric literals.
- Repeated “neighbor” triples around rounding ties:
  - `...499`, `...500`, `...501`
  - exact boundary with ±epsilon variants.
- Mixed formats:
  - Decimal scientific notation (`e±N`)
  - Hex float notation (`0x1p-150`, `-0x0.7p-1074`)
  - Signed values and very long mantissas.
- Clear boundary-focused values for multiple FP ranges:
  - Near `1.0` with tiny deltas.
  - Around `float`/`double` maxima and subnormals (e.g., ~`3.402823...e38`, ~`1.797693...e308`, ~`e-45`, ~`e-324`).
  - Very large exponent-magnitude cases (`e-4951`, huge integer-like mantissas), likely targeting extended formats.

### Dependencies
- Consumed by a test harness in glibc `stdlib` tests (line-by-line input data).
- Indirectly depends on runtime conversion routines (`strtof/strtod/strtold`) and rounding-mode handling in the associated test program.

### Integration role
- Acts as canonical input corpus for regression/precision testing.
- Separates test data from test logic, allowing deterministic replay across architectures/libc builds.

### Risks
- **Order/line integrity is critical**: reordering/removing lines can desynchronize expected test behavior.
- Minor textual edits (trailing digits, sign, exponent, trailing zeros) can change expected rounding outcomes.
- Extremely long literals may expose parser/performance/locale-sensitive behavior; accidental formatting normalization is dangerous.

### Study notes
- Treat as immutable golden data.
- When analyzing failures, group by literal families:
  1. near-1.0 tie cases,
  2. max finite boundaries,
  3. subnormal/underflow boundaries,
  4. hex-float boundary probes.
- This is only **chunk 1/2**; final conclusions about coverage should wait for the second chunk.

### Chunk 2: `chunk-7ce624d6f92a-00002-of-00002`

## Chunk Notes: `tst-strtod-round-data` (partial tail)

- **Source chunk role**
  - This chunk is the late portion of [`tst-strtod-round-data`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/tst-strtod-round-data) (roughly lines 133–279), a line-oriented corpus of input strings for `strtod` rounding/exception tests.

- **Purpose in this chunk**
  - Stress rounding and exception behavior at extreme boundaries: tiny magnitudes, huge magnitudes, overflow literals, sign symmetry, and half-ULP-style neighbors.
  - Provide deterministic tie/boundary inputs that the generator converts into expected outputs for multiple FP formats and rounding modes.

- **Important symbols / configuration evidenced**
  - Extreme decimal exponents around `e-4951/e-4952/e-4966` and signed mirrors (lines ~133–150).
  - Max-like decimal integers and signed forms (lines 151–156), plus explicit overflow-style hex literal `+0x.800...p1025` (line 157).
  - Dense `1 + 2^-n` progression from `1.5` down to very tiny increments near 1 (lines 158–267), targeting rounding transition points.
  - Hex literals around subnormal/min-normal boundaries (lines 268–279), including `p-1022`, `p-16382`, `p-16383`.

- **Dependencies**
  - Consumed by [`gen-tst-strtod-round.c`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/gen-tst-strtod-round.c#L45), which reads each line and uses MPFR (`mpfr_strtofr`, multiple rounding modes) to emit [`tst-strtod-round-data.h`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/tst-strtod-round-data.h).
  - Generated header is included by [`tst-strtod-round-skeleton.c`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/tst-strtod-round-skeleton.c#L215), which validates value, `FE_INEXACT`, `FE_OVERFLOW`, `FE_UNDERFLOW`, and `errno`.

- **Integration role**
  - Feeds `TEST(...)` entries spanning float/double/long-double format variants and rounding modes (`FE_TONEAREST`, `FE_DOWNWARD`, `FE_TOWARDZERO`, `FE_UPWARD`) in the skeleton.
  - Wired into stdlib tests via [`Makefile`](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/stdlib/Makefile#L357) (`tst-strtod-round`).

- **Risks**
  - Editing/removing “nearby triplets” (`x-ε`, `x`, `x+ε`) can silently drop tie-boundary coverage.
  - Very long numeric lines are fragile for tooling, diffs, and accidental formatting.
  - Regeneration depends on MPFR behavior/workarounds in generator; toolchain/version drift can alter expected tables.
  - Underflow/tininess semantics are nuanced (`!TININESS_AFTER_ROUNDING` emitted by generator logic), so case intent is easy to break unintentionally.

- **Study notes**
  - Treat each line as a single atomic test seed; preserve exact text.
  - When modifying corpus, regenerate header with the documented generator command and review exception flags as carefully as numeric outputs.
