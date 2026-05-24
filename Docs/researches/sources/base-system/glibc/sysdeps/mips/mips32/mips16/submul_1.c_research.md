# Research: sources/base-system/glibc/sysdeps/mips/mips32/mips16/submul_1.c

Source group: `group-002827-61a047d0e34a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/add_n.c`
- **Purpose**: MIPS32/MIPS16 sysdeps entry that reuses the generic `add_n` implementation.
- **Important symbols/config**: No local symbols; this TU is only `#include <stdlib/add_n.c>`. Build selection is via sysdeps path (`mips/mips32/mips16`).
- **Dependencies**: `stdlib/add_n.c` (actual code), plus whatever internal types/macros it requires.
- **Integration role**: Acts as an architecture-specific hook so glibc’s sysdeps resolution can pick the shared generic routine for this target.
- **Risks**: Hidden coupling to the included file’s ABI/assumptions; breakage if include layout or internal contracts change.
- **Study notes**: Inspect `stdlib/add_n.c` for real algorithm, carry handling, and exported/internal symbol names.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/addmul_1.c`
- **Purpose**: Routes MIPS16 build to generic single-limb add-multiply routine.
- **Important symbols/config**: No local declarations; only `#include <stdlib/addmul_1.c>`.
- **Dependencies**: `stdlib/addmul_1.c`.
- **Integration role**: Sysdeps-level binding to shared implementation rather than a MIPS16 handwritten variant.
- **Risks**: Performance may be non-optimal for MIPS16 if no tuned asm path exists; correctness depends entirely on generic source.
- **Study notes**: Follow into `stdlib/addmul_1.c` for limb math details and overflow/carry behavior.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/lshift.c`
- **Purpose**: Provides left-shift primitive via generic stdlib source for this architecture tier.
- **Important symbols/config**: Include-only TU: `#include <stdlib/lshift.c>`.
- **Dependencies**: `stdlib/lshift.c`.
- **Integration role**: Keeps per-arch file presence while centralizing implementation.
- **Risks**: Any target-specific shift edge case handling must already exist in generic code; otherwise no local override here.
- **Study notes**: Review `stdlib/lshift.c` for bit/limb boundary logic and expected preconditions.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/mul_1.c`
- **Purpose**: Uses generic single-limb multiplication routine in MIPS16 sysdeps.
- **Important symbols/config**: No local code; `#include <stdlib/mul_1.c>`.
- **Dependencies**: `stdlib/mul_1.c`.
- **Integration role**: Architecture-path wrapper enabling sysdeps selection without duplicating source.
- **Risks**: Potential performance gap vs tuned backend; interface drift in included file would propagate here.
- **Study notes**: Examine `stdlib/mul_1.c` for multiplication/carry strategy and calling conventions.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/rshift.c`
- **Purpose**: Reuses generic right-shift primitive for MIPS16 target.
- **Important symbols/config**: Include-only file: `#include <stdlib/rshift.c>`.
- **Dependencies**: `stdlib/rshift.c`.
- **Integration role**: Sysdeps adapter node in build tree.
- **Risks**: No local safeguards; correctness/perf entirely inherited from generic implementation.
- **Study notes**: Check `stdlib/rshift.c` for handling of zero/large shift counts and limb carry propagation.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/sub_n.c`
- **Purpose**: Maps subtraction-by-limbs primitive to generic source.
- **Important symbols/config**: Sole directive `#include <stdlib/sub_n.c>`.
- **Dependencies**: `stdlib/sub_n.c`.
- **Integration role**: Maintains expected sysdeps file layout while avoiding duplicate code.
- **Risks**: Borrow semantics and edge-case handling are opaque unless reviewing included file.
- **Study notes**: Inspect `stdlib/sub_n.c` for borrow propagation and return-value contract.

## FILE: `sources/base-system/glibc/sysdeps/mips/mips32/mips16/submul_1.c`
- **Purpose**: Hooks MIPS16 build to generic single-limb subtract-multiply helper.
- **Important symbols/config**: No local symbols; only `#include <stdlib/submul_1.c>`.
- **Dependencies**: `stdlib/submul_1.c`.
- **Integration role**: Thin sysdeps wrapper to shared arithmetic core.
- **Risks**: Performance/correctness characteristics come fully from generic implementation; no target override here.
- **Study notes**: Read `stdlib/submul_1.c` for borrow/carry interactions and any compile-time macro dependencies.

