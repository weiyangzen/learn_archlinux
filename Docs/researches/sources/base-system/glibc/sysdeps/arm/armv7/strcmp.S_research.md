# Research: sources/base-system/glibc/sysdeps/arm/armv7/strcmp.S

Source group: `group-002653-dfe43cd295a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/arm/armv7/Implies`
- **Purpose:** Declares sysdeps inheritance: ARMv7 can reuse everything under `arm/armv6t2`.
- **Important symbols/config:** Single line `arm/armv6t2`; this is a build-time capability relationship, not runtime logic.
- **Dependencies:** Glibc sysdeps resolver machinery that walks `Implies` chains.
- **Integration role:** Ensures ARMv7 picks up ARMv6T2 implementations/defaults unless overridden by a more specific ARMv7 file.
- **Risks:** If the implied directory semantics change, ARMv7 may silently lose expected optimized fallbacks.
- **Study notes:** Treat this as architecture selection metadata; useful for understanding why certain ARMv6T2 sources are active in ARMv7 builds.

### `sources/base-system/glibc/sysdeps/arm/armv7/strcmp.S`
- **Purpose:** ARMv7-A `strcmp` tuned for Cortex-A15, using DSP ops and wide loads for fast mismatch/zero-byte detection.
- **Important symbols/configuration:**
  - `STRCMP_PRECHECK` (set to `1`) enables first-byte fast reject path.
  - Endianness macros (`S2LO`, `S2HI`, `MSB`, `LSB`, `BYTE*_OFFSET`) specialize shift/mask behavior.
  - Register aliases for parameters/results and working sets (`src1/src2/result`, `data1a/data1b`, `syndrome_*`).
  - Core helper macros: `prepare_mask`, `apply_mask`, `strcmp_epilogue_aligned`.
  - Multiple control-flow regions for alignment classes: aligned 8-byte, aligned 4-byte, mutually misaligned, and overlap cases (`.Loverlap1/2/3`).
- **Dependencies:**
  - Headers: `<arm-features.h>`, `<sysdep.h>`.
  - ARM ISA features: Thumb-2 unified syntax, `ldrd`, `uadd8`, `sel`, `cbz/cbnz`, `rev`, `clz`.
  - Glibc asm framework: `ENTRY/END`, `libc_hidden_builtin_def`, CFI unwind directives.
- **Integration role:** Architecture-specific leaf implementation selected by glibc sysdeps for ARMv7; exports canonical `strcmp` with hidden builtin alias.
- **Risks:**
  - Highly microarchitecture-sensitive; performance assumptions may not generalize beyond intended cores.
  - Complex alignment/misalignment paths increase maintenance and regression risk.
  - Correctness relies on subtle bit tricks (syndrome generation and byte extraction), especially across endianness branches.
  - CFI/save-restore paths are intricate; unwind correctness could break with small edits.
- **Study notes:**
  - Follow one path at a time: precheck -> 8-byte aligned loop -> fallback loops -> tail compare.
  - Verify the zero-byte/mismatch detector pattern (`uadd8` + `eor` + `sel`) before reading branch logic.
  - Compare big-endian vs little-endian epilogue behavior to understand first-different-byte extraction.

