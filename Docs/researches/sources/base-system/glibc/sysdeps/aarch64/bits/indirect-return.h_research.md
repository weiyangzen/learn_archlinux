# Research: sources/base-system/glibc/sysdeps/aarch64/bits/indirect-return.h

Source group: `group-002622-90171678de15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/aarch64/bits/endianness.h`
- Purpose: Defines AArch64 byte order selection for glibc internals via `<endian.h>`.
- Important symbols/configuration: `__BYTE_ORDER` is set to `__BIG_ENDIAN` when `__AARCH64EB__` is defined, otherwise `__LITTLE_ENDIAN`.
- Dependencies: Must be included through `<endian.h>` (`_BITS_ENDIAN_H` gate); relies on endian constants defined there.
- Integration role: Feeds architecture-specific endianness into libc and user-visible endian-dependent macros/types.
- Risks: Cross-toolchain misdefinition of `__AARCH64EB__` would silently flip byte-order assumptions and break ABI/data interpretation.
- Study notes: AArch64 is bi-endian in architecture terms; this header is the switch point glibc uses at compile time.

### `sources/base-system/glibc/sysdeps/aarch64/bits/fenv.h`
- Purpose: Declares AArch64 floating-point environment constants/types used by `<fenv.h>`.
- Important symbols/configuration: Exception bits `FE_INVALID..FE_INEXACT` (`1,2,4,8,16`), `FE_EXCEPT_SHIFT` (`8`), `FE_ALL_EXCEPT`, rounding mode masks (`FE_TONEAREST`, `FE_UPWARD`, `FE_DOWNWARD`, `FE_TOWARDZERO`), `fexcept_t`, `fenv_t{__fpcr,__fpsr}`, sentinel envs `FE_DFL_ENV`, GNU `FE_NOMASK_ENV`, C23 `femode_t`/`FE_DFL_MODE`.
- Dependencies: Include gate `_FENV_H`; feature-test paths `__USE_GNU` and `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`.
- Integration role: ABI contract between high-level fenv APIs and low-level FPCR/FPSR manipulation code on AArch64.
- Risks: Bit encodings and sentinel pointer values are ABI-critical; treating sentinel macros as real pointers is invalid.
- Study notes: Verify with AArch64 `fe*` implementation files to see how `FE_EXCEPT_SHIFT` maps FPSR status bits to FPCR control bits.

### `sources/base-system/glibc/sysdeps/aarch64/bits/fp-fast.h`
- Purpose: Publishes `FP_FAST_*` capability macros for AArch64 math.
- Important symbols/configuration: Under `__USE_ISOC99`, defines `FP_FAST_FMA` and `FP_FAST_FMAF`; defines `FP_FAST_FMAL` only if compiler provides `__FP_FAST_FMAL`.
- Dependencies: Must come via `<math.h>` (`_MATH_H` gate); partially driven by compiler predefined macros.
- Integration role: Lets libc consumers choose optimized code paths where `fma*` is considered fast.
- Risks: Performance-tuning code may over-assume hardware/compiler behavior if toolchain macros are inconsistent.
- Study notes: This affects optimization hints, not numerical semantics.

### `sources/base-system/glibc/sysdeps/aarch64/bits/indirect-return.h`
- Purpose: Defines `__INDIRECT_RETURN` attribute selection for AArch64 `ucontext`/`swapcontext` behavior.
- Important symbols/configuration: Chooses `__attribute__((__indirect_return__))` if available; else `__returns_twice__` when GCS default is enabled (`__ARM_FEATURE_GCS_DEFAULT`); else empty.
- Dependencies: Include gate `_UCONTEXT_H`; depends on `__glibc_has_attribute(...)` and target/compiler feature macros.
- Integration role: Annotates control-flow behavior so compiler optimizations remain compatible with indirect-return paths (notably with GCS).
- Risks: Missing/weak attribute path can cause optimizer assumptions that are unsafe for unusual return control flow; fallback `returns_twice` may reduce optimization and trigger build edge cases.
- Study notes: Track where `__INDIRECT_RETURN` is applied in `ucontext` declarations and swapcontext implementation.

### `sources/base-system/glibc/sysdeps/aarch64/bits/link.h`
- Purpose: Defines AArch64 `LD_AUDIT` PLT entry/exit ABI structs and hook prototypes.
- Important symbols/configuration: `La_aarch64_vector` union (`float/double/long double`), `La_aarch64_regs`, `La_aarch64_retval`, and exported hooks `la_aarch64_gnu_pltenter` / `la_aarch64_gnu_pltexit`.
- Dependencies: Include gate `_LINK_H`; uses `uint64_t`, `uintptr_t`, `ElfW(...)`, C linkage macros.
- Integration role: Dynamic linker audit interface between rtld and audit modules, mapping register state and return values.
- Risks: Struct layout/signature changes are ABI-breaking for external audit DSOs; register-field interpretation must match AArch64 calling convention.
- Study notes: Compare with generic `link.h` audit docs and AArch64 psABI register conventions for precise field semantics.

### `sources/base-system/glibc/sysdeps/aarch64/bits/setjmp.h`
- Purpose: Declares AArch64 jump-buffer storage type used by `setjmp`/`longjmp`.
- Important symbols/configuration: `__jmp_buf` is `unsigned long long[22]`; comment specifies saved registers `x19-x30`, `sp`, `d8-d15`.
- Dependencies: Include gate requires `<setjmp.h>` or `<pthread.h>`; excluded for assembler (`_ASM`).
- Integration role: Fixed storage ABI shared with assembly implementations of setjmp/longjmp and related threading/cancellation paths.
- Risks: Any layout mismatch with assembly code is catastrophic; only callee-saved subset is preserved, so assumptions beyond documented state are unsafe.
- Study notes: Cross-check slot order in AArch64 `setjmp.S`/`longjmp.S` for exact mapping.

### `sources/base-system/glibc/sysdeps/aarch64/bits/wordsize.h`
- Purpose: Sets core word-size constants for AArch64 glibc build.
- Important symbols/configuration: `__WORDSIZE 64`; `__WORDSIZE_TIME64_COMPAT32 0`.
- Dependencies: Consumed by broader glibc headers for type/ABI selection.
- Integration role: Drives compile-time decisions for data model and time-related ABI compatibility paths.
- Risks: Hardcoded values assume LP64-style AArch64 glibc target; wrong selection would cascade into type-size/ABI inconsistencies.
- Study notes: Useful anchor when tracing why AArch64 uses native 64-bit time interfaces without compat32 time mode in this configuration.

