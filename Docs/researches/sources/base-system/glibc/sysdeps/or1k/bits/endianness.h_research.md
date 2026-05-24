# Research: sources/base-system/glibc/sysdeps/or1k/bits/endianness.h

Source group: `group-002843-c8ce1b835b7a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/or1k/bits/endianness.h`

- **Purpose**: OR1K architecture-specific endianness definition used by glibc’s `<endian.h>` path.
- **Important symbols/config**:
  - Include guard `_BITS_ENDIANNESS_H`.
  - Compile-time include contract: errors unless `_BITS_ENDIAN_H` is already set.
  - `#define __BYTE_ORDER __BIG_ENDIAN` (OpenRISC treated as big-endian here).
- **Dependencies**:
  - Relies on upstream endian macro definitions (`__BIG_ENDIAN`) from glibc headers.
- **Integration role**:
  - Feeds byte-order constants into libc/userspace code that branches on endianness.
- **Risks**:
  - Hard-coded big-endian assumption could be wrong for a little-endian OR1K variant/toolchain configuration.
  - Direct inclusion forbidden; misuse will trigger preprocessor error.
- **Study notes**:
  - Verify whether the target OR1K ABI in this tree is exclusively big-endian.
  - Cross-check with OR1K ABI/toolchain docs and any `__or1k__` endian predefined macros.

---

### `sources/base-system/glibc/sysdeps/or1k/bits/fenv.h`

- **Purpose**: OR1K floating-point environment ABI contract for `<fenv.h>` (exceptions, rounding, env types).
- **Important symbols/config**:
  - Include contract: must come via `<fenv.h>`.
  - Split by `__or1k_hard_float__`:
    - **Hard-float**: defines exception bits in FPCSR (`FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`, `FE_INVALID`, `FE_DIVBYZERO`), `FE_ALL_EXCEPT`, and four rounding modes (`FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`) encoded in Rmode field.
    - **Soft-float**: only `FE_TONEAREST`, `FE_ALL_EXCEPT` is `0`, `__FE_UNDEFINED = -1`.
  - Types: `fexcept_t`, `fenv_t` as `unsigned int`.
  - Defaults: `FE_DFL_ENV ((const fenv_t *) -1l)`.
  - C23 IEC extension gate: `__GLIBC_USE (IEC_60559_BFP_EXT_C23)` adds `femode_t` and `FE_DFL_MODE`.
- **Dependencies**:
  - Depends on compiler float-mode macro `__or1k_hard_float__`.
  - Depends on glibc feature macro machinery for `__GLIBC_USE(...)`.
- **Integration role**:
  - Backing definitions for `feclearexcept`, `fegetround`, `fesetenv`, etc., matching OR1K FPU/soft-float capabilities.
- **Risks**:
  - Hard/soft float mismatch between libc and compiled objects can break fenv semantics.
  - Bit encodings must match real FPCSR layout; any divergence causes silent wrong exception/rounding behavior.
  - Pointer sentinel defaults (`-1L`) are ABI conventions; misuse outside API contract is unsafe.
- **Study notes**:
  - Confirm FPCSR bit positions against OR1K ISA manual.
  - Inspect OR1K `fenv` implementation files to ensure operations mask only supported bits.

---

### `sources/base-system/glibc/sysdeps/or1k/bits/link.h`

- **Purpose**: OR1K-specific interface for runtime linker auditing hooks (PLT enter/exit).
- **Important symbols/config**:
  - Include contract: only through `<link.h>`.
  - `La_or1k_regs`: captures PLT-call register state (args in `r3-r8`, plus `r1` stack pointer, `r9` link register).
  - `La_or1k_retval`: two 32-bit return registers.
  - Audit hook prototypes:
    - `la_or1k_gnu_pltenter(...) -> Elf32_Addr`
    - `la_or1k_gnu_pltexit(...) -> unsigned int`
- **Dependencies**:
  - Uses ELF32 types (`Elf32_Sym`, `Elf32_Addr`) and integer types (`uint32_t`, `uintptr_t`).
  - Bound to glibc rtld-audit (`LD_AUDIT`) conventions.
- **Integration role**:
  - Enables audit modules to inspect/redirect symbol calls and observe return values on OR1K.
- **Risks**:
  - Register mapping must exactly match OR1K calling convention; wrong mapping corrupts audit behavior.
  - 32-bit-only assumptions (Elf32 and register widths) limit portability to alternate ABI variants.
- **Study notes**:
  - Review generic rtld-audit docs plus OR1K ABI call/return register usage.
  - Check corresponding dynamic loader code that fills/consumes these structs.

---

### `sources/base-system/glibc/sysdeps/or1k/bits/setjmp.h`

- **Purpose**: Defines OR1K machine-dependent `__jmp_buf` storage layout for setjmp/longjmp.
- **Important symbols/config**:
  - Guard `_OR1K_BITS_SETJMP_H`.
  - Include contract: only via `<setjmp.h>` or `<pthread.h>`.
  - Non-assembly path defines `typedef long int __jmp_buf[13];`.
- **Dependencies**:
  - Depends on OR1K ABI assumptions about which CPU state elements must be preserved across non-local jumps.
- **Integration role**:
  - Core low-level ABI piece used by `setjmp`, `sigsetjmp`, threading/cancellation internals relying on jump buffers.
- **Risks**:
  - `13` slots and `long int` width are ABI-coupled; any mismatch with assembly save/restore code breaks control flow.
  - LP32 vs other data model differences could affect expected buffer size/layout.
- **Study notes**:
  - Pair this header with OR1K `setjmp/longjmp` assembly to map each slot to saved registers.
  - Verify whether signal-mask variants add wrapping structs elsewhere rather than changing this base buffer.

