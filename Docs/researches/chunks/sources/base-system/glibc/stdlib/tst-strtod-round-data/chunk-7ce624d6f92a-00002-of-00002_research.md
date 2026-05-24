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

