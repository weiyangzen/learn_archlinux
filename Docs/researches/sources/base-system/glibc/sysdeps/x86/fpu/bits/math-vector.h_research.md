# Research: sources/base-system/glibc/sysdeps/x86/fpu/bits/math-vector.h

Source group: `group-003222-1397aa486cfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86/fpu/bits/fenv.h`

- **Purpose**
  - x86-specific backing definitions for `<fenv.h>`: floating-point exception flags, rounding mode constants, and ABI-visible environment structs (`fexcept_t`, `fenv_t`, `femode_t`).
  - Enforces include discipline (`#error` if included directly).

- **Important symbols / configuration**
  - Exception macros: `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`; aggregate `FE_ALL_EXCEPT`.
  - Internal-only bit: `__FE_DENORM` exists but is intentionally excluded from `FE_ALL_EXCEPT`.
  - Rounding macros: `FE_TONEAREST`, `FE_DOWNWARD`, `FE_UPWARD`, `FE_TOWARDZERO` using x87 control-word bit positions.
  - Types:
    - `fexcept_t`: `unsigned short`.
    - `fenv_t`: layout matching x87 `fstenv`, plus `__mxcsr` on `__x86_64__`.
    - `femode_t` (C23 IEC 60559 ext gate): control-word + `__mxcsr`.
  - Special environment/mode pointers:
    - `FE_DFL_ENV` (`-1`), `FE_NOMASK_ENV` (`-2`, GNU), `FE_DFL_MODE` (`-1L`, C23 mode API).
  - Feature gates: `__USE_GNU`, `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`, `__x86_64__`.

- **Dependencies**
  - Public API surface via `<fenv.h>`.
  - Hardware contract with x87 environment format and SSE `mxcsr`.
  - Glibc feature-test macro system controls symbol visibility.

- **Integration role**
  - Provides architecture-specific constants/struct ABI used by `fe*` runtime functions (save/restore env, set rounding, inspect/clear exceptions).
  - Bridges old x87 and SSE control state in one environment representation on x86_64.

- **Risks / caveats**
  - Struct layout is ABI-sensitive; any field/order mismatch breaks environment save/restore interoperability.
  - Sentinel pointer macros (`(const ... *)-1/-2`) are API conventions, not dereferenceable addresses.
  - Behavior differs by arch/feature macros (e.g., `__mxcsr` presence, `femode_t` availability).

- **Study notes**
  - Follow usages in glibc `fenv` implementation (`fegetenv`, `fesetenv`, `feholdexcept`, mode APIs) to see exact sentinel handling.
  - Compare x86 vs other arch `bits/fenv.h` to understand portability limits of direct constant assumptions.

---

### `sources/base-system/glibc/sysdeps/x86/fpu/bits/math-vector.h`

- **Purpose**
  - x86_64-specific SIMD declaration policy for libm functions exposed through `<math.h>`.
  - Adds compiler/OpenMP vectorization attributes to many scalar math declarations when conditions allow.

- **Important symbols / configuration**
  - Include guard enforcement: must come via `<math.h>`.
  - Baseline include: `<bits/libm-simd-decl-stubs.h>` (default empty macros).
  - Activation conditions:
    - `__x86_64__`
    - `__FAST_MATH__`
    - and either:
      - OpenMP 4.0+ (`_OPENMP >= 201307`) -> `_Pragma("omp declare simd notinbranch")`
      - or GCC >= 6 -> `__attribute__((__simd__("notinbranch")))`
  - Defines `__DECL_SIMD_x86_64`, then overrides many `__DECL_SIMD_<func>` macros (`sin`, `cos`, `exp`, `log*`, `pow*`, trig/hyperbolic/error functions, etc.) to that value.

- **Dependencies**
  - Compiler capability (`_Pragma omp declare simd` or GCC simd attribute support).
  - Upstream macro consumption in glibc math declaration headers that attach these `__DECL_SIMD_*` markers to function prototypes.

- **Integration role**
  - Central architecture policy switch: this header does not implement vector math; it annotates declarations so compilers can generate SIMD call paths to corresponding vector-capable libm entry points/ABI conventions.

- **Risks / caveats**
  - Requires `__FAST_MATH__`; users opting for strict IEEE semantics won’t get these SIMD annotations.
  - Toolchain/version gating can silently disable vector annotations, creating performance variance across builds.
  - `notinbranch` constrains intended vector call usage; misuse/expectation mismatch can reduce vectorization effectiveness.

- **Study notes**
  - Trace where `__DECL_SIMD_*` is expanded in glibc math prototype headers to see exact annotated signatures.
  - Validate generated declarations under different compile modes (`-ffast-math`, OpenMP on/off, GCC/Clang) to confirm when SIMD metadata appears.

