# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/memcopy.h

Source group: `group-002974-de2a355845af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/Makefile`
- Purpose: POWER4/5/5+ build tuning fragment for glibc string routines.
- Important symbols/configuration: Under `subdir == string`, it adds aggressive loop-unroll/peel flags to `wordcopy.c` and `memmove.c` (`-funroll-loops`, `-fpeel-loops`, and GCC `--param` limits).
- Dependencies: Relies on glibc’s per-file `CFLAGS-*` make pattern and GCC-specific optimizer params.
- Integration role: Micro-architecture-specific compile-time tuning that complements handwritten assembly fast paths.
- Risks: GCC-version sensitivity; unroll heuristics may regress code size/I-cache behavior on some toolchains.
- Study notes: Compare emitted code/perf with and without these params on modern GCC to confirm they still help.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/memcmp.S`
- Purpose: Highly optimized PowerPC64 `memcmp` (also aliased to `bcmp` and `__memcmpeq`) with multiple alignment-specialized paths.
- Important symbols/configuration:  
- `ENTRY_TOCLESS (MEMCMP, 4)`, `CALL_MCOUNT`, `END (MEMCMP)`, hidden/weak/strong aliases.  
- Endianness split: big-endian uses `ld`; little-endian uses `ldbrx` and sets `.machine power7` for LE support.  
- Major flow labels: `L(bytealigned)`, `L(DWaligned)`, `L(unaligned)`, plus many `d*`/`du*` loop variants for remainder handling.
- Dependencies: `sysdep.h` macros, PPC64 ABI register conventions, condition registers (`cr1/cr5/cr6/cr7`), CTR-based loops, stack save/restore of non-volatile regs.
- Integration role: Architecture-tuned libc hot path; selected by sysdeps hierarchy for POWER4 class targets.
- Risks: Very high maintenance complexity; correctness depends on delicate CR/CTR state and alignment math; page-boundary-safe speculative load handling is subtle.
- Study notes: Read by path class first (zero/small-byte loop, aligned DW loop, unaligned-shift loop), then verify return semantics (`-1/0/1`) and LE/BE parity.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/memcopy.h`
- Purpose: Reuses POWER4 memcopy helper definitions from the 32-bit sysdeps location.
- Important symbols/configuration: Single include of `../../powerpc32/power4/memcopy.h`.
- Dependencies: Cross-directory shared header contract between PPC32/PPC64 POWER4 implementations.
- Integration role: Avoids duplication of shared copy macros/constants.
- Risks: Tight coupling to relative path layout; upstream refactors can silently break include resolution.
- Study notes: Inspect referenced PPC32 header for actual helper macros used by surrounding memcpy/memmove code.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/memcpy.S`
- Purpose: Optimized PowerPC64 `memcpy` with short-copy, aligned long-copy, and unaligned-source long-copy strategies.
- Important symbols/configuration:  
- `ENTRY_TOCLESS (MEMCPY, 5)` and `END_GEN_TB (MEMCPY,TB_TOCLESS)`.  
- Size split: `<32` goes to `.L2`; `0..8` special case `.LE8`; large path aligns destination to DW then processes 32-byte unrolled chunks.  
- Unaligned source path `.L6` reconstructs aligned stores via shift/or from adjacent loads; LE/BE shift direction is conditional.
- Dependencies: `sysdep.h`, PPC64 ABI, CR-bit-driven bit-test dispatch (`bf/bt`), CTR loops, POWER4 unaligned access behavior assumptions.
- Integration role: Core libc data-move primitive for POWER4-class CPUs.
- Risks: No overlap handling (as expected for `memcpy`); heavy control-flow complexity; performance assumptions (e.g., comments about 630 behavior) may age.
- Study notes: Map three major lanes first: short non-loop path, DW-aligned bulk path, unaligned-source shift-merge path; then verify tail-byte logic and saved return pointer handling.

### FILE: `sources/base-system/glibc/sysdeps/powerpc/powerpc64/power4/memset.S`
- Purpose: Optimized PowerPC64 `memset` with small/medium/large size handling and zero-fill cache-line acceleration.
- Important symbols/configuration:  
- Register role macros (`rMEMP`, `rLEN`, `rCHR`, etc.).  
- Path tiers: `L(small)` (`<=8`), `L(medium)` (`0..31` tails), bulk aligned loops for larger regions.  
- Zero special-case uses `dcbz` in cache-line chunks (`rCLS=128` in this implementation path), fallback to non-`dcbz` 32-byte stores.
- Dependencies: `sysdep.h`, PPC64 ABI, cache-management instructions (`dcbt`, `dcbtst`, `dcbz`), CR/CTR control flow.
- Integration role: Hot libc primitive for fill operations on POWER4.
- Risks: Cache-line-size assumptions and `dcbz` behavior are hardware-sensitive; subtle alignment transitions can hide corner-case bugs.
- Study notes: Validate the three-stage model (align-to-DW, align-to-32, bulk loop) and separately trace zero-fill vs nonzero-fill paths, especially tail handling after bulk loops.

