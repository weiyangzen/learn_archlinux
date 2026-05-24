# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power6x/fpu/s_lround.S

Source group: `group-002885-1e9dd1225c26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power6x/fpu/Implies`
- **Purpose**: Declares that this `power6x/fpu` sysdeps directory inherits from `powerpc/powerpc32/power6/fpu`.
- **Important symbols/config**: Single line path entry; this is a sysdeps selection/config mechanism, not code.
- **Dependencies**: Depends on glibc sysdeps resolver behavior to pull fallback implementations from the implied directory.
- **Integration role**: Prevents duplication by reusing POWER6 FPU implementations unless overridden in `power6x/fpu`.
- **Risks**: Silent behavioral coupling to parent directory; changes in `power6/fpu` can affect `power6x` unexpectedly if not audited.
- **Study notes**: When tracing symbol origin, check `power6x/fpu` first, then implied `power6/fpu`.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power6x/fpu/s_lrint.S`
- **Purpose**: POWER6x/PowerPC32 assembly implementation of `__lrint` (double to `long int`) with libm aliases for `lrint` and float variants.
- **Important symbols/config**: `ENTRY(__lrint)`, `fctiw`, `mftgpr`, `libm_alias_double`, `strong_alias(__lrint, __lrintf)`, `libm_alias_float`, `.machine "power6"`.
- **Dependencies**: `<sysdep.h>` for entry/exit macros, `<math_ldbl_opt.h>` and libm alias headers for ABI symbol wiring; relies on POWER6 FPU/GPR transfer instructions.
- **Integration role**: Provides a fast arch-specific backend for `lrint` in glibc `libm`, with symbol aliasing so one body serves double/float entry points on this target.
- **Risks**: `lrint` follows current FP rounding mode and can raise FP exceptions on invalid/overflow/inexact per hardware behavior; correctness depends on ABI expectations for `long` width and PPC32 calling convention.
- **Study notes**: This is intentionally minimal: hardware conversion (`fctiw`) does rounding-mode-sensitive integer conversion, then moves result to `r3` return register.

### `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power6x/fpu/s_lround.S`
- **Purpose**: POWER6x/PowerPC32 assembly implementation of `__lround` (round to nearest, halfway away from zero, mode-independent), with aliases for `lround`/`lroundf`.
- **Important symbols/config**: `ENTRY(__lround)`, `frin` (pre-round), `fctiwz` (convert with round toward zero), `mftgpr`, alias macros, `.machine "power6"`.
- **Dependencies**: Same glibc macro/alias headers as above; depends on POWER6 V2.02 `frin` semantics plus integer conversion instruction behavior.
- **Integration role**: Enforces POSIX/IEEE `lround` semantics despite PPC default tie-to-even behavior by doing explicit pre-rounding before truncating conversion.
- **Risks**: Edge-case sensitivity around NaN/Inf/out-of-range inputs and FP exceptions; if instruction semantics differ across cores/toolchains, halfway-case behavior could regress.
- **Study notes**: Key design trick is two-step rounding: `frin` establishes target integral FP value, then `fctiwz` performs deterministic integer extraction independent of current rounding mode.

