# Research: sources/base-system/glibc/sysdeps/sparc/bits/endianness.h

Source group: `group-003026-753cc1fa44e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/sparc/bits/endianness.h`

- **Purpose**: SPARC-specific internal definition of `__BYTE_ORDER` for glibc’s endian machinery.
- **Important symbols/config**:
  - Include guard `_BITS_ENDIANNESS_H`.
  - Hard include-policy check: errors unless included via `<endian.h>` (`_BITS_ENDIAN_H` must be set).
  - `__BYTE_ORDER` is set from compile-time `__LITTLE_ENDIAN__`; defaults to `__BIG_ENDIAN`.
- **Dependencies**:
  - Relies on endian macros (`__LITTLE_ENDIAN`, `__BIG_ENDIAN`) coming from glibc endian headers.
  - Compiler target mode determines `__LITTLE_ENDIAN__`.
- **Integration role**:
  - Feeds architecture byte-order into libc headers and code paths that depend on endian constants.
  - Encodes SPARC nuance: normally big-endian, but supports little-endian mode on v9 toolchains.
- **Risks**:
  - Misconfigured toolchain/target flags could yield wrong `__BYTE_ORDER`, causing ABI/data-layout bugs.
  - Direct inclusion bypass risk is mitigated by preprocessor error.
- **Study notes**:
  - This is policy glue, not runtime logic.
  - Key thing to verify in builds: whether `__LITTLE_ENDIAN__` is emitted for the chosen SPARC target.

### `sources/base-system/glibc/sysdeps/sparc/bits/hwcap.h`

- **Purpose**: Defines SPARC `AT_HWCAP` bit masks used with auxiliary vector hardware capability probing.
- **Important symbols/config**:
  - Include-policy check: only via `<sys/auxv.h>` (or internal `_SYSDEPS_SYSDEP_H` path).
  - Large set of `HWCAP_SPARC_*` flags (e.g., `VIS`, `VIS2`, `VIS3`, `CRYPTO`, `V9`, `CBCOND`, etc.).
- **Dependencies**:
  - Kernel-provided auxv entry `AT_HWCAP`.
  - Consumers typically call `getauxval(AT_HWCAP)` and test against these masks.
- **Integration role**:
  - Central ABI contract between kernel capability reporting and user-space feature dispatch on SPARC.
  - Enables runtime selection/guarding of optimized code paths.
- **Risks**:
  - Any mismatch with kernel-defined bit assignments would mis-detect CPU features.
  - Feature checks that assume presence without fallback can crash on older CPUs.
  - This header is architecture-specific; non-SPARC portability requires abstraction.
- **Study notes**:
  - Treat constants as externally anchored ABI values.
  - Useful follow-up: map each flag to concrete instruction-set/extensions used in glibc optimized routines.

### `sources/base-system/glibc/sysdeps/sparc/bits/link.h`

- **Purpose**: SPARC machine-specific dynamic linker audit ABI (`LD_AUDIT`) types and hook prototypes.
- **Important symbols/config**:
  - Inclusion guard enforces `<link.h>` usage.
  - Word-size split (`__WORDSIZE == 32` vs 64) defines:
    - Register snapshot structs: `La_sparc32_regs` / `La_sparc64_regs`.
    - Return-value structs: `La_sparc32_retval` / `La_sparc64_retval`.
  - Audit callbacks:
    - `la_sparc{32,64}_gnu_pltenter`
    - `la_sparc{32,64}_gnu_pltexit`
- **Dependencies**:
  - ELF types (`Elf32_Sym`, `Elf64_Sym`, `Elf32_Addr`, `Elf64_Addr`), `uintptr_t`, and `__BEGIN_DECLS`/`__END_DECLS`.
  - Runtime linker’s audit interface contract and SPARC calling convention/register semantics.
- **Integration role**:
  - Defines the exact data layout used when rtld calls audit modules around PLT resolution/calls.
  - Bridges generic audit framework to SPARC ABI details (integer/fp registers, frame size handling).
- **Risks**:
  - Struct layout/field interpretation errors in audit modules can corrupt call state.
  - 32/64-bit mismatch is a hard ABI break.
  - Typo-like naming inconsistency (`lrv_fprev` vs expected `fpreg`) may confuse readers/tools, so consumers must rely on header as-is.
- **Study notes**:
  - This is ABI-facing and layout-sensitive; avoid local redefinition.
  - Best read alongside SPARC psABI + glibc rtld audit docs to understand each register field’s lifecycle.

