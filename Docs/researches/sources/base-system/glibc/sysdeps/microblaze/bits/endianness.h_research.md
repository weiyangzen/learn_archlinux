# Research: sources/base-system/glibc/sysdeps/microblaze/bits/endianness.h

Source group: `group-002816-ea49ba1c36e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/microblaze/bits/endianness.h`
- **Purpose:** Defines MicroBlaze byte order for glibc internals, routed through `<endian.h>` include flow.
- **Important symbols/configuration:** `_BIG_ENDIAN` selects `__BYTE_ORDER` as `__BIG_ENDIAN`; otherwise `__LITTLE_ENDIAN`.
- **Dependencies:** Requires `_BITS_ENDIAN_H` (set by `<endian.h>`); relies on endian macros defined in the broader glibc headers.
- **Integration role:** Architecture override point so generic libc code sees correct compile-time endianness on MicroBlaze builds.
- **Risks:** Endianness correctness is entirely gated by `_BIG_ENDIAN` toolchain/build definition; misconfigured ABI flags would silently miscompile data layout code.
- **Study notes:** This is policy glue, not runtime logic; verify where `_BIG_ENDIAN` is emitted in the MicroBlaze compiler/ABI config.

### `sources/base-system/glibc/sysdeps/microblaze/bits/fenv.h`
- **Purpose:** MicroBlaze floating-point environment contract for `<fenv.h>`.
- **Important symbols/configuration:** `FE_TONEAREST` only rounding mode; `FE_ALL_EXCEPT` is `0`; `fexcept_t` and `fenv_t` are `unsigned int`; `FE_DFL_ENV` sentinel pointer; optional C23 `femode_t`/`FE_DFL_MODE` under `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`.
- **Dependencies:** Included via `<fenv.h>`; behavior conditioned by glibc feature-test machinery (`__GLIBC_USE(...)`).
- **Integration role:** Signals to libc/libm and user code that MicroBlaze (including soft-float path) exposes minimal fenv functionality.
- **Risks:** Software expecting exception flags or alternate rounding modes may compile but not get meaningful behavior; portability traps for numerics code written for richer FPUs.
- **Study notes:** Confirm corresponding `fenv` function implementations return values consistent with “no exceptions / nearest only” model.

### `sources/base-system/glibc/sysdeps/microblaze/bits/link.h`
- **Purpose:** Defines MicroBlaze ABI structures and audit-hook prototypes for PLT enter/exit auditing (`la_*` interface).
- **Important symbols/configuration:** `La_microblaze_regs` (`r0`, `r1`, `sp` snapshot), `La_microblaze_retval` (`r3` return), `la_microblaze_gnu_pltenter`, `la_microblaze_gnu_pltexit`.
- **Dependencies:** Must come through `<link.h>`; uses ELF32 types (`Elf32_Addr`, `Elf32_Sym`) and `uintptr_t`; tied to glibc dynamic linker auditing API.
- **Integration role:** Enables `LD_AUDIT`-style instrumentation on MicroBlaze with arch-specific register/return conventions.
- **Risks:** ABI mismatch between declared register set and actual calling convention would break auditing or corrupt calls; 32-bit ELF assumption is explicit.
- **Study notes:** Cross-check with MicroBlaze psABI and glibc rtld audit implementation to verify why only these registers are exposed.

### `sources/base-system/glibc/sysdeps/microblaze/bits/setjmp.h`
- **Purpose:** Defines machine-specific `__jmp_buf` layout used by `setjmp`/`longjmp` and pthread-related paths.
- **Important symbols/configuration:** `__jmp_buf_internal_tag` with `__sp` plus `__gregs[20]`; comment documents saved register intent (`r1, r2, r13-r31`) and exclusions (`r14, r16, r17, r18`).
- **Dependencies:** Guarded to only be included from `<setjmp.h>` or `<pthread.h>`.
- **Integration role:** Core non-local jump context format for MicroBlaze; must match assembly/C implementations of save/restore routines.
- **Risks:** Any divergence from real register-save code is high impact (stack corruption, wrong resume state); comments indicate architectural nuance that can drift.
- **Study notes:** Verify exact register mapping order in corresponding `setjmp/longjmp` assembly sources; this header alone does not encode per-index register names.

### `sources/base-system/glibc/sysdeps/microblaze/bits/wordsize.h`
- **Purpose:** Declares fundamental data model properties for MicroBlaze glibc build.
- **Important symbols/configuration:** `__WORDSIZE 32`, `__WORDSIZE_TIME64_COMPAT32 1`, `__WORDSIZE32_SIZE_ULONG 0`, `__WORDSIZE32_PTRDIFF_LONG 0`.
- **Dependencies:** Consumed by many internal headers to pick type sizes/ABI behavior.
- **Integration role:** Establishes ILP32 baseline and time64 compatibility signaling for 32-bit architecture support.
- **Risks:** Incorrect wordsize/time64 compatibility flags would cause ABI/type-size mismatches across libc and applications.
- **Study notes:** Follow where `__WORDSIZE_TIME64_COMPAT32` is used to understand Y2038 transition behavior on MicroBlaze.

