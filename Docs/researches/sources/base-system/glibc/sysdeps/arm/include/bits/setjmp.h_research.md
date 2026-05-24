# Research: sources/base-system/glibc/sysdeps/arm/include/bits/setjmp.h

Source group: `group-002665-f22f6ad286ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/arm/include/bits/setjmp.h`

### Purpose
Private ARM EABI `jmp_buf` support header for glibc internals. It layers ARM-specific internal constants/macros on top of the public ARM `setjmp` declarations.

### Important symbols / configuration
- `_INCLUDE_BITS_SETJMP_H`: include guard.
- `#include <sysdeps/arm/bits/setjmp.h>` (when not assembling): pulls public ARM-side `setjmp` layout/declarations.
- `_ISOMAC` gate: hides internal-only definitions from strictly public/ISO-facing builds.
- `JMP_BUF_REGLIST`: `{v1-v6, sl, fp}`  
  - Register list used by ARM `ldm/stm` save/restore sequences for `__jmp_buf`.
- `__JMP_BUF_SP`: `0`  
  - Declares that stack pointer slot is at index 0 in internal `__jmp_buf` representation expected by this sysdeps layer.

### Dependencies
- ARM sysdeps public header: `sysdeps/arm/bits/setjmp.h`.
- ARM register naming/conventions (`v1..v6`, `sl`, `fp`) and multi-register load/store semantics.
- Build-mode macros: `__ASSEMBLER__`, `_ISOMAC`.

### Integration role
Bridges ABI-sensitive assembly/C implementation details with glibc’s `setjmp`/`longjmp` machinery on ARM. The macros are likely consumed by low-level save/restore code to keep register ordering and buffer indexing consistent across C and assembly paths.

### Risks
- ABI fragility: changing register list order/content or SP index would break binary/runtime correctness for nonlocal jumps.
- Architecture coupling: definitions assume ARM EABI register model; misuse in non-matching ARM variants/toolchains could mis-save state.
- Hidden contract risk: `__JMP_BUF_SP == 0` is an implicit layout contract that must stay synchronized with all writers/readers of `__jmp_buf`.

### Study notes
- Treat this header as an internal ABI contract, not a generic API.
- To understand full layout semantics, pair with:
  - `sysdeps/arm/bits/setjmp.h` (public-facing type/layout pieces),
  - ARM `setjmp`/`longjmp` assembly implementations that use `JMP_BUF_REGLIST`,
  - any ARM unwinding/signal interaction code that touches `jmp_buf` state.

