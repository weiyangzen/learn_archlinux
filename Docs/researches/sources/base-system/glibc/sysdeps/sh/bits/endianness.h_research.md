# Research: sources/base-system/glibc/sysdeps/sh/bits/endianness.h

Source group: `group-003016-1a2dc2cbd3dd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sh/bits/endianness.h`
- **Purpose:** SH (SuperH) arch-specific byte-order selection for glibc internals.
- **Important symbols/config:** Defines `__BYTE_ORDER` as `__LITTLE_ENDIAN` if `__LITTLE_ENDIAN__` is set, otherwise `__BIG_ENDIAN`.
- **Dependencies:** Must be included through `<endian.h>` (`_BITS_ENDIAN_H` gate). Depends on endianness macros being defined upstream.
- **Integration role:** Supplies architecture-correct endian constant used by libc headers and ABI-sensitive code paths.
- **Risks:** If toolchain/target macros are wrong, byte-order-dependent behavior breaks silently across serialization, networking, and struct layout assumptions.
- **Study notes:** SH is bi-endian; this file is a thin policy switch, not a runtime detector.

### `sources/base-system/glibc/sysdeps/sh/bits/fenv.h`
- **Purpose:** SH-specific floating-point environment definitions backing `<fenv.h>`.
- **Important symbols/config:** Exception flags `FE_INEXACT`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_DIVBYZERO`, `FE_INVALID`, plus `FE_ALL_EXCEPT`; rounding modes only `FE_TONEAREST` and `FE_TOWARDZERO`; types `fexcept_t`, `fenv_t`, optional `femode_t`; defaults `FE_DFL_ENV` and `FE_DFL_MODE`.
- **Dependencies:** Include guard enforces `<fenv.h>` inclusion. `FE_DFL_MODE` is gated by `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`.
- **Integration role:** Defines ABI-visible constants/layout (`fenv_t` with `__fpscr`) used by `fe*` APIs and libc math/runtime state management.
- **Risks:** Only 2 rounding modes are exposed (not all C standard modes), so portable code assuming all modes may fail or degrade. `fenv_t` layout is arch-coupled to FPU control format.
- **Study notes:** Values intentionally mirror FPSCR bit positions; this simplifies low-level save/restore and exception masking logic.

### `sources/base-system/glibc/sysdeps/sh/bits/link.h`
- **Purpose:** SH ABI hooks for runtime linker auditing (`LD_AUDIT`) PLT enter/exit paths.
- **Important symbols/config:** `La_sh_regs` (captured argument/register state), `La_sh_retval` (return register state), and audit callbacks `la_sh_gnu_pltenter` / `la_sh_gnu_pltexit`.
- **Dependencies:** Must come via `<link.h>` (`_LINK_H` gate). Relies on ELF32 types (`Elf32_Sym`, `Elf32_Addr`), `uint32_t`, `uintptr_t`, and glibc decl macros.
- **Integration role:** Contract between dynamic loader and audit modules for SH function call interception/tracing/policy.
- **Risks:** Struct field order/type is ABI-critical; any mismatch corrupts argument/return interpretation. SH-specific register mapping limits portability of audit modules.
- **Study notes:** Presence of only `Elf32_*` types aligns with SH 32-bit userland ABI expectations.

### `sources/base-system/glibc/sysdeps/sh/bits/setjmp.h`
- **Purpose:** SH machine-dependent storage format for `jmp_buf`.
- **Important symbols/config:** `__jmp_buf_internal_tag` with saved callee-saved GPRs `r8-r15`, `__pc`, `__gbr`, `__fpscr`, and FP regs `fr12-fr15`; exposed as `__jmp_buf[1]`.
- **Dependencies:** Usable only via `<setjmp.h>` or pthread paths (`_SETJMP_H`/`_PTHREAD_H` checks). Excluded for assembly (`#ifndef _ASM`).
- **Integration role:** Defines exact non-local jump context used by `setjmp`/`longjmp` and related pthread cancellation/unwind-adjacent mechanisms.
- **Risks:** Incomplete state capture would break correctness across longjmp (especially FP/global base state). Layout changes are ABI-sensitive.
- **Study notes:** Register selection reflects SH calling convention: only callee-saved state is persisted.

### `sources/base-system/glibc/sysdeps/sh/bits/wordsize.h`
- **Purpose:** Declares SH libc word-size model and related ABI toggles.
- **Important symbols/config:** `__WORDSIZE 32`, `__WORDSIZE_TIME64_COMPAT32 1`, `__WORDSIZE32_SIZE_ULONG 0`, `__WORDSIZE32_PTRDIFF_LONG 0`.
- **Dependencies:** Consumed by generic glibc headers to choose type widths/compat behavior.
- **Integration role:** Central compile-time knob set for type model decisions (notably 32-bit environment with time64 compatibility handling).
- **Risks:** Incorrect constants would cascade into wrong typedefs, ABI mismatch, and potential Y2038/time ABI issues.
- **Study notes:** Confirms SH target here is a 32-bit libc ABI with explicit time64-compat signaling.

