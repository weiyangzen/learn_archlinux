# Research: sources/base-system/glibc/sysdeps/arm/bits/dl_find_object.h

Source group: `group-002663-0f4ccbfc7d93`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/arm/bits/dl_find_object.h`

**Purpose**
Defines ARM-specific constants used by glibc’s `dlfcn` object-finding/unwind metadata path.

**Important symbols / configuration**
- `DLFO_STRUCT_HAS_EH_DBASE 0`: ARM variant does not expose an EH dbase field in this interface.
- `DLFO_STRUCT_HAS_EH_COUNT 1`: EH segment count is present.
- `DLFO_EH_SEGMENT_TYPE PT_ARM_EXIDX`: Exception-handling segment type is ARM unwind index (`.ARM.exidx`).

**Dependencies**
- Guarded by `_DLFCN_H`; intended only via `<dlfcn.h>`.
- Depends on ELF program-header constant `PT_ARM_EXIDX` being available from included ELF headers upstream.

**Integration role**
Supplies architecture knobs so generic `dl_find_object` code can interpret ARM unwind metadata correctly.

**Risks**
- Wrong segment-type mapping would break backtrace/unwind behavior for DSOs.
- Direct include bypass is blocked, but internal include-order mistakes could still cause missing constants.

**Study notes**
Track where `DLFO_*` macros are consumed in glibc rtld/unwind code to understand cross-arch abstraction boundaries.

---

## `sources/base-system/glibc/sysdeps/arm/bits/endianness.h`

**Purpose**
Selects ARM byte order at compile time.

**Important symbols / configuration**
- `__BYTE_ORDER` is set to:
  - `__BIG_ENDIAN` if `__ARMEB__` is defined.
  - `__LITTLE_ENDIAN` otherwise.

**Dependencies**
- Must be included through `<endian.h>` (`_BITS_ENDIAN_H` guard).
- Relies on compiler target macro `__ARMEB__`.

**Integration role**
Provides foundational endianness macro used by libc headers and ABI-sensitive code paths.

**Risks**
- Cross-compilation misconfiguration (wrong target macros) can silently flip ABI interpretation.
- Affects serialization, protocol structs, and low-level bit/byte operations globally.

**Study notes**
Useful to compare with other arch `bits/endianness.h` files to see how glibc normalizes toolchain-provided endianness signals.

---

## `sources/base-system/glibc/sysdeps/arm/bits/fenv.h`

**Purpose**
Defines ARM floating-point environment ABI types, exception flags, and rounding-mode constants for `<fenv.h>`.

**Important symbols / configuration**
- Exception flags: `FE_INVALID`, `FE_DIVBYZERO`, `FE_OVERFLOW`, `FE_UNDERFLOW`, `FE_INEXACT`.
- `FE_EXCEPT_SHIFT 8`: maps exception bits to mask bits.
- `FE_ALL_EXCEPT`: OR of all supported exception flags.
- Rounding modes: `FE_TONEAREST`, `FE_UPWARD`, `FE_DOWNWARD`, `FE_TOWARDZERO`.
- Types: `fexcept_t` (`unsigned int`), `fenv_t` (contains `unsigned int __cw`).
- Special env pointers: `FE_DFL_ENV`, GNU-only `FE_NOMASK_ENV`.
- C23 IEC 60559 extension path: `femode_t`, `FE_DFL_MODE` under `__GLIBC_USE (IEC_60559_BFP_EXT_C23)`.

**Dependencies**
- Must be included via `<fenv.h>` (`_FENV_H` guard).
- Behavior gated by feature-test macro `__USE_GNU` and glibc feature macro for C23 IEC extensions.

**Integration role**
Acts as ABI contract between public fenv APIs and ARM FP control/status register layout.

**Risks**
- Numeric constant mismatch with hardware control bits would cause incorrect exception/rounding behavior.
- Sentinel-pointer macros (`-1`, `-2`) require strict API handling to avoid misuse as real addresses.

**Study notes**
Correlate constants with ARM VFP FPSCR bit layout and implementation in `fe*` libc functions for full correctness mapping.

---

## `sources/base-system/glibc/sysdeps/arm/bits/link.h`

**Purpose**
Declares ARM runtime linker auditing ABI structures and hooks for PLT enter/exit interception.

**Important symbols / configuration**
- `La_arm_regs`: captured argument/entry register state.
  - `lr_reg[4]`, `lr_sp`, `lr_lr`, `lr_coproc[42]`.
- `La_arm_retval`: captured/modifiable return-value register state.
  - `lrv_reg[4]`, `lrv_coproc[12]`.
- Audit hook prototypes:
  - `la_arm_gnu_pltenter(...) -> Elf32_Addr`
  - `la_arm_gnu_pltexit(...) -> unsigned int`

**Dependencies**
- Must come via `<link.h>` (`_LINK_H` guard).
- Uses `uint32_t`, `Elf32_Sym`, `Elf32_Addr`, `uintptr_t`, `__BEGIN_DECLS`/`__END_DECLS` from surrounding headers.

**Integration role**
Defines architecture-specific half of glibc’s `LD_AUDIT` interface so audit modules can inspect/alter PLT call flow on ARM.

**Risks**
- Struct layout is ABI-critical; size/ordering drift breaks audit module compatibility.
- Coprocessor register arrays encode ABI assumptions (VFP/iWMMXt); nonstandard ABI variants may be fragile.

**Study notes**
Read alongside generic `rtld-audit` docs and ARM rtld implementation to see how these structs are populated at call boundaries.

---

## `sources/base-system/glibc/sysdeps/arm/bits/setjmp.h`

**Purpose**
Defines ARM EABI machine-dependent `__jmp_buf` storage contract.

**Important symbols / configuration**
- `typedef int __jmp_buf[64] __attribute__((__aligned__(8)));`
- Comments document ABI intent:
  - 8-byte alignment required.
  - 64-word recommended buffer.
  - First 26 words cover `sp`, `lr`, callee-saved GPRs, and `d8-d15`.

**Dependencies**
- Include guards enforce usage via `<setjmp.h>` or pthread path.
- Excludes assembler (`#ifndef __ASSEMBLER__`).

**Integration role**
Provides fixed buffer shape that `setjmp`/`longjmp` assembly and C interfaces agree on.

**Risks**
- Any mismatch between save/restore assembly and declared buffer layout can corrupt control flow/state.
- Coprocessor variability is noted; portability across ARM cores depends on ABI compliance.

**Study notes**
Pair with ARM `setjmp/longjmp` implementation files to verify exactly which registers are saved in practice.

---

## `sources/base-system/glibc/sysdeps/arm/bits/wordsize.h`

**Purpose**
Declares core ARM data-model width macros for glibc internals.

**Important symbols / configuration**
- `__WORDSIZE 32`
- `__WORDSIZE_TIME64_COMPAT32 1`
- `__WORDSIZE32_SIZE_ULONG 0`
- `__WORDSIZE32_PTRDIFF_LONG 0`

**Dependencies**
- Consumed by generic glibc headers/build logic; no include guard in snippet (typical for controlled internal inclusion).

**Integration role**
Drives type-size conditionals and 32-bit/time64 compatibility behavior across libc headers and ABI decisions.

**Risks**
- Incorrect values propagate widely into struct layout, typedef selection, and syscall wrapper expectations.
- Time64 compatibility macro is especially sensitive for Y2038-related interfaces on 32-bit targets.

**Study notes**
Cross-check with ARM `bits/types*` and time-related headers to map how `__WORDSIZE_TIME64_COMPAT32` affects exposed ABI.

