# Research: sources/base-system/glibc/sysdeps/sh/sh4/dl-trampoline.S

Source group: `group-003023-40ac6b593b57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/sh/sh4/Makefile`

- **Purpose**: Forces SH4 sysdeps objects to compile with IEEE floating-point semantics.
- **Important symbols/config**: `sysdep-CFLAGS += -mieee`.
- **Dependencies**: Depends on toolchain support for `-mieee`; interacts with all SH4 objects built under this sysdeps subtree.
- **Integration role**: Establishes ABI/behavior consistency for math/FPU-sensitive assembly and runtime code (notably setjmp/longjmp + loader paths that touch FP state).
- **Risks**: Older/newer compilers may differ in `-mieee` handling; changing/removing this can subtly alter FP exception/rounding behavior.
- **Study notes**: Compare with other SH variants’ `Makefile` flags to see whether this is SH4-specific policy or inherited workaround.

## `sources/base-system/glibc/sysdeps/sh/sh4/Versions`

- **Purpose**: Version-script fragment for `ld`-related symbol visibility/versioning.
- **Important symbols/config**: `GLIBC_PRIVATE { __fpscr_values; }`.
- **Dependencies**: Relies on symbol-versioning machinery and an internal definition of `__fpscr_values` elsewhere in SH runtime/loader code.
- **Integration role**: Keeps `__fpscr_values` private to glibc internals while still versioned for internal linkage stability.
- **Risks**: Accidental exposure/removal can break dynamic loader internals or cross-object assumptions about FPSCR presets.
- **Study notes**: Track references to `__fpscr_values` in SH loader/startup code to understand when FPSCR defaults are consumed.

## `sources/base-system/glibc/sysdeps/sh/sh4/__longjmp.S`

- **Purpose**: SH4 restore path for non-local jump (`__longjmp`), restoring CPU/FPU context saved by `setjmp`.
- **Important symbols/config**:
  - Entry point: `ENTRY (__longjmp)`.
  - Restores `r8-r13`, `r14` (FP), `r15` (SP), `pr` (return address), `gbr`; optional `fpscr`, `fr12-fr15`.
  - Enforces nonzero return (`val==0 -> r0=1`).
  - Pointer hardening hooks: `PTR_DEMANGLE`, `PTR_DEMANGLE2`, optional `CHECK_SP`.
  - FPU path gated by `__SH_FPU_ANY__`.
- **Dependencies**: `sysdep.h`, `pointer_guard.h`, `bits/setjmp.h`; layout compatibility with `setjmp.S`/`jmpbuf-offsets`.
- **Integration role**: Core ABI-critical unwind primitive used by libc and language/runtime code expecting C `setjmp`/`longjmp` semantics.
- **Risks**:
  - Any jmp_buf layout drift vs `setjmp.S` is catastrophic.
  - Pointer guard mismatch breaks control-flow restoration.
  - FPU/non-FPU conditional paths must match build/runtime configuration exactly.
- **Study notes**: Verify save/restore order symmetry against `setjmp.S`; confirm `gbr`/`fpscr` treatment matches SH ABI docs.

## `sources/base-system/glibc/sysdeps/sh/sh4/dl-trampoline.S`

- **Purpose**: SH4-specific wrapper selecting FPU-aware dynamic loader trampoline implementation.
- **Important symbols/config**:
  - Defines `HAVE_FPU` when `__SH_FPU_ANY__` is set.
  - Includes shared implementation: `#include <sysdeps/sh/dl-trampoline.S>`.
- **Dependencies**: Generic SH trampoline source plus compile-time FPU macro environment.
- **Integration role**: Thin specialization layer so rtld trampoline code compiles with correct SH4/FPU feature mode.
- **Risks**: Mis-set `__SH_FPU_ANY__` leads to wrong trampoline save/restore behavior during PLT/lazy-binding transitions.
- **Study notes**: Read included `sysdeps/sh/dl-trampoline.S` to see exactly what `HAVE_FPU` toggles.

## `sources/base-system/glibc/sysdeps/sh/sh4/setjmp.S`

- **Purpose**: SH4 implementation of `__sigsetjmp`, saving execution context into `jmp_buf`.
- **Important symbols/config**:
  - Entry point: `ENTRY (__sigsetjmp)`, `hidden_def (__sigsetjmp)`.
  - Saves GPRs (`r8-r15`, `pr`, `gbr`) and optional FPU (`fpscr`, `fr12-fr15`) when `__SH_FPU_ANY__`.
  - Pointer hardening on saved `pr/sp/fp` via `PTR_MANGLE`/`PTR_MANGLE2`.
  - `IS_IN (rtld)` fast path returns `0` without signal-mask save.
  - Non-rtld path tail-calls `__sigjmp_save` (via GOT in `SHARED`, direct in static).
- **Dependencies**: `sysdep.h`, `pointer_guard.h`, `jmpbuf-offsets.h`, runtime symbol `__sigjmp_save`.
- **Integration role**: Front half of non-local jump machinery and signal-mask-aware semantics; pairs with `__longjmp.S`.
- **Risks**:
  - Incorrect `JB_SIZE`/offset assumptions corrupt context.
  - rtld special-case must remain aligned with loader constraints (no signal-mask save there).
  - GOT/direct call stubs are relocation-sensitive.
- **Study notes**: Cross-check `jmpbuf-offsets.h` generation and ensure `__longjmp.S` consumes fields in identical order/macros.

