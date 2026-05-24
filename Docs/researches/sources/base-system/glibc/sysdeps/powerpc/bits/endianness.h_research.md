# Research: sources/base-system/glibc/sysdeps/powerpc/bits/endianness.h

Source group: `group-002849-948b56bc80d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/powerpc/bits/endianness.h`

- **Purpose**: PowerPC-specific byte-order selection for glibc internals; maps compiler/ABI endianness macros to `__BYTE_ORDER`.
- **Important symbols/config**:
  - Include guard `_BITS_ENDIANNESS_H`.
  - Enforced include path: errors unless pulled via `<endian.h>` (`_BITS_ENDIAN_H` must be set).
  - Sets `__BYTE_ORDER` to `__BIG_ENDIAN` or `__LITTLE_ENDIAN` based on `__BIG_ENDIAN__/_BIG_ENDIAN` and `__LITTLE_ENDIAN__/_LITTLE_ENDIAN`.
- **Dependencies**: Assumes endian constants/macros are already available from the higher-level endian headers.
- **Integration role**: Low-level architecture hook so generic code can branch on endian uniformly.
- **Risks**:
  - If both big/little macros are mis-defined by toolchain, behavior is ambiguous (later definition wins).
  - No fallback if neither macro is defined.
- **Study notes**: Tiny but critical ABI glue; correctness depends on compiler predefined macros for target triple.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/fenv.h`

- **Purpose**: Defines PowerPC floating-point exception flags, rounding modes, and environment types backing `<fenv.h>`.
- **Important symbols/config**:
  - Exception macros mapped to FPSCR bit positions: `FE_INEXACT`, `FE_DIVBYZERO`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_INVALID`, plus `FE_ALL_EXCEPT`.
  - GNU-only invalid subflags under `__USE_GNU` (e.g., `FE_INVALID_SNAN`, `FE_INVALID_SQRT`) and `FE_ALL_INVALID`.
  - Rounding modes: `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`.
  - Types: `fexcept_t` = `unsigned int`, `fenv_t` = `double`.
  - Env constants: `FE_DFL_ENV`, GNU extras `FE_ENABLED_ENV`, `FE_NONIEEE_ENV`, aliases `FE_NOMASK_ENV`, `FE_MASK_ENV`.
  - C23 IEC extension gate: `__GLIBC_USE (IEC_60559_BFP_EXT_C23)` adds `femode_t`/`FE_DFL_MODE`.
- **Dependencies**:
  - Must be included through `<fenv.h>`.
  - Relies on glibc feature-test machinery (`__USE_GNU`, `__GLIBC_USE(...)`).
  - Runtime behavior references `fesetenv` + `prctl` side effects for exception mode.
- **Integration role**: Contract layer between ISO/GNU fenv APIs and PowerPC FPSCR/MSR semantics.
- **Risks**:
  - `FE_INVALID` uses summary-bit representation (not full raw invalid-bit set), so bit-level assumptions can fail.
  - “Enable exceptions” macros do not by themselves trigger traps; behavior depends on subsequent API calls and processor mode.
  - Performance impact noted when precise exception mode is enabled.
- **Study notes**: The comments are part of the API semantics; they explain why bit choices differ from literal hardware bitfields.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/floatn.h`

- **Purpose**: PowerPC feature gating and compatibility shims for TS 18661-3 `_FloatN`/`_FloatNx` support, especially binary128.
- **Important symbols/config**:
  - `__HAVE_FLOAT128` requires `_ARCH_PWR8`, little-endian, ELFv2 (`_CALL_ELF == 2`), `__FLOAT128__`, and no `__NO_LONG_DOUBLE_MATH`.
  - `__HAVE_DISTINCT_FLOAT128`, `__HAVE_FLOAT64X`, `__HAVE_FLOAT64X_LONG_DOUBLE`.
  - Literal/type helpers: `__f128(x)`, `_Float128` typedef fallback, `__CFLOAT128`.
  - GCC-version shims for missing builtins (`__builtin_*f128` mapped to `*q` variants, signbit workaround).
- **Dependencies**:
  - Includes `<features.h>`, `<bits/long-double.h>`, `<bits/floatn-common.h>`.
  - Heavy dependence on compiler version macros and C vs C++ mode.
- **Integration role**: Ensures headers/APIs expose consistent float128 interfaces across varying GCC/C++ support levels.
- **Risks**:
  - Complex preprocessor matrix; wrong toolchain defines can silently change ABI/API surface.
  - Fallback typedefs in older C++ modes may differ in behavior/diagnostics from native `_Float128`.
- **Study notes**: Key for understanding when glibc routes math calls to `*f128` symbols versus long-double paths.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/fp-fast.h`

- **Purpose**: Defines `FP_FAST_*` macros indicating fast fused-multiply-add availability on PowerPC.
- **Important symbols/config**:
  - Guarded for `<math.h>` and `__USE_ISOC99`.
  - Defines `FP_FAST_FMA` / `FP_FAST_FMAF` when hardware FP registers exist (`!_SOFT_FLOAT && !__NO_FPRS__`) or compiler advertises `__FP_FAST_FMA*`.
  - `FP_FAST_FMAL` only if `__FP_FAST_FMAL` is set.
- **Dependencies**: Depends on compiler predefined macros and build flags controlling soft-float/FPR availability.
- **Integration role**: Allows libm/users to select fast paths conditionally per C standard macros.
- **Risks**:
  - Macro indicates expected performance characteristics, not absolute latency guarantees on all microarchitectures.
- **Study notes**: This is capability signaling, not function implementation.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/hwcap.h`

- **Purpose**: PowerPC `AT_HWCAP`/`AT_HWCAP2` bit definitions for querying CPU/kernel-exposed capabilities via auxv.
- **Important symbols/config**:
  - Include restriction: only through `<sys/auxv.h>` or sysdep internals.
  - Large constant set: e.g., `PPC_FEATURE_HAS_ALTIVEC`, `PPC_FEATURE_HAS_VSX`, `PPC_FEATURE2_HAS_IEEE128`, `PPC_FEATURE2_MMA`, ISA level flags (`ARCH_2_07`, `ARCH_3_00`, `ARCH_3_1`).
  - Comment notes values must match kernel `asm/cputable.h`.
- **Dependencies**: Kernel ABI agreement for auxv bit numbering; glibc consumers use `getauxval`.
- **Integration role**: Shared namespace for runtime dispatch and feature probing in userland.
- **Risks**:
  - Any mismatch with kernel headers breaks feature detection.
  - Presence of a bit does not guarantee identical performance/behavior across chips.
- **Study notes**: Central reference for PowerPC runtime CPU dispatch logic.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/link.h`

- **Purpose**: PowerPC-specific dynamic linker auditing ABI (`la_*_gnu_pltenter/pltexit`) type/layout declarations.
- **Important symbols/config**:
  - Include only via `<link.h>`.
  - Split by `__ELF_NATIVE_CLASS` (32 vs 64) and PPC64 ABI variant (`_CALL_ELF != 2` vs ELFv2).
  - Defines register snapshot/return structs:
    - `La_ppc32_regs`, `La_ppc32_retval`
    - `La_ppc64_regs`, `La_ppc64_retval`
    - `La_ppc64v2_regs`, `La_ppc64v2_retval`
  - Declares ABI-specific audit hook prototypes for PLT entry/exit.
- **Dependencies**:
  - ELF type definitions (`Elf32_*`, `Elf64_*`), `uintptr_t`, C linkage macros.
  - Tight coupling to rtld-audit interface and ABI calling conventions.
- **Integration role**: Enables audit modules to inspect/modify symbol binding calls with architecture-correct register layouts.
- **Risks**:
  - Struct layout/alignment is ABI-critical; any drift breaks audit modules.
  - Distinct ELFv1/ELFv2 paths are easy to misuse if target ABI assumptions are wrong.
- **Study notes**: Treat as binary interface spec, not ordinary internal header.

---

### `sources/base-system/glibc/sysdeps/powerpc/bits/setjmp.h`

- **Purpose**: Defines PowerPC machine-dependent `__jmp_buf` storage layout used by `setjmp`/`longjmp`.
- **Important symbols/config**:
  - Include restriction: must come via `<setjmp.h>` or `<pthread.h>`.
  - Uses `long int` array representation (not struct) for assembly simplicity.
  - Includes `<bits/wordsize.h>` and branches on `__WORDSIZE`:
    - 64-bit: `long int __jmp_buf[64]` aligned 16.
    - 32-bit: enlarged `__jmp_buf[64 + (12 * 4)]` aligned 16 for Altivec ABI padding constraints.
- **Dependencies**: Hard-coupled to PowerPC ABI register-save conventions and assembly implementations of setjmp/longjmp.
- **Integration role**: Foundation type for control-flow state save/restore and pthread cancellation internals.
- **Risks**:
  - Size/layout changes impact ABI compatibility of binaries/libraries expecting legacy `jmp_buf` layout.
  - 32-bit Altivec notes indicate historical incompatibility/versioning complexity.
- **Study notes**: Comments explain why seemingly oversized buffers exist; this is ABI and assembly contract preservation.

