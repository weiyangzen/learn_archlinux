# Research: sources/base-system/glibc/sysdeps/alpha/bits/endianness.h

Source group: `group-002640-83ad163aa904`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/alpha/bits/endianness.h`

- **Purpose:** Declares Alpha target byte order for glibc internals via `__BYTE_ORDER`.
- **Important symbols/configuration:**  
  - Include guard `_BITS_ENDIANNESS_H`.  
  - Enforced include path: errors unless `_BITS_ENDIAN_H` is already defined (must come via `<endian.h>`).  
  - `#define __BYTE_ORDER __LITTLE_ENDIAN`.
- **Dependencies:** Relies on endian macro definitions from the broader endian header stack (`<endian.h>` / `<bits/endian.h>`).
- **Integration role:** Architecture override in `sysdeps/alpha` so generic libc code sees Alpha as little-endian at compile time.
- **Risks:** Direct inclusion breaks by design; wrong include sequencing would fail compilation. Any mismatch here would cause wide ABI/data-layout bugs, so this file is intentionally minimal and fixed.
- **Study notes:** Confirms Alpha support path in this tree assumes little-endian variant only.

## `sources/base-system/glibc/sysdeps/alpha/bits/link.h`

- **Purpose:** Defines Alpha-specific PLT audit ABI types and hook prototypes used by runtime linker auditing (`LD_AUDIT` path).
- **Important symbols/configuration:**  
  - Must be included via `<link.h>` (`_LINK_H` check).  
  - `La_alpha_regs`: captured integer/FP register state at PLT entry (`lr_r26`, `lr_sp`, `lr_r16`…`lr_r21`, `lr_f16`…`lr_f21`).  
  - `La_alpha_retval`: return register payload (`lrv_r0`, `lrv_r1`, `lrv_f0`, `lrv_f1`).  
  - Hook prototypes: `la_alpha_gnu_pltenter(...)` and `la_alpha_gnu_pltexit(...)`.
- **Dependencies:** Uses `uint64_t`, `uintptr_t`, `Elf64_Sym`, `Elf64_Addr`, `__BEGIN_DECLS`/`__END_DECLS` from standard glibc/public ELF and C headers included through `<link.h>`.
- **Integration role:** Contract between dynamic loader and audit modules on Alpha; enables symbol-call interception and optional call redirection/inspection.
- **Risks:** ABI-fragile: field order/types and function signatures must exactly match loader expectations; third-party audit modules can break if compiled against mismatched definitions.
- **Study notes:** Good entry point for understanding per-architecture audit ABI differences vs generic `link.h`.

## `sources/base-system/glibc/sysdeps/alpha/bits/mathdef.h`

- **Purpose:** Supplies Alpha-specific compatibility handling for complex math symbol naming under old GCC ABIs.
- **Important symbols/configuration:**  
  - Must come via `<complex.h>` (`_COMPLEX_H` check).  
  - Conditional block gates on `defined(__GNUC__) && !__GNUC_PREREQ(3,4)`.  
  - Temporarily redefines `_Mdouble_`, `__MATHCALL`, `__MATHDECL`, `__MATHDECL_1` to emit aliased `_Complex float` declarations with `__asm__(#alias)` names like `__c1_<func>f`.  
  - Includes `<bits/cmathcalls.h>` under remapped macros, then undefines overrides.
- **Dependencies:** Tied to glibc math declaration macro framework and GCC version feature macros.
- **Integration role:** Preserves binary compatibility across historical compiler ABI change for complex float functions on Alpha.
- **Risks:** Legacy-only path is easy to overlook; macro-heavy aliasing is brittle and hard to reason about if touched.
- **Study notes:** This is a targeted compatibility shim, not general math behavior logic.

## `sources/base-system/glibc/sysdeps/alpha/bits/setjmp.h`

- **Purpose:** Defines Alpha machine representation of `__jmp_buf` used by `setjmp`/`longjmp`.
- **Important symbols/configuration:**  
  - Include guard `_BITS_SETJMP_H`; direct inclusion blocked unless via `<setjmp.h>` or `<pthread.h>`.  
  - `typedef long int __jmp_buf[17];` (C mode only, not `__ASSEMBLY__`).  
  - Extensive register convention comments document exactly which integer and FP registers are saved/restored expectations.
- **Dependencies:** Consumed by libc setjmp implementation and pthread cancellation/context machinery through public headers.
- **Integration role:** Core control-flow state ABI for nonlocal jumps on Alpha; shape chosen to simplify assembler implementation.
- **Risks:** Any size/layout/register-set mismatch would corrupt execution state. Comments indicate historical representation change (struct → array), so user code must treat it opaque.
- **Study notes:** Register mapping comments are high-value for debugging unwinding/jump corruption and for auditing assembly routines.

