# Research: sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/math-use-builtins-sqrt.h

Source group: `group-002774-a649844383a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/fraiseexcpt.c`
- **Purpose**: ColdFire-FPU implementation of `feraiseexcept`, raising IEEE-754 exception flags/signals requested by `excepts`.
- **Important symbols/config**:
  - `__feraiseexcept(int excepts)` main entry.
  - Local inline helper `raise_one_exception(mask)`.
  - Raises in fixed order: `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`.
  - Uses FPSR manipulation: sets both `EXC` and `AEXC` bits via `(mask << 6) | mask`.
- **Dependencies**:
  - `<fenv.h>` exception masks.
  - ColdFire FPU asm ops: `fmove.l` for FPSR read/write and arithmetic-trigger instruction.
  - glibc symbol plumbing: `libm_hidden_def`, `weak_alias`, `libm_hidden_weak`.
- **Integration role**: Architecture-specific `sysdeps` override for m68k/ColdFire fenv behavior, ensuring libm/libc exception semantics match hardware requirements.
- **Risks**:
  - Strongly tied to FPSR bit layout and instruction semantics; portability is zero outside ColdFire FPU.
  - Exception ordering is intentional and subtle; refactors could silently break standards-visible behavior.
- **Study notes**:
  - Key design detail: exception is not only flag write; it is flag write + arithmetic instruction to trigger.
  - The explicit ordering policy is core behavior, not incidental implementation detail.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/math-use-builtins-sqrt.h`
- **Purpose**: Per-target build-time policy for sqrt builtin usage.
- **Important symbols/config**:
  - `USE_SQRT_BUILTIN 1`
  - `USE_SQRTF_BUILTIN 1`
  - `USE_SQRTL_BUILTIN 0`
  - `USE_SQRTF128_BUILTIN 0`
- **Dependencies**: Consumed by glibc math build machinery/macros deciding whether to emit builtin-backed implementations.
- **Integration role**: Enables compiler builtins for `sqrt`/`sqrtf` on this target, disables for `long double`/`_Float128`.
- **Risks**:
  - Assumes compiler+ABI correctness for enabled builtins.
  - Disabled long-double/f128 builtins imply alternate paths; behavior/perf differences across precisions.
- **Study notes**:
  - This is policy metadata, not executable logic, but it affects generated math code paths globally for this target.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_fabs.c`
- **Purpose**: ColdFire asm implementation of `fabs(double)`.
- **Important symbols/config**:
  - `__fabs(double x)` with `fdabs.d`.
  - `libm_alias_double(__fabs, fabs)` exports public aliasing.
- **Dependencies**:
  - `<libm-alias-double.h>` alias macros.
  - ColdFire FPU instruction `fdabs.d`.
- **Integration role**: Replaces generic `fabs` with direct hardware absolute-value operation.
- **Risks**:
  - Inline asm constraints and mnemonic correctness are architecture/compiler-sensitive.
- **Study notes**:
  - Minimal wrapper: in-place register transform and return.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_fabsf.c`
- **Purpose**: ColdFire asm implementation of `fabsf(float)`.
- **Important symbols/config**:
  - `__fabsf(float x)` with `fsabs.s`.
  - Uses `libm_alias_float`.
- **Dependencies**:
  - `<libm-alias-float.h>`.
  - ColdFire FPU `fsabs.s`.
- **Integration role**: Target-specific fast path for float absolute value.
- **Risks**:
  - Alias macro call is `libm_alias_float(__fabs, fabs)` while function is `__fabsf`; likely macro-pattern-dependent but worth verifying.
- **Study notes**:
  - Compare with other `*_float` files for consistent alias conventions in this tree.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_lrint.c`
- **Purpose**: Implements `lrint(double)` using FPU conversion to 32-bit integer.
- **Important symbols/config**:
  - `__lrint(double x)`.
  - asm: `fmove.l %1,%0` writes rounded integer result into `long int`.
  - `libm_alias_double(__lrint, lrint)`.
- **Dependencies**:
  - `<libm-alias-double.h>`.
  - FPU rounding mode/state determine result/exceptions.
- **Integration role**: Architecture-specialized rounding-conversion path for libm.
- **Risks**:
  - Depends on active floating-point rounding mode and exception behavior; ABI assumptions about `long int` width matter.
- **Study notes**:
  - Implementation relies on hardware conversion semantics, not software fallback logic.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_lrintf.c`
- **Purpose**: Implements `lrintf(float)` via FPU integer move/conversion.
- **Important symbols/config**:
  - `__lrintf(float x)`.
  - asm: `fmove.l`.
  - `libm_alias_float(...)`.
- **Dependencies**:
  - `<libm-alias-float.h>`.
  - Same FPU rounding/exception environment as `lrint`.
- **Integration role**: Float-precision variant of target-specific `lrint`.
- **Risks**:
  - Alias macro uses `__lrint` not `__lrintf`; may be intentional macro scheme or a subtle naming hazard to verify.
- **Study notes**:
  - Pair-review with `s_lrint.c` helps confirm expected symbol wiring pattern.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_rint.c`
- **Purpose**: Implements `rint(double)` using hardware round-to-integer-in-floating-format.
- **Important symbols/config**:
  - `#define NO_MATH_REDIRECT` before alias header.
  - `__rint(double x)` with `fint.d`.
  - `libm_alias_double(__rint, rint)`.
- **Dependencies**:
  - `<libm-alias-double.h>`.
  - FPU rounding mode controls output.
- **Integration role**: Target override ensuring efficient hardware-backed `rint`.
- **Risks**:
  - `NO_MATH_REDIRECT` impacts header behavior/symbol redirection; changes here can affect ABI-level symbol mapping.
- **Study notes**:
  - `fint.*` indicates rounding in FP domain, unlike `lrint*` which returns integer type.

---

### `sources/base-system/glibc/sysdeps/m68k/coldfire/fpu/s_rintf.c`
- **Purpose**: Implements `rintf(float)` with FPU round instruction and explicit cast back to float.
- **Important symbols/config**:
  - `#define NO_MATH_REDIRECT`.
  - `__rintf(float x)`: computes via `double result; asm("fint.s ...")`, returns `(float)result`.
  - `libm_alias_float(...)`.
- **Dependencies**:
  - `<libm-alias-float.h>`.
  - ColdFire `fint.s`.
- **Integration role**: Float rounding override aligned with target FPU behavior.
- **Risks**:
  - Intermediate `double` storage may be intentional for constraints/ABI, but it is a detail worth validating for edge-case exactness.
  - Alias macro again references `__rint` not `__rintf`; verify convention.
- **Study notes**:
  - Compare instruction suffix/operand constraints with `s_rint.c` to understand precision and register-class handling differences.

