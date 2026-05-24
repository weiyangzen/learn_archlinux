# Research: sources/base-system/glibc/sysdeps/x86_64/x32/fpu/s_lrintl.S

Source group: `group-003264-7be089905909`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/x32/fpu/s_lrint.S`

- **Purpose**: x32-specific `lrint` implementation for `double`, rounding to integral `long` using current FP rounding mode.
- **Important symbols/config**: `ENTRY(__lrint)`, single instruction `cvtsd2si %xmm0,%eax`, `libm_alias_double(__lrint, lrint)`.
- **Dependencies**: `sysdep.h` (entry/exit macros), `libm-alias-double.h` (public symbol aliasing), SSE2 conversion semantics and MXCSR rounding control.
- **Integration role**: Arch/ABI override under `sysdeps/x86_64/x32/fpu`; selected instead of generic code for fast leaf-call behavior.
- **Risks/edge behavior**: Overflow/NaN/inexact handling is entirely instruction-driven (`FE_INVALID`/`FE_INEXACT` behavior, implementation-defined return on invalid conversion). No explicit errno path.
- **Study notes**: On x32, `long` is 32-bit, so `%eax` return is ABI-correct.

### `sources/base-system/glibc/sysdeps/x86_64/x32/fpu/s_lrintf.S`

- **Purpose**: x32-specific `lrintf` for `float`.
- **Important symbols/config**: `ENTRY(__lrintf)`, `cvtss2si %xmm0,%eax`, `libm_alias_float(__lrint, lrint)`.
- **Dependencies**: `sysdep.h`, `libm-alias-float.h`, SSE scalar float-to-int conversion and MXCSR rounding mode.
- **Integration role**: Float companion of `lrint`, providing minimal assembly fast-path for x32.
- **Risks/edge behavior**: Same conversion exception profile as `lrint` (`NaN`/overflow invalid, inexact possible).  
- **Study notes**: Alias macro call uses base name `__lrint`; likely intentional macro suffixing behavior, worth confirming in `libm-alias-float.h` expansion during deeper symbol-audit.

### `sources/base-system/glibc/sysdeps/x86_64/x32/fpu/s_lrintl.S`

- **Purpose**: x32-specific `lrintl` for `long double` (80-bit extended precision).
- **Important symbols/config**: `ENTRY(__lrintl)`, `fldt 8(%rsp)`, `fistpl -4(%rsp)`, `fwait`, `movl -4(%rsp),%eax`, `libm_alias_ldouble(__lrint, lrint)`.
- **Dependencies**: `sysdep.h`, `libm-alias-ldouble.h`, x87 FPU stack ops and x87 control-word rounding mode.
- **Integration role**: Separate x87 path required because `long double` is not handled by SSE scalar convert instructions here.
- **Risks/edge behavior**:
  - Uses x87 rounding state, while `lrint/lrintf` use MXCSR; if caller desynchronizes these states, variants can round differently.
  - Scratch write at `-4(%rsp)` relies on user-space red-zone conventions.
  - Conversion exceptions surfaced via `fwait`.
- **Study notes**: Argument load from stack (`8(%rsp)`) reflects ABI passing for this type in this target path; return remains 32-bit `long` in `%eax` for x32.

