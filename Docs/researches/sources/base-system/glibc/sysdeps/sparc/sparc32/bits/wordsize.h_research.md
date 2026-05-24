# Research: sources/base-system/glibc/sysdeps/sparc/sparc32/bits/wordsize.h

Source group: `group-003032-801b06b5c344`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/bits/setjmp.h`

### Purpose
Architecture-specific internal definition of `__jmp_buf` for 32-bit SPARC in glibc’s `setjmp` implementation path. It provides the low-level storage shape used by higher-level `setjmp.h` APIs.

### Important symbols / configuration
- Include guard enforcement:
  - Errors unless included via `<setjmp.h>` (`_SETJMP_H` must be defined).
- `#ifndef _ASM`:
  - Prevents C typedef emission in assembly contexts.
- `typedef int __jmp_buf[3];`
  - SPARC32-specific jump buffer representation (very compact, fixed-size integer array).

### Dependencies
- Depends on `_SETJMP_H` being set by the public header include chain.
- Consumed by glibc internals implementing `setjmp`/`longjmp` for this target ABI.
- Implicit ABI coupling with SPARC32 assembly/runtime code that reads/writes this layout.

### Integration role
- Serves as a sysdeps override: selected only for SPARC32 builds.
- Participates in architecture ABI contract for non-local jumps.
- Hidden internal bits header; not intended for direct application use.

### Risks
- Any mismatch between this layout and corresponding SPARC32 `setjmp/longjmp` implementation would cause undefined behavior/corruption.
- The tiny size (`[3]`) is architecture/implementation-specific; portability assumptions from other targets are unsafe.
- Direct inclusion misuse is guarded, but out-of-tree code bypassing public headers can break.

### Study notes
- Treat `__jmp_buf` as opaque despite visible typedef.
- To understand saved state semantics, inspect SPARC32 `setjmp`/`longjmp` asm/C sources in nearby `sysdeps/sparc/sparc32`.
- Compare with other architectures to see how ABI/runtime constraints drive buffer shape.

---

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc32/bits/wordsize.h`

### Purpose
Defines core word-size and ABI-related compile-time macros for 32-bit SPARC glibc builds.

### Important symbols / configuration
- `__WORDSIZE 32`
  - Fundamental data-model width indicator for target.
- `__WORDSIZE_TIME64_COMPAT32 1`
  - Signals 32-bit environment with time64 compatibility handling.
- `__WORDSIZE32_SIZE_ULONG 0`
- `__WORDSIZE32_PTRDIFF_LONG 0`
  - Flags describing type-model details for this 32-bit target (non-default relationships used by glibc type logic).

### Dependencies
- Consumed by glibc headers and internal type-selection machinery (sizes, typedef decisions, ABI conditionals).
- Interacts with time-related ABI migration codepaths (`time_t`/time64 compatibility).

### Integration role
- Central sysdeps configuration point for SPARC32 compile-time behavior.
- Influences many downstream headers via preprocessor conditionals, especially type/layout decisions.

### Risks
- Incorrect macro values would silently mis-size types and break ABI compatibility.
- Time64 compatibility macro is critical for transitional correctness on 32-bit systems; wrong setting risks timestamp/API incompatibilities.
- Cross-compilation/toolchain assumptions must align with these constants.

### Study notes
- Verify usage sites of these macros in glibc common headers to trace concrete type effects.
- For Y2038/time64 analysis, follow references to `__WORDSIZE_TIME64_COMPAT32`.
- Contrast with SPARC64 or other 32-bit targets to understand why `ULONG`/`PTRDIFF` flags differ.

