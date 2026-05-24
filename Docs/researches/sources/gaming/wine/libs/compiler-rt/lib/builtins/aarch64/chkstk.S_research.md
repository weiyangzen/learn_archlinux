# Research: sources/gaming/wine/libs/compiler-rt/lib/builtins/aarch64/chkstk.S

Source group: `group-020031-51125fedb3fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/libs/compiler-rt/lib/builtins/aarch64/chkstk.S`

### Purpose
Implements Windows-style `__chkstk` stack probing for AArch64/ARM64EC in compiler-rt builtins.  
It pre-touches stack pages before a later `sub sp, ...` so guard-page growth faults happen in controlled per-page steps.

### Important symbols / configuration
- `CHKSTK_FUNC`:
  - `__chkstk_arm64ec` when `__arm64ec__` is defined.
  - `__chkstk` otherwise.
- Build guards:
  - Compiled only when `__aarch64__` or `__arm64ec__` is defined.
- `PAGE_SIZE` is hardcoded to `4096`.
- ABI contract in comments:
  - Input size comes from `x15` in units of 16 bytes.
  - Clobbers `x16`, `x17`.
  - Does not update `sp` itself.
- Core loop:
  - `lsl x16, x15, #4` converts units to bytes.
  - Walks downward from current `sp` by 4 KiB steps.
  - `ldr xzr, [x17]` forces a read probe on each page.
  - Loops while remaining bytes (`x16`) are still `> 0`.

### Dependencies
- Includes `../assembly.h` for compiler-rt assembly function macros:
  - `DEFINE_COMPILERRT_FUNCTION(...)`
  - `END_COMPILERRT_FUNCTION(...)`
- Relies on AArch64 register conventions expected by the Windows-targeted call pattern shown in comments.

### Integration role
Used as a low-level runtime builtin for large stack allocations on Windows AArch64/ARM64EC targets.  
Caller sequence (documented inline): call `__chkstk`, then separately adjust `sp`.

### Risks / edge considerations
- Assumes 4 KiB page probing granularity (`PAGE_SIZE 4096`); portability depends on expected Windows page behavior.
- Correctness depends on caller honoring register/units contract (`x15` as 16-byte units).
- Uses read probe (`ldr`), not write; behavior assumes guard-page commit is triggered by this access pattern.

### Study notes
- This file is intentionally minimal and architecture-gated.
- The probe loop structure is classic “decrement-and-touch” stack growth protection logic.
- Key design choice: separate probing from actual stack pointer movement, leaving `sp` management to caller-generated code.

