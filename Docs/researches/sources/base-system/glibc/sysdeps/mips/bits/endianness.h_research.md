# Research: sources/base-system/glibc/sysdeps/mips/bits/endianness.h

Source group: `group-002820-098e3a932edc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/mips/bits/dlfcn.h`
- **Purpose:** MIPS-specific `dlopen`/`dlsym` flag definitions and GNU profiling hook glue for `<dlfcn.h>`.
- **Important symbols/configuration:** `RTLD_LAZY`, `RTLD_NOW`, `RTLD_BINDING_MASK`, `RTLD_NOLOAD`, `RTLD_DEEPBIND`, `RTLD_GLOBAL`, `RTLD_LOCAL` (`0`), `RTLD_NODELETE`; GNU-only `DL_CALL_FCT` and `_dl_mcount_wrapper_check`.
- **Dependencies:** Guarded by `_DLFCN_H`; uses `__USE_GNU`, `__BEGIN_DECLS`, `__END_DECLS`; depends on dynamic loader profiling support.
- **Integration role:** Exposes ABI-visible `RTLD_*` numeric values and the optional profiling-safe call path for function pointers resolved via `dlsym`.
- **Risks:** Numeric flag mismatch would break runtime linker behavior; `DL_CALL_FCT` misuse can affect profiling correctness; direct include is forbidden.
- **Study notes:** `RTLD_LOCAL` being zero means “default behavior” rather than a real bit; profiling macro exists to preserve call accounting when bypassing PLT.

### `sources/base-system/glibc/sysdeps/mips/bits/endianness.h`
- **Purpose:** Chooses byte order macro for MIPS target endianness.
- **Important symbols/configuration:** Sets `__BYTE_ORDER` to `__BIG_ENDIAN` when `__MIPSEB`, to `__LITTLE_ENDIAN` when `__MIPSEL`.
- **Dependencies:** Must be included via `<endian.h>` (`_BITS_ENDIAN_H` guard).
- **Integration role:** Central arch hook used by libc headers/features that branch on endianness.
- **Risks:** If toolchain defines neither/both endianness macros, byte-order logic becomes invalid.
- **Study notes:** Tiny but foundational; correctness depends on compiler predefined MIPS endianness macros.

### `sources/base-system/glibc/sysdeps/mips/bits/fenv.h`
- **Purpose:** MIPS floating-point environment definitions for `<fenv.h>`, with hard-float vs soft-float behavior split.
- **Important symbols/configuration:** Hard-float exception flags `FE_INEXACT..FE_INVALID`, `FE_ALL_EXCEPT`; rounding modes `FE_TONEAREST`, `FE_TOWARDZERO`, `FE_UPWARD`, `FE_DOWNWARD`; soft-float exposes only `FE_TONEAREST` and `FE_ALL_EXCEPT=0`; types `fexcept_t`, `fenv_t`, optional GNU `FE_NOMASK_ENV`, C23 `femode_t`/`FE_DFL_MODE`.
- **Dependencies:** `_FENV_H` include discipline; `__mips_hard_float`, `__USE_GNU`, `__GLIBC_USE(IEC_60559_BFP_EXT_C23)`.
- **Integration role:** Defines user-visible FP exception/rounding constants aligned to MIPS FPU control-word bit positions and environment object layout expected by libc fenv APIs.
- **Risks:** Hard/soft-float mismatch at build/runtime can produce incorrect FP semantics; sentinel environment pointers (`-1`, `-2`) rely on libc API conventions.
- **Study notes:** This file encodes ABI contract more than logic; the constant values are architecture-significant, not arbitrary.

### `sources/base-system/glibc/sysdeps/mips/bits/ipctypes.h`
- **Purpose:** Declares MIPS SysV IPC PID type used by IPC/msg/shm interfaces.
- **Important symbols/configuration:** `typedef __SLONG32_TYPE __ipc_pid_t;`.
- **Dependencies:** Includes `<bits/types.h>` for underlying fixed-width internal type.
- **Integration role:** Keeps IPC ABI stable by forcing a 32-bit signed long type for IPC pid fields.
- **Risks:** Changing width/sign would break kernel/userspace struct compatibility.
- **Study notes:** Small but ABI-critical typedef shim.

### `sources/base-system/glibc/sysdeps/mips/bits/link.h`
- **Purpose:** MIPS-specific auditing interface definitions for PLT enter/exit hooks (`LD_AUDIT` path via `<link.h>`).
- **Important symbols/configuration:** ABI split by `_MIPS_SIM` and `<sgidefs.h>` constants (`_ABIO32`, `_ABIN32`, else n64); register snapshot structs `La_mips_32_regs` / `La_mips_64_regs`; return structs `La_mips_32_retval` / `La_mips_64_retval`; hook prototypes `la_mips_o32_gnu_pltenter/pltexit`, `la_mips_n32_*`, `la_mips_n64_*`.
- **Dependencies:** Requires `_LINK_H`; uses ELF types (`Elf32_*`, `Elf64_*`), `uintptr_t`, and glibc decl macros.
- **Integration role:** Defines the exact ABI contract between runtime linker audit callbacks and auditor shared objects on MIPS.
- **Risks:** Struct layout or wrong ABI variant selection will corrupt register interpretation and can crash audited calls.
- **Study notes:** Key point is per-ABI function naming and argument layout; auditors must match the exact variant.

### `sources/base-system/glibc/sysdeps/mips/bits/setjmp.h`
- **Purpose:** MIPS machine-dependent `__jmp_buf` layout used by `setjmp`/`longjmp` and pthread internals.
- **Important symbols/configuration:** `__jmp_buf_internal_tag` stores PC, SP, callee-saved GPRs (`s0-s7`), FP, GP; 32-bit ABI uses pointers/ints, non-o32 uses `long long`; reserved int field; FP register save area is 8 doubles for `_ABI64`, else 6.
- **Dependencies:** Include only through `<setjmp.h>` or `<pthread.h>`; ABI branching via `_MIPS_SIM` and `_ABI64` from `<sgidefs.h>`.
- **Integration role:** Defines saved execution context binary layout consumed by arch-specific setjmp/longjmp assembly/runtime code.
- **Risks:** Any field order/size drift breaks nonlocal jumps and can cause silent corruption; cross-ABI assumptions are dangerous.
- **Study notes:** Treat as strict ABI data structure, not a normal C struct open to refactoring.

### `sources/base-system/glibc/sysdeps/mips/bits/wordsize.h`
- **Purpose:** Publishes MIPS word-size and related compatibility macros.
- **Important symbols/configuration:** `__WORDSIZE` from `_MIPS_SZPTR`; `__WORDSIZE_TIME64_COMPAT32` set to `1`; 32-bit-only `__WORDSIZE32_SIZE_ULONG` and `__WORDSIZE32_PTRDIFF_LONG` set to `0`.
- **Dependencies:** `<sgidefs.h>` for MIPS ABI size constants.
- **Integration role:** Drives conditional libc header behavior for pointer size, type model details, and time64 compatibility policy.
- **Risks:** Incorrect `__WORDSIZE` propagation impacts many type/ABI decisions globally.
- **Study notes:** This is a root configuration header; downstream headers assume these macros are authoritative for the target ABI.

