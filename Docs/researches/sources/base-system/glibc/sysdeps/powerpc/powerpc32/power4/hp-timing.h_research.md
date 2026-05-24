# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/hp-timing.h

Source group: `group-002872-6b75ebab3784`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/Implies`

- **Purpose**: Declares sysdeps inheritance for this sub-architecture (`powerpc32/power4`).
- **Important config**:  
  - `powerpc/power4/fpu`  
  - `powerpc/power4`
- **Dependencies**: Pulls in generic POWER4 and POWER4 FPU sysdeps layers, so this directory only needs to override deltas.
- **Integration role**: Controls build-time file resolution precedence in glibc sysdeps selection.
- **Risks**: Wrong or missing implied paths can silently select suboptimal/fallback implementations.
- **Study notes**: Read together with neighboring `Implies` files to understand inheritance graph and override order.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/Makefile`

- **Purpose**: Adds POWER4/5/5+ specific compile tuning for selected string routines.
- **Important config**:
  - Scoped to `ifeq ($(subdir),string)`.
  - Extra `CFLAGS` for `wordcopy.c` and `memmove.c`: reduced unroller expansion (`max-variable-expansions-in-unroller=2`, `max-unroll-times=2`) plus `-funroll-loops -fpeel-loops`.
- **Dependencies**: Relies on GCC params/flags support; only affects string subdir compilation units.
- **Integration role**: Micro-architecture performance tuning at compile time, complementing handwritten asm paths.
- **Risks**: Compiler-version sensitivity; tuning may regress on newer compilers despite historical benefits.
- **Study notes**: Compare with other powerpc variant Makefile fragments to see per-core tuning differences.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/hp-timing.h`

- **Purpose**: Provides low-overhead high-precision timing primitive for this target family.
- **Important symbols/config**:
  - `HP_TIMING_INLINE` = 1
  - `typedef unsigned long long int hp_timing_t`
  - `HP_TIMING_NOW(Var)` reads time base via `mfspr` (TBU/TBL retry loop for stable 64-bit snapshot).
- **Dependencies**:
  - Inline asm using SPR 269/268.
  - Includes `<hp-timing-common.h>`.
- **Integration role**: Backend for glibc internal timing/profiling helpers where cycle-ish monotonic sampling is enough.
- **Risks**:
  - No barrier before read (explicitly documented), so not strict cycle-accurate around nearby instructions.
  - Header comment says “powerpc64 version” while located under `powerpc32`; likely shared logic but worth verifying intent.
- **Study notes**: Focus on the retry loop (`hi/lo/hi`) correctness pattern for 64-bit counter assembly on 32-bit ISA.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/memcmp.S`

- **Purpose**: Highly optimized POWER4 `memcmp` for PPC32, with separate aligned/unaligned and short/long paths.
- **Important symbols/flow**:
  - Entry: `memcmp`, aliases: `bcmp` (weak), `__memcmpeq` (strong alias).
  - Major path split:
    - zero length
    - byte loop (`L(bytealigned)`) for small/unaligned-start cases
    - same-alignment word path (`L(samealignment)` / `L(Waligned)`)
    - different-alignment word path (`L(unaligned)` / `L(Wunaligned)`)
  - Uses multiple condition registers (`cr1/cr5/cr6/cr7`) as parallel compare lanes.
  - Saves/restores non-volatiles (`r30/r31` and extra temporaries in unaligned path).
  - Handles endianness via `#ifdef __LITTLE_ENDIAN__` (`lwbrx` vs `lwz`).
- **Dependencies**:
  - `sysdep.h` macros (`EALIGN`, `CALL_MCOUNT`, `END`, hidden defs/aliases).
  - POWER4 scheduling assumptions (`mtctr` placement comments, loop shaping).
- **Integration role**: Core libc hot-path compare primitive; performance-critical for many higher-level routines.
- **Risks**:
  - Very high complexity and many early-exit labels make maintenance/error-prone.
  - Speculative load behavior is carefully guarded; regressions could reintroduce page-crossing faults.
  - Comment header says “Optimized strcmp implementation” though function is `memcmp` (comment mismatch).
- **Study notes**:
  - Map control-flow by path families (`d*` aligned, `du*` unaligned, `b*` byte loop).
  - Validate correctness around 1–3 byte tails and sign of return value (`1/-1` or subtract path).

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/memcopy.h`

- **Purpose**: PPC-specialized macro layer for generic memcopy/memmove C implementations.
- **Important symbols/config**:
  - Redefines `BYTE_COPY_FWD` and `BYTE_COPY_BWD` using 1-byte then 2-byte chunk strategy.
  - `MEMCPY_OK_FOR_FWD_MEMMOVE 1` declares memcpy safe for forward memmove usage.
- **Dependencies**:
  - Includes `sysdeps/generic/memcopy.h` and overrides selected macros.
- **Integration role**: Shared low-level macro backend used by generic C memory routines when asm variant is not chosen.
- **Risks**:
  - Macro-heavy code can hide side effects if arguments are non-trivial expressions.
  - Assumes byte-wise access safety; performance is compiler/codegen dependent.
- **Study notes**: Track where these macros are instantiated to see interaction with overlap handling and word-copy macros from generic header.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/memcpy.S`

- **Purpose**: Optimized PPC32 `memcpy` tuned for POWER4 pipeline/alignment behavior.
- **Important symbols/flow**:
  - Entry `memcpy`, returns original dst in `r3` (`r30` temp preserves it).
  - Size split:
    - `<32` bytes: branchless-ish binary block moves (1/2/4/8/16/31 logic), no loops.
    - `>=32` bytes: align destination first, then aligned-word loop or unaligned-source merge loop.
  - Unaligned-source long path (`.L6`) uses load/shift/or/store to realign into aligned destination stores.
  - Tail handling uses CR bits (`mtcrf`) to dispatch 0–3 byte cleanup.
  - Endianness-dependent merge direction guarded by `__LITTLE_ENDIAN__`.
- **Dependencies**:
  - `sysdep.h` ABI/profiling macros.
  - Assumes POWER4-friendly scheduling and aligned store advantages.
- **Integration role**: Primary libc copy primitive; reused broadly by runtime/string operations.
- **Risks**:
  - Hand-scheduled asm is sensitive to ISA/compiler assembler behavior.
  - Overlap is not handled (by C contract); misuse as memmove would be unsafe unless caller guarantees direction rules.
- **Study notes**:
  - Read with `memcopy.h` note (`MEMCPY_OK_FOR_FWD_MEMMOVE`) to understand where forward overlap assumptions are intentionally leveraged.

## FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc32/power4/memset.S`

- **Purpose**: Optimized POWER4 `memset` with byte/word/cache-line strategies and zero-fill fast path.
- **Important symbols/flow**:
  - Entry `memset`, returns original pointer.
  - Three regimes:
    - small (`<=4`) direct stores
    - medium (`<=31`) structured tail stores
    - large: align to word, then 32-byte chunks
  - Zero-fill specialization:
    - uses `dcbz` on cache-line-aligned region (`rCLS=128` here),
    - falls back to normal store loops for remaining bytes/chunks.
  - Byte replication via `insrwi` to build full 32-bit pattern from `c`.
- **Dependencies**:
  - `sysdep.h` macros and POWER instructions (`dcbt`, `dcbtst`, `dcbz`).
- **Integration role**: Core initialization primitive for libc and application memory setup.
- **Risks**:
  - `dcbz` behavior is architecture/cache-policy sensitive; correctness relies on target assumptions.
  - Complex alignment/tail paths increase regression risk for boundary lengths.
- **Study notes**:
  - Verify transitions among `small`, `medium`, `nondcbz`, and `zloopstart` paths for exact length cutovers and alignment invariants.

