# Research: sources/base-system/glibc/sysdeps/s390/bits/endianness.h

Source group: `group-003005-c3a452b25552`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/s390/bits/endianness.h`
- **Purpose**: s390-specific endianness binding for glibc internals; sets architecture byte order used by `<endian.h>`.
- **Important symbols/configuration**:
  - Include guard `_BITS_ENDIANNESS_H`.
  - Direct-include gate: requires `_BITS_ENDIAN_H` or emits `#error`.
  - `#define __BYTE_ORDER __BIG_ENDIAN` hard-codes s390 as big-endian in this variant.
- **Dependencies**:
  - Consumed through `<endian.h>` / `<bits/endian.h>` include flow.
  - Relies on predefined `__BIG_ENDIAN` macro from broader endian headers.
- **Integration role**:
  - Feeds compile-time byte-order decisions for libc and user code using endian macros.
  - Affects serialization, protocol parsing, and low-level data layout assumptions on s390.
- **Risks**:
  - Any mismatch with actual target ABI/endian mode would cause silent data corruption patterns.
  - Internal-header include guard prevents unsupported direct use, but bypassing include discipline can break builds.
- **Study notes**:
  - Check whether the tree has separate handling for any little-endian s390 variants; this file itself is strictly big-endian.

### `sources/base-system/glibc/sysdeps/s390/bits/link.h`
- **Purpose**: s390(64)-specific ABI definitions for runtime linker auditing PLT hooks (`la_*_pltenter/pltexit`) exposed via `<link.h>`.
- **Important symbols/configuration**:
  - Direct include forbidden unless `_LINK_H` is set.
  - Optional vector-register support behind `HAVE_S390_VX_ASM_SUPPORT`.
  - Types:
    - `La_s390_vr[16]` (vector register payload).
    - `La_s390_64_regs` captures argument/int/fp (and optional vector) registers at PLT entry.
    - `La_s390_64_retval` captures return registers for PLT exit handling.
  - Hook prototypes:
    - `la_s390_64_gnu_pltenter(...) -> Elf64_Addr`
    - `la_s390_64_gnu_pltexit(...) -> unsigned int`
- **Dependencies**:
  - `<link.h>` ecosystem and GNU audit interface (`LD_AUDIT` flow).
  - ELF types (`Elf64_Sym`, `Elf64_Addr`) and fixed-width types (`uint64_t`, `uintptr_t`).
  - Build-time feature macro `HAVE_S390_VX_ASM_SUPPORT`.
- **Integration role**:
  - Defines exact register snapshot/return ABI contract between dynamic loader and audit modules on s390-64.
  - Enables tooling/profiling/security interposition at PLT call boundaries.
- **Risks**:
  - Struct layout/ABI drift is high risk; any field/order/type mismatch can corrupt call state.
  - Conditional vector fields mean audit modules must be compiled with compatible feature configuration.
  - Architecture-specific assumptions make cross-arch reuse unsafe.
- **Study notes**:
  - Pair with generic glibc audit docs and s390 loader implementation to confirm when `__flags`, `__framesizep`, and vector regs are honored.

### `sources/base-system/glibc/sysdeps/s390/bits/setjmp.h`
- **Purpose**: s390 machine-dependent definition of `__jmp_buf` backing `setjmp`/`longjmp`.
- **Important symbols/configuration**:
  - Include guard `__S390_SETJMP_H__`.
  - Direct-include gate: only valid via `<setjmp.h>` or pthread context (`_SETJMP_H` / `_PTHREAD_H`).
  - Includes `<bits/wordsize.h>` for ABI width context.
  - In non-assembly mode (`!_ASM`):
    - `struct __s390_jmp_buf` with:
      - `__gregs[10]` for saved GPRs 6–15.
      - `__fpregs[8]` for floating-point register state.
    - `typedef ... __jmp_buf[1]`.
- **Dependencies**:
  - Consumed by glibc `setjmp`/`longjmp` implementation and pthread cancellation/control-flow machinery.
  - Depends on C `long` sizing per s390 word size.
- **Integration role**:
  - Encodes minimal preserved execution context needed to restore control flow safely on s390.
  - Shared contract between assembly/C runtime pieces implementing jump save/restore.
- **Risks**:
  - Any inconsistency with actual save/restore assembly routines breaks non-local jumps catastrophically.
  - `long`-based layout is ABI-sensitive; mixing objects built for different ABIs/word sizes is unsafe.
- **Study notes**:
  - Verify corresponding assembly files to map exact FP register semantics and whether signal-mask variants (`sigsetjmp`) extend state elsewhere.

