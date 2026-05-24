# Research: sources/base-system/glibc/sysdeps/m68k/bits/endianness.h

Source group: `group-002772-bdbc214a258a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/m68k/bits/endianness.h`
- **Purpose**: m68k-specific endianness definition used by glibc internals via `<endian.h>`.
- **Key symbols/config**: `__BYTE_ORDER` is set to `__BIG_ENDIAN`; include guard and direct-include trap (`_BITS_ENDIAN_H` must be set).
- **Dependencies**: Relies on higher-level header flow (`<endian.h>` providing `_BITS_ENDIAN_H` and endian constants).
- **Integration role**: Provides architecture truth for byte-order-sensitive libc code, ABI parsing, and data layout logic.
- **Risks**: Hard-coded big-endian assumption is correct for classic m68k targets here, but any variant mismatch would break serialization/protocol behavior.
- **Study notes**: This is a minimal arch override file; compare with other arch `bits/endianness.h` to see glibc’s per-arch dispatch pattern.

### `sources/base-system/glibc/sysdeps/m68k/bits/fenv.h`
- **Purpose**: Defines floating-point exception, rounding, and environment types/constants for m68k.
- **Key symbols/config**:
  - FPU-present path (`__HAVE_68881__ || __HAVE_FPU__ || __mcffpu__`): defines `FE_INEXACT`, `FE_DIVBYZERO`, `FE_UNDERFLOW`, `FE_OVERFLOW`, `FE_INVALID`, `FE_ALL_EXCEPT`, and all 4 rounding modes.
  - Soft-float path: `FE_ALL_EXCEPT` is `0`; only `FE_TONEAREST`; includes `__FE_UNDEFINED = -1`.
  - Types: `fexcept_t` (`unsigned int`), `fenv_t` structure differs by FPU capability.
  - Env pointers: `FE_DFL_ENV`, optional GNU `FE_NOMASK_ENV`, optional C23 IEC type `femode_t` and `FE_DFL_MODE`.
- **Dependencies**: Included only through `<fenv.h>`; feature macros from toolchain/arch config and glibc feature test macros (`__USE_GNU`, `__GLIBC_USE(...)`).
- **Integration role**: Bridges libc `fenv` APIs (`fe*`) to m68k hardware/soft-float capabilities and ABI-compatible storage formats.
- **Risks**:
  - Compile-time macro selection must match real hardware/ABI, or exception/rounding behavior can be wrong.
  - Different `fenv_t` layout across configurations is ABI-critical for binaries and assembly helpers.
- **Study notes**: The comments map bit choices to FPSR/FPCR fields; useful anchor when reading m68k fenv assembly implementations.

### `sources/base-system/glibc/sysdeps/m68k/bits/link.h`
- **Purpose**: m68k definitions for dynamic linker auditing PLT hooks (`la_*_gnu_pltenter/pltexit`).
- **Key symbols/config**:
  - `La_m68k_regs`: captured entry register state (`a0`, `a1`, `sp`).
  - `La_m68k_retval`: return register model (`d0`, `d1`, `a0`, `fp0`).
  - Prototypes: `la_m68k_gnu_pltenter` and `la_m68k_gnu_pltexit`.
- **Dependencies**: Must come via `<link.h>`; depends on ELF types (`Elf32_Sym`, `Elf32_Addr`), `uintptr_t`, `uint32_t`, and glibc auditing ABI.
- **Integration role**: Defines architecture contract used by `LD_AUDIT` modules and rtld for function call interception on m68k.
- **Risks**: Struct field order/size is ABI-sensitive; any mismatch breaks audit modules or corrupts call/return state.
- **Study notes**: Compare with other arch `bits/link.h` to understand how glibc maps per-arch calling conventions into a unified audit API.

### `sources/base-system/glibc/sysdeps/m68k/bits/setjmp.h`
- **Purpose**: Declares m68k machine-dependent `__jmp_buf` layout for `setjmp`/`longjmp`.
- **Key symbols/config**:
  - Saves `D1-D7` (`__dregs[7]`), address registers plus frame/stack pointers (`__aregs[6]`, `__fp`, `__sp`).
  - Optional FP register save area: 8 regs in 96-bit format for 68881/FPU, 64-bit for `__mcffpu__`.
  - Type exposed as `typedef ... __jmp_buf[1];`.
- **Dependencies**: Intended only via `<setjmp.h>` or pthread path (`_SETJMP_H` / `_PTHREAD_H` include checks); relies on compile-time FPU macros.
- **Integration role**: Core ABI state snapshot format consumed by assembly/runtime implementations of non-local jumps and unwinding-adjacent logic.
- **Risks**:
  - Layout changes are ABI breaks.
  - Incorrect FPU variant selection can lose FP state across `longjmp`.
- **Study notes**: Comments document which registers are intentionally omitted (e.g., `D0`), reflecting calling-convention assumptions.

### `sources/base-system/glibc/sysdeps/m68k/bits/wordsize.h`
- **Purpose**: Declares baseline m68k data-model width and related compatibility macros.
- **Key symbols/config**:
  - `__WORDSIZE 32`
  - `__WORDSIZE_TIME64_COMPAT32 1`
  - `__WORDSIZE32_SIZE_ULONG 0`
  - `__WORDSIZE32_PTRDIFF_LONG 0`
- **Dependencies**: Consumed by glibc headers that specialize type definitions/ABI behavior by word size.
- **Integration role**: Central arch config for type sizing, time64 transition compatibility behavior, and conditional header logic.
- **Risks**: Any inconsistency here propagates broadly into libc/public type ABI and can cause binary incompatibilities.
- **Study notes**: This is a policy/config header; to understand effects, trace uses of these macros in generic `bits/` and type-definition headers.

