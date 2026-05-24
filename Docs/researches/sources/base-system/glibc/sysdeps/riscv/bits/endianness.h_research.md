# Research: sources/base-system/glibc/sysdeps/riscv/bits/endianness.h

Source group: `group-002985-a7fa64b481be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/riscv/bits/endianness.h`
- **Purpose:** Defines RISC-V byte order for glibc internals.
- **Important symbols/config:**
  - Include guard `_BITS_ENDIANNESS_H`.
  - Direct-include protection via `_BITS_ENDIAN_H`.
  - `__BYTE_ORDER` set to `__LITTLE_ENDIAN`.
- **Dependencies:**
  - Consumed through `<endian.h>` (not directly).
  - Requires endian macro namespace from surrounding glibc headers.
- **Integration role:** Architecture override under `sysdeps/riscv` so generic libc code sees correct target endianness at compile time.
- **Risks:**
  - Hard-coded little-endian; incompatible with potential big-endian RISC-V variants.
  - If included directly, build intentionally fails.
- **Study notes:** Tiny but foundational; many ABI/layout decisions transitively depend on `__BYTE_ORDER`.

### `sources/base-system/glibc/sysdeps/riscv/bits/fenv.h`
- **Purpose:** RISC-V floating-point environment definitions used by `<fenv.h>`.
- **Important symbols/config:**
  - Exception masks: `FE_INEXACT`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_DIVBYZERO`, `FE_INVALID`, plus `FE_ALL_EXCEPT`.
  - Rounding modes: `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_DOWNWARD`, `FE_UPWARD`.
  - Types: `fexcept_t`, `fenv_t` as `unsigned int`.
  - Defaults: `FE_DFL_ENV`; optional C23 IEC 60559 extension `femode_t` and `FE_DFL_MODE` behind `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`.
- **Dependencies:**
  - Must be included via `<fenv.h>`.
  - Depends on glibc feature-test plumbing (`__GLIBC_USE(...)`).
- **Integration role:** Provides architecture-specific constants/ABI types that `fenv` APIs (`fe*`) use.
- **Risks:**
  - Numeric values must match hardware/FCSR encoding; mismatch would silently break exception/rounding control.
  - `unsigned int` storage choice assumes register-width compatibility for represented state.
- **Study notes:** Enum+macro dual pattern preserves macro API while also providing enum constants.

### `sources/base-system/glibc/sysdeps/riscv/bits/link.h`
- **Purpose:** RISC-V audit/dynamic-linker interface declarations for PLT entry/exit hooks.
- **Important symbols/config:**
  - `La_riscv_regs`: captures integer arg regs `a0-a7`, FP arg regs `fa0-fa7`, plus `ra`, `sp`.
  - `La_riscv_retval`: return register snapshot (`a0/a1`, `fa0/fa1`).
  - Hook prototypes:
    - `la_riscv_gnu_pltenter(...) -> ElfW(Addr)`
    - `la_riscv_gnu_pltexit(...) -> unsigned int`
- **Dependencies:**
  - Must be included via `<link.h>`.
  - Uses `ElfW(...)`, `uintptr_t`, `__BEGIN_DECLS/__END_DECLS`, and rtld-audit conventions.
- **Integration role:** ABI contract between runtime linker (`ld.so`) and audit modules (`LD_AUDIT`) on RISC-V.
- **Risks:**
  - Struct layout/field order is ABI-sensitive; changes can break audit modules.
  - FP register typing as `double` assumes audit ABI representation expectations.
- **Study notes:** Key file for instrumentation/profiling/security tooling that hooks dynamic symbol resolution.

### `sources/base-system/glibc/sysdeps/riscv/bits/setjmp.h`
- **Purpose:** Defines machine-dependent `__jmp_buf` payload for `setjmp`/`longjmp` on RISC-V.
- **Important symbols/config:**
  - `__jmp_buf_internal_tag` fields:
    - `__pc` (program counter),
    - `__regs[12]` (callee-saved GPRs),
    - `__sp` (stack pointer),
    - optional `__fpregs[12]` for `__riscv_float_abi_double`.
  - Compile-time rejection for unsupported FP ABI (`#error unsupported FLEN`) when not soft-float and not double-float ABI.
- **Dependencies:**
  - Controlled by compiler predefined macros: `__riscv_float_abi_double`, `__riscv_float_abi_soft`.
  - Consumed by higher-level `<setjmp.h>` logic.
- **Integration role:** Captures/restores architectural execution context across nonlocal jumps.
- **Risks:**
  - ABI-specific layout must match assembly implementations of setjmp/longjmp.
  - Limited FLEN handling indicates unsupported configurations fail at build time.
- **Study notes:** Good anchor for understanding calling convention preservation set on RISC-V in libc control-flow primitives.

### `sources/base-system/glibc/sysdeps/riscv/bits/wordsize.h`
- **Purpose:** Derives word size/ABI properties for RISC-V builds.
- **Important symbols/config:**
  - Validates `__riscv_xlen == (__SIZEOF_POINTER__ * 8)`, then sets `__WORDSIZE`.
  - `#error unsupported ABI` on mismatch.
  - Defines `__WORDSIZE_TIME64_COMPAT32 1`.
  - For 32-bit: `__WORDSIZE32_SIZE_ULONG 0`, `__WORDSIZE32_PTRDIFF_LONG 0`.
- **Dependencies:**
  - Compiler macros `__riscv_xlen`, `__SIZEOF_POINTER__`.
  - Consumed by glibc type/ABI selection logic.
- **Integration role:** Central compile-time gate ensuring libc type model matches target ABI (ILP32/LP64 expectations).
- **Risks:**
  - Toolchain macro inconsistencies trigger hard build failure.
  - Time64 compatibility macro impacts time-related ABI behavior in 32-bit contexts.
- **Study notes:** This file is a low-level ABI sanity check; failures here usually indicate misconfigured target tuple/toolchain flags.

