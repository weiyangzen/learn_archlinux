# Research: sources/base-system/glibc/sysdeps/arc/bits/endianness.h

Source group: `group-002646-7270f421e133`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arc/bits/endianness.h`
- **Purpose:** ARC-specific endianness definition used by glibc’s `<endian.h>` plumbing.
- **Important symbols/config:** `_BITS_ENDIANNESS_H` guard; compile-time include policing via `_BITS_ENDIAN_H`; `__BYTE_ORDER` forced to `__LITTLE_ENDIAN`.
- **Dependencies:** Relies on upstream `<bits/endian.h>` include flow and endian constants defined there.
- **Integration role:** Architecture override in `sysdeps/arc` so generic libc code sees ARC byte order consistently.
- **Risks:** Hard-codes little-endian support only; any big-endian ARC variant is unsupported at this layer.
- **Study notes:** Confirm ARC port policy and whether any bi-endian roadmap exists before assuming portability.

### `sources/base-system/glibc/sysdeps/arc/bits/fenv.h`
- **Purpose:** Defines ARC floating-point exception flags, rounding modes, and environment types for `<fenv.h>`.
- **Important symbols/config:** `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`, `FE_ALL_EXCEPT`; rounding macros `FE_TOWARDZERO`, `FE_TONEAREST`, `FE_UPWARD`, `FE_DOWNWARD`; types `fexcept_t`, `fenv_t`; sentinels `FE_DFL_ENV` and (C23 path) `FE_DFL_MODE`; feature gate `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`.
- **Dependencies:** Included only through `<fenv.h>`; behavior depends on glibc feature-test machinery and ARC FP control/status register semantics (`__fpcr`, `__fpsr`).
- **Integration role:** ABI contract between libc fenv APIs and ARC hardware/low-level runtime.
- **Risks:** Bit encodings must stay aligned with implementation code and hardware definitions; sentinel pointer constants (`-1`) require strict API handling; C23 mode support is conditional and can vary by build config.
- **Study notes:** Cross-check with ARC `feset*`/`feget*` implementation files and any assembly helpers to verify register/bit mapping.

### `sources/base-system/glibc/sysdeps/arc/bits/link.h`
- **Purpose:** ARC machine-specific interface for rtld auditing hooks (`la_*_pltenter/pltexit`) used with `<link.h>`.
- **Important symbols/config:** `La_arc_regs` (`lr_reg[8]` for `r0..r7` args); `La_arc_retval` (`lrv_reg[2]` for 64-bit return on ARCv2); declarations for `la_arc_gnu_pltenter` and `la_arc_gnu_pltexit`.
- **Dependencies:** Requires `<link.h>` include path (`_LINK_H` check), ELF type macros (`ElfW`), and audit ABI expected by dynamic linker.
- **Integration role:** Defines how ARC register state is passed to audit modules during PLT call interception.
- **Risks:** ABI fragility: wrong register count/order or retval layout breaks auditing correctness; comments imply ARCv2 specifics that may not fit all ARC variants.
- **Study notes:** Compare with generic rtld-audit docs and ARC dynamic linker implementation to validate calling convention assumptions.

### `sources/base-system/glibc/sysdeps/arc/bits/setjmp.h`
- **Purpose:** ARC-specific storage type for `setjmp`/`longjmp` context.
- **Important symbols/config:** `_ARC_BITS_SETJMP_H` guard; `typedef long int __jmp_buf[32];`; comment documents saved state (`r13-r25`, `fp`, `sp`, `blink`).
- **Dependencies:** Consumed by higher-level `<setjmp.h>` and architecture-specific setjmp/longjmp implementation code.
- **Integration role:** Fixed-size ABI buffer that must match assembly/runtime save-restore logic.
- **Risks:** Any mismatch between declared buffer layout/size and actual save set causes undefined control-flow restoration; `long int` size assumptions are architecture/ABI sensitive.
- **Study notes:** Verify against ARC setjmp assembly source and unwinding expectations (signal and thread interactions if relevant).

