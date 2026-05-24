# Research: sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/rtld-strcmp.S

Source group: `group-002969-30d3efb5f6bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/Implies`
- **Purpose:** Declares sysdeps inheritance for POWER9 little-endian variant.
- **Important config/symbols:**  
  - `powerpc/powerpc64/power9`  
  - `powerpc/powerpc64/le/power8`
- **Dependencies:** Glibc sysdeps resolver uses these paths to pull default implementations/macros.
- **Integration role:** POWER9 LE layer reuses generic POWER9 plus POWER8 LE fallbacks where no POWER9-LE override exists.
- **Risks:** Inheritance order can subtly change which asm file wins if multiple variants define same symbol.
- **Study notes:** Verify final selected objects with sysdeps resolution traces when debugging symbol selection.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/Makeconfig`
- **Purpose:** Advertises POWER9 submachine support to multiarch build logic.
- **Important config/symbols:** `libc-submachine-power9 = yes`.
- **Dependencies:** Read by glibc make/config machinery during multiarch capability setup.
- **Integration role:** Enables POWER9-specific dispatch/build artifacts for `powerpc64le`.
- **Risks:** If omitted/mis-set, optimized POWER9 objects may not be built/selected.
- **Study notes:** Cross-check with IFUNC/multiarch selection files to confirm runtime routing actually uses this flag.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/rawmemchr.S`
- **Purpose:** POWER9-vector optimized `rawmemchr`.
- **Important symbols/config:** `RAWMEMCHR`/`__rawmemchr`, `ENTRY_TOCLESS`, `vctzlsbb`, 16-byte alignment logic, 64-byte unrolled loop.
- **Dependencies:** `sysdep.h`, POWER9 VMX/VSX instructions, alias macros (`weak_alias`, hidden defs).
- **Integration role:** Provides architecture-tuned byte-search primitive in libc hot path.
- **Risks:** Intentionally reads past match (bounded to next 16B); correctness depends on page-boundary/alignment assumptions.
- **Study notes:** Validate with boundary-focused tests (match at end of mapped page, unaligned starts).

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/rtld-strcmp.S`
- **Purpose:** Dynamic loader (`rtld`) `strcmp` fallback include.
- **Important symbols/config:** Includes POWER8 `strcmp.S`; comment notes avoiding vector regs in rtld context.
- **Dependencies:** `sysdeps/powerpc/powerpc64/power8/strcmp.S`.
- **Integration role:** Keeps rtld-safe behavior while normal libc may use more aggressive POWER9 implementation.
- **Risks:** Performance lower than full POWER9 path; divergence between rtld/libc strcmp behavior can complicate debugging.
- **Study notes:** Confirm rtld constraints around vector register usage on this platform/config.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/rtld-strlen.S`
- **Purpose:** Dynamic loader `strlen` implementation binding.
- **Important symbols/config:** Direct include of POWER7 `strlen.S`.
- **Dependencies:** `sysdeps/powerpc/powerpc64/power7/strlen.S`.
- **Integration role:** Reuses older proven rtld-safe strlen for loader phase.
- **Risks:** Possible perf gap vs POWER9 libc strlen; maintenance split across rtld/non-rtld variants.
- **Study notes:** Compare rtld restrictions with POWER9 strlen vector usage before attempting unification.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/stpcpy.S`
- **Purpose:** Defines POWER9 `stpcpy` by reusing `strcpy.S` core.
- **Important symbols/config:** `#define USE_AS_STPCPY`, include `strcpy.S`, aliases `__stpcpy`/`stpcpy`.
- **Dependencies:** Shared code in local POWER9 `strcpy.S`, symbol visibility macros.
- **Integration role:** Avoids duplicate implementation; compile-time mode switch changes return-value semantics.
- **Risks:** Any `strcpy.S` change impacts both `strcpy` and `stpcpy`; macro-mode regressions are easy to miss.
- **Study notes:** Ensure tests cover both APIs, especially returned pointer position for `stpcpy`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/stpncpy.S`
- **Purpose:** Defines POWER9 `stpncpy` via shared `strncpy.S`.
- **Important symbols/config:** `#define USE_AS_STPNCPY`, include `strncpy.S`, aliases for `__stpncpy`/`stpncpy`.
- **Dependencies:** Local POWER9 `strncpy.S` macro-parameterized behavior.
- **Integration role:** Single codebase for `strncpy`/`stpncpy` with return-value variant.
- **Risks:** Shared-path complexity (copy + padding + different return contract) increases edge-case risk.
- **Study notes:** Validate return pointer semantics when source shorter/equal/longer than `n`.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/strcmp.S`
- **Purpose:** POWER9-optimized `strcmp` with mixed scalar/vector strategy.
- **Important symbols/config:** `GET16BYTES` macro, early unaligned 64-bit checks (`cmpb`), page-cross slow path, vector loops (`vcmpnezb`, `vctzlsbb`), `L(different_nocmpb)`.
- **Dependencies:** `sysdep.h`, POWER9 vector/scalar bit ops, hidden-def macro.
- **Integration role:** High-throughput string compare for general libc on POWER9 LE.
- **Risks:** Complex control flow around page crossing and mixed alignment paths; hard to audit for rare boundary bugs.
- **Study notes:** Trace three regimes separately: short strings, aligned long loop, page-cross byte loop.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/strcpy.S`
- **Purpose:** POWER9 vectorized `strcpy`, also reusable for `stpcpy`.
- **Important symbols/config:** `FUNC_NAME` macro switch, `CHECK_16B`/`CHECK_64B`/`STORE_WITH_LEN`, staged loops (initial 16B checks -> 128B chunks -> aggressive 64B blocks).
- **Dependencies:** `sysdep.h`, POWER9 VSX load/store partial-store instructions (`stxvl`), alias/hidden macros.
- **Integration role:** Core copy primitive tuned for long strings while handling unaligned starts safely.
- **Risks:** Reads past NUL (bounded by alignment/page comment), heavy macro-unrolled code is maintenance-sensitive.
- **Study notes:** Benchmark crossover points (short vs long strings) and verify NUL-handling in each tail label.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/strlen.S`
- **Purpose:** POWER9 optimized `strlen`.
- **Important symbols/config:** early 16B alignment probe, 64B vector reduction loop (`vminub` merge trick), bit extraction path via `vbpermq` + `cnttzd`.
- **Dependencies:** `sysdep.h`, POWER9 vector ops, optional aliasing (`DEFINE_STRLEN_HIDDEN_DEF`).
- **Integration role:** Hot-path length computation with low branch pressure on long strings.
- **Risks:** Advanced reduction logic is performance-driven but opaque; brittle if ported/modified without deep ISA understanding.
- **Study notes:** Keep a mental model of two exit families: simple tail exits (`vctzlsbb`) vs compressed 64B zero-detection path.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/strncmp.S`
- **Purpose:** POWER9-optimized `strncmp` with length limit awareness.
- **Important symbols/config:** `GET16BYTES` macro augmented with `n` checks, short unaligned dword precheck, vector loops with decrementing `r5`, dedicated page-cross byte path.
- **Dependencies:** `sysdep.h`, POWER9 vector/scalar compare ops, hidden-def macro.
- **Integration role:** Bounded string compare variant aligned with POWER9 `strcmp` style but with `n`-termination semantics.
- **Risks:** Most complex among compare routines due to simultaneous mismatch/NUL/length constraints; high regression risk in rare branches.
- **Study notes:** Audit return-value construction paths (`different`, `different1/2`, byte-loop exits) with targeted unit tests per edge condition.

## `sources/base-system/glibc/sysdeps/powerpc/powerpc64/le/power9/strncpy.S`
- **Purpose:** POWER9 optimized `strncpy`, also parameterized for `stpncpy`.
- **Important symbols/config:** `FUNC_NAME` macro mode, optional local/internal `MEMSET` binding (`__GI_memset`), vector copy loops, explicit zero-padding paths, late stack frame creation only for memset call.
- **Dependencies:** `sysdep.h`, POWER9 vector instructions, libc calling convention/frame macros, external/internal `memset`.
- **Integration role:** Implements copy-with-padding semantics efficiently; chooses inline zero fill for small remainder and `memset` for large remainder.
- **Risks:** Semantics are tricky (`n` limit + NUL detection + padding + dual API return semantics); call-out path adds ABI/CFI complexity.
- **Study notes:** Key threshold behavior (`255`) and memset-local vs external call mode are important for both performance and linkage correctness.

