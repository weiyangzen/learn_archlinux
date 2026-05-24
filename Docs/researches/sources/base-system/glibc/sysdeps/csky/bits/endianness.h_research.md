# Research: sources/base-system/glibc/sysdeps/csky/bits/endianness.h

Source group: `group-002678-bee97a3ccb64`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/csky/bits/endianness.h`
- **Purpose:** Defines C-SKY byte order for glibc internals via `<endian.h>`.
- **Important symbols/configuration:** `_BITS_ENDIANNESS_H` guard, include-path enforcement via `_BITS_ENDIAN_H`, `__BYTE_ORDER`, `__LITTLE_ENDIAN`, `__CSKYBE__`.
- **Dependencies:** Assumes endian constants/macros are provided by the surrounding `<endian.h>`/glibc headers.
- **Integration role:** Architecture override used by generic libc code that branches on `__BYTE_ORDER`.
- **Risks:** Hard compile error for `__CSKYBE__`; any attempt to build big-endian C-SKY with this port fails by design.
- **Study notes:** This file encodes a platform constraint (little-endian-only) rather than runtime detection.

### `sources/base-system/glibc/sysdeps/csky/bits/fenv.h`
- **Purpose:** C-SKY floating-point environment ABI surface for `<fenv.h>`.
- **Important symbols/configuration:**  
  - Hard-float path (`__csky_hard_float__`): exception flags `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`, `FE_ALL_EXCEPT`; rounding modes `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`, mask `__FE_ROUND_MASK`.  
  - Soft-float path: only `FE_TONEAREST`, `FE_ALL_EXCEPT` is `0`, `__FE_UNDEFINED=-1`.  
  - Types: `fexcept_t`, `fenv_t { __fpcr, __fpsr }`, optional `femode_t` for C23 IEC 60559 extension.  
  - Env/mode constants: `FE_DFL_ENV`, `FE_NOMASK_ENV` (GNU + hard-float), `FE_DFL_MODE`.
- **Dependencies:** Feature/test macros `_FENV_H`, `__USE_GNU`, `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`, and compiler target macro `__csky_hard_float__`.
- **Integration role:** Bridges libc fenv APIs (`feclearexcept`, `fesetround`, etc.) to C-SKY FPU register layout and soft-float limitations.
- **Risks:** Behavior differs sharply between hard/soft float builds; code assuming exceptions or non-nearest rounding may silently become unsupported in soft-float.
- **Study notes:** Numeric encodings mirror FPU control-word bit positions, so ABI compatibility depends on those bit assignments staying stable.

### `sources/base-system/glibc/sysdeps/csky/bits/link.h`
- **Purpose:** C-SKY-specific dynamic linker auditing ABI declarations for `<link.h>`.
- **Important symbols/configuration:** `La_csky_regs`, `La_csky_retval`, and audit hooks `la_csky_gnu_pltenter` / `la_csky_gnu_pltexit`.
- **Dependencies:** Requires `_LINK_H`; uses `uint32_t`, `Elf32_Sym`, `Elf32_Addr`, `uintptr_t`, `__BEGIN_DECLS`/`__END_DECLS`.
- **Integration role:** Enables `LD_AUDIT`-style PLT interception with architecture-specific register/return-value marshalling.
- **Risks:** ABI is 32-bit ELF/C-SKY specific; wrong struct layout or callback signature breaks audit modules at runtime.
- **Study notes:** Presence of up to 4 integer return regs and explicit stack/link registers documents calling-convention assumptions used by the runtime linker.

### `sources/base-system/glibc/sysdeps/csky/bits/setjmp.h`
- **Purpose:** Defines machine-dependent `__jmp_buf` storage for C-SKY `setjmp`/`longjmp`.
- **Important symbols/configuration:** `__jmp_buf_str` with `__sp`, `__lr`, and `__regs[32]`; comments list callee-saved sets for ABI v1 vs v2.
- **Dependencies:** Consumed by higher-level `setjmp` headers/assembly; guarded by `_CSKY_BITS_SETJMP_H`.
- **Integration role:** Captures control context that non-local jumps restore.
- **Risks:** Uses `int` slots for register storage; assumptions are tied to 32-bit register width and ABI register conventions.
- **Study notes:** Array over-provisioning (`32` words) is an explicit forward-compatibility buffer for core/ABI evolution.

### `sources/base-system/glibc/sysdeps/csky/bits/wordsize.h`
- **Purpose:** Declares C-SKY word-size model for glibc type/layout selection.
- **Important symbols/configuration:** `__WORDSIZE=32`, `__WORDSIZE_TIME64_COMPAT32=1`, `__WORDSIZE32_SIZE_ULONG=0`, `__WORDSIZE32_PTRDIFF_LONG=0`.
- **Dependencies:** Included by glibc internal type machinery; no local include guards in this snippet.
- **Integration role:** Drives libc decisions for type widths, ABI compatibility, and 32-bit `time64` transition handling.
- **Risks:** Mismatch with compiler/toolchain data model would cause widespread ABI/type inconsistencies.
- **Study notes:** `TIME64_COMPAT32` flag indicates explicit compatibility posture for 32-bit environment during 64-bit time support.

