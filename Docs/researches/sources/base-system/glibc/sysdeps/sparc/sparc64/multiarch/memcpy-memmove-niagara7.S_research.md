# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-memmove-niagara7.S

Source group: `group-003043-09da0e905cae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/Makefile`
- **Purpose:** Registers SPARC64 multiarch routines for `string`, `stdlib`, and `math` subdirs.
- **Key config/symbols:** `sysdep_routines += ...` lists memcpy/memmove/memset CPU variants and GMP-style limb ops (`mul_1`, `addmul_1`, `submul_1`, `add_n`, `sub_n`) in generic and VIS3 forms.
- **Dependencies:** glibc build system’s `subdir` dispatch; source files named in routine lists must exist and match symbol conventions.
- **Integration role:** Build-time inclusion point for all per-CPU implementations and ifunc targets.
- **Risks/study notes:** Drift risk if list and IFUNC enumeration diverge; `gmp-sysdep_routines` for `math` must stay aligned with `stdlib` exports.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/add_n-generic.S`
- **Purpose:** Defines generic alias `__mpn_add_n_generic` by reusing base SPARC64 implementation.
- **Key config/symbols:** `#define __mpn_add_n __mpn_add_n_generic` then includes `add_n.S`.
- **Dependencies:** `sysdeps/sparc/sparc64/add_n.S`.
- **Integration role:** Baseline fallback target for IFUNC resolver.
- **Risks/study notes:** Thin wrapper; symbol-rename correctness is critical.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/add_n-vis3.S`
- **Purpose:** VIS3-optimized `__mpn_add_n_vis3` for equal-length limb vector addition.
- **Key config/symbols:** Uses `addxccc` carry chain; processes 2 limbs/iteration; returns carry via `addxc %g0,%g0,%o0`.
- **Dependencies:** SPARC v9/VIS3 instruction set; `sysdep.h` macros (`ENTRY/END`).
- **Integration role:** Fast path selected when `HWCAP_SPARC_VIS3` is set.
- **Risks/study notes:** Carry flag sequencing and odd-length tail handling are correctness hotspots.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/add_n.c`
- **Purpose:** IFUNC resolver for `__mpn_add_n`.
- **Key config/symbols:** `sparc_libm_ifunc(__mpn_add_n, hwcap & HWCAP_SPARC_VIS3 ? vis3 : generic)`.
- **Dependencies:** `<gmp.h>`, `<sparc-ifunc.h>`, hidden externs.
- **Integration role:** Runtime CPU dispatch between VIS3 and generic limb add.
- **Risks/study notes:** Resolver policy is binary (VIS3/non-VIS3), no finer-grained tuning.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/addmul_1-generic.S`
- **Purpose:** Generic alias wrapper for `__mpn_addmul_1_generic`.
- **Key config/symbols:** Macro rename then includes base `addmul_1.S`.
- **Dependencies:** Base SPARC64 GMP-like assembly.
- **Integration role:** Non-VIS3 fallback implementation.
- **Risks/study notes:** Same symbol aliasing sensitivity as other generic wrappers.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/addmul_1-vis3.S`
- **Purpose:** VIS3 `__mpn_addmul_1_vis3` (vector * limb + accumulator vector).
- **Key config/symbols:** Uses `mulx/umulxhi` for 128-bit products, explicit carry propagation, two-limb unroll, `save/restore` frame.
- **Dependencies:** VIS3-capable SPARC64, calling convention with in/out regs.
- **Integration role:** Performance implementation for bignum add-multiply primitive.
- **Risks/study notes:** Multi-stage carry update is subtle; regression risk around final-limb carry return.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/addmul_1.c`
- **Purpose:** IFUNC resolver for `__mpn_addmul_1`.
- **Key config/symbols:** VIS3 hwcap check via `sparc_libm_ifunc`.
- **Dependencies:** gmp types/signatures and ifunc support headers.
- **Integration role:** Runtime selection between VIS3 and generic kernels.
- **Risks/study notes:** Resolver correctness depends on exact symbol linkage names.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/dl-symbol-redir-ifunc.h`
- **Purpose:** Loader/static-init symbol redirection for IFUNC-sensitive path.
- **Key config/symbols:** `asm ("memset = __memset_ultra1");`.
- **Dependencies:** Dynamic loader build path using this header.
- **Integration role:** Forces deterministic `memset` during early loader phase (before normal IFUNC flow is safe).
- **Risks/study notes:** Hard-binding to `ultra1` trades performance for bootstrap safety; typo in comment (“rediretion”) is cosmetic.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/ifunc-impl-list.c`
- **Purpose:** Enumerates IFUNC implementations for diagnostics/introspection (`__libc_ifunc_impl_list`).
- **Key config/symbols:** `IFUNC_IMPL`/`IFUNC_IMPL_ADD`; reads `GLRO(dl_hwcap)` and maps hwcap bits to symbol variants for `memcpy/mempcpy/memset/memmove`.
- **Dependencies:** `ifunc-impl-list.h`, loader globals, hwcap constants.
- **Integration role:** Central authoritative list expected to match actual selectors and compiled variants.
- **Risks/study notes:** Function currently `return 0;` (likely macro side effects expected); list skew vs headers/resolvers is high-risk.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/ifunc-memcpy.h`
- **Purpose:** Shared selector logic for `memcpy`/`mempcpy`.
- **Key config/symbols:** `IFUNC_SELECTOR(int hwcap)` priority: `ADP -> CRYPTO -> N2 -> BLKINIT -> ULTRA3 -> ULTRA1`.
- **Dependencies:** `ifunc-init.h`, `REDIRECT_NAME`, `OPTIMIZE(...)` macro framework.
- **Integration role:** Reused by `memcpy.c` and `mempcpy.c` for consistent dispatch policy.
- **Risks/study notes:** Ordering encodes performance assumptions; must stay synchronized with impl list.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/ifunc-memmove.h`
- **Purpose:** Shared selector for memmove family.
- **Key config/symbols:** Only two choices: `niagara7` when `HWCAP_SPARC_ADP`, else `ultra1`.
- **Dependencies:** ifunc macro infrastructure.
- **Integration role:** Simplified memmove dispatch compared to memcpy/memset.
- **Risks/study notes:** Narrow variant set means less tuning on intermediate CPUs.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/ifunc-memset.h`
- **Purpose:** Shared selector for memset.
- **Key config/symbols:** Priority: `ADP -> CRYPTO -> BLKINIT -> ULTRA1`.
- **Dependencies:** ifunc-init macros + optimized symbols.
- **Integration role:** Used by `memset.c`.
- **Risks/study notes:** Similar consistency requirement with `ifunc-impl-list.c`.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-memmove-niagara7.S`
- **Purpose:** Large combined Niagara7 implementation for `__memcpy_niagara7`, `__mempcpy_niagara7`, and `__memmove_niagara7`.
- **Key config/symbols:** Extensive size/alignment tiering; overlap-safe memmove backward path; BIS/ASI store-init paths (`ASI_STBI_P`, `ASI_STBIMRU_P`); thresholds (`SMALL_MAX`, `MED_MAX`, `ST_CHUNK`); VIS `faligndata` path for unaligned large copies.
- **Dependencies:** SPARC ASIs, prefetch hints, FPU state (`%fprs`) handling, libc-only compilation.
- **Integration role:** Top-tier fast path for ADP/M7-class CPUs; also shares logic for memcpy/memmove/mempcpy semantics.
- **Risks/study notes:** Extremely complex control flow and microarchitectural assumptions; high maintenance/test burden around overlap checks, membar placement, and FPU enable/restore correctness.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-niagara1.S`
- **Purpose:** Niagara1-tuned `memcpy/mempcpy`.
- **Key config/symbols:** Uses ASI block-init stores and alignment-specialized loops; multiple size classes (`<=16`, `16..64`, large block copy).
- **Dependencies:** SPARC ASIs (`ASI_BLK_INIT_QUAD_LDD_P`, `ASI_P`, `ASI_PNF`), `sysdep.h`.
- **Integration role:** Selected via `HWCAP_SPARC_BLKINIT` tier in memcpy selector.
- **Risks/study notes:** Correct `%asi` switching and aligned/unaligned transitions are critical.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-niagara2.S`
- **Purpose:** Niagara2-tuned `memcpy/mempcpy`.
- **Key config/symbols:** Heavy VIS/faligndata macroized pipelines (`FREG_FROB`, `FREG_LOAD_n`, `FREG_MOVE_n`), block copy with `ASI_BLK_P`, FPRS enter/exit wrappers.
- **Dependencies:** VIS/FPU instructions, ASI block ops, strong prefetching.
- **Integration role:** Chosen under `HWCAP_SPARC_N2`.
- **Risks/study notes:** Macro-heavy structure is hard to audit; FPU state preservation and alignment-case matrix deserve targeted study.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-niagara4.S`
- **Purpose:** Niagara4/T4-tuned `memcpy/mempcpy`.
- **Key config/symbols:** Distinct tiny/small/medium/large paths; optimized FPRS access (`FPU_ENTER` comment notes high ASR cost); uses store-init loops and unaligned VIS path.
- **Dependencies:** ASI block-init ops, VIS alignment ops, prefetch strategy.
- **Integration role:** Selected under `HWCAP_SPARC_CRYPTO`.
- **Risks/study notes:** Performance-sensitive heuristics and split aligned/unaligned paths can regress subtly.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-ultra1.S`
- **Purpose:** Default/fallback SPARC64 memcpy/mempcpy variant wrapper.
- **Key config/symbols:** Renames `memcpy`, `__memcpy_large`, `__mempcpy` to ultra1 symbols and includes base `memcpy.S`; suppresses usual alias/hide macros.
- **Dependencies:** `sysdeps/sparc/sparc64/memcpy.S`.
- **Integration role:** Final fallback target in selectors.
- **Risks/study notes:** Relies on macro hygiene to avoid duplicate symbol/alias generation.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy-ultra3.S`
- **Purpose:** UltraSPARC-III optimized memcpy/mempcpy.
- **Key config/symbols:** Large-copy VIS block path with `stda ... ASI_BLK_P`; careful notes on only low FPU regs and no out-of-bounds prefetching.
- **Dependencies:** VIS, FPRS toggling, SPARC block-store ASI.
- **Integration role:** Mid-tier fallback (`HWCAP_SPARC_ULTRA3`) before ultra1.
- **Risks/study notes:** Tail-copy code carefully avoids reading past source; this invariant is key in auditing.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memcpy.c`
- **Purpose:** IFUNC redirector for public `memcpy`.
- **Key config/symbols:** Temporary `#define memcpy __redirect_memcpy`, includes `ifunc-memcpy.h`, then `sparc_libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`, `<sparc-ifunc.h>`, selector header.
- **Integration role:** Binds user-facing symbol to runtime-selected backend.
- **Risks/study notes:** Depends on consistent macro protocol across libc IFUNC helpers.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memmove-ultra1.S`
- **Purpose:** Wrapper mapping `memmove` to `__memmove_ultra1` using base memmove source.
- **Key config/symbols:** Macro override + include of base `memmove.S`.
- **Dependencies:** `sysdeps/sparc/sparc64/memmove.S`.
- **Integration role:** Default memmove fallback for non-ADP CPUs.
- **Risks/study notes:** Very thin; main risk is symbol-rename mismatch.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memmove.c`
- **Purpose:** IFUNC redirector for `memmove`.
- **Key config/symbols:** Uses `ifunc-memmove.h` selector and `sparc_libc_ifunc_redirected`.
- **Dependencies:** `<string.h>`, `<sparc-ifunc.h>`.
- **Integration role:** Runtime dispatch between `niagara7` and `ultra1`.
- **Risks/study notes:** Limited variant set makes selector simple but less granular.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/mempcpy.c`
- **Purpose:** IFUNC redirector for internal/public `mempcpy`.
- **Key config/symbols:** Redirects both `mempcpy` and `__mempcpy`, uses `ifunc-memcpy.h`; sets `NO_MEMPCPY_STPCPY_REDIRECT`; emits weak alias.
- **Dependencies:** string header internals and sparc-ifunc macros.
- **Integration role:** Reuses memcpy selector for mempcpy family.
- **Risks/study notes:** Multiple redirected symbol names increase alias/linkage fragility.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memset-niagara1.S`
- **Purpose:** Niagara1-optimized memset.
- **Key config/symbols:** Byte pattern expansion to 64-bit fill value; switches `%asi` between normal and block-init modes; large 256-byte unrolled loops.
- **Dependencies:** ASI constants and privileged store variants.
- **Integration role:** `HWCAP_SPARC_BLKINIT` memset backend.
- **Risks/study notes:** `%asi` mode transitions and large unrolled sections are correctness/maintainability hotspots.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memset-niagara4.S`
- **Purpose:** Niagara4 memset implementation.
- **Key config/symbols:** Distinguishes zero/non-zero bulk loops; uses `ASI_BLK_INIT_QUAD_LDD_P`; medium/tiny fallbacks.
- **Dependencies:** SPARC64 ASI store-init semantics.
- **Integration role:** `HWCAP_SPARC_CRYPTO` memset backend.
- **Risks/study notes:** Non-zero loop has custom interleaving pattern; verify boundary math and post-loop memory barriers.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memset-niagara7.S`
- **Purpose:** Niagara7/M7 high-performance memset.
- **Key config/symbols:** Documented algorithm with thresholds `MIN_LOOP`, `MIN_ZERO`, `ST_CHUNK`; specialized BIS pipelines for zero vs non-zero fills; required `membar #StoreStore`.
- **Dependencies:** ASI MRU/LRU block-init variants (`ASI_STBIMRU_P`, `ASI_STBI_P`), SPARC store ordering.
- **Integration role:** Top-tier memset for `HWCAP_SPARC_ADP`.
- **Risks/study notes:** Microarchitectural tuning is complex; wrong barrier/ASI usage can cause hard-to-diagnose memory ordering issues.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memset-ultra1.S`
- **Purpose:** Default memset wrapper producing `__memset_ultra1` from base source.
- **Key config/symbols:** Macro overrides around include of base `memset.S`; hides normal alias macros.
- **Dependencies:** `sysdeps/sparc/sparc64/memset.S`.
- **Integration role:** universal fallback and also referenced by loader redirection header.
- **Risks/study notes:** Critical baseline path for both normal fallback and early-loader usage.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/memset.c`
- **Purpose:** IFUNC redirector for public `memset`.
- **Key config/symbols:** Uses `ifunc-memset.h` selector with `sparc_libc_ifunc_redirected`.
- **Dependencies:** string header and sparc-ifunc framework.
- **Integration role:** Runtime dispatch glue for memset variants.
- **Risks/study notes:** Must stay synchronized with selector priorities and impl list.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/mul_1-generic.S`
- **Purpose:** Generic alias wrapper for `__mpn_mul_1_generic`.
- **Key config/symbols:** Macro rename + include base `mul_1.S`.
- **Dependencies:** Base SPARC64 limb multiply routine.
- **Integration role:** Non-VIS3 fallback in bigint multiply-by-limb.
- **Risks/study notes:** Minimal logic; symbol mapping is the main concern.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/mul_1-vis3.S`
- **Purpose:** VIS3-optimized `__mpn_mul_1_vis3`.
- **Key config/symbols:** Two-limb unroll, `mulx/umulxhi`, carry chain with `addcc/addxc`, returns final carry in `%o0`.
- **Dependencies:** VIS3-capable SPARC64.
- **Integration role:** Fast bignum primitive for math/stdlib internal multiprecision.
- **Risks/study notes:** Arithmetic carry propagation correctness is central.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/mul_1.c`
- **Purpose:** IFUNC resolver for `__mpn_mul_1`.
- **Key config/symbols:** `HWCAP_SPARC_VIS3` gate via `sparc_libm_ifunc`.
- **Dependencies:** gmp function prototypes and sparc-ifunc.
- **Integration role:** Runtime choose VIS3 vs generic.
- **Risks/study notes:** Straightforward resolver; mainly linkage consistency.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/rtld-memcpy.c`
- **Purpose:** Reuses parent `rtld-memcpy.c` in multiarch directory.
- **Key config/symbols:** single include indirection.
- **Dependencies:** `../rtld-memcpy.c`.
- **Integration role:** Ensures rtld build picks the intended memcpy support unit.
- **Risks/study notes:** Include-path coupling to directory layout.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/rtld-memmove.c`
- **Purpose:** Reuses base SPARC64 rtld memmove source.
- **Key config/symbols:** includes `<sysdeps/sparc/sparc64/rtld-memmove.c>`.
- **Dependencies:** Base rtld memmove implementation.
- **Integration role:** Loader-safe memmove path in multiarch tree.
- **Risks/study notes:** Path-level indirection only; low logic risk.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/rtld-memset.c`
- **Purpose:** Reuses parent `rtld-memset.c`.
- **Key config/symbols:** single include.
- **Dependencies:** `../rtld-memset.c`.
- **Integration role:** Loader-time memset support.
- **Risks/study notes:** Same include layout sensitivity as rtld memcpy.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/sub_n-generic.S`
- **Purpose:** Generic alias wrapper for `__mpn_sub_n_generic`.
- **Key config/symbols:** Macro rename then include base `sub_n.S`.
- **Dependencies:** Base subtraction primitive.
- **Integration role:** Fallback bigint subtraction kernel.
- **Risks/study notes:** Wrapper-only; symbol naming integrity matters.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/sub_n-vis3.S`
- **Purpose:** VIS3-optimized `__mpn_sub_n_vis3` for limb-vector subtraction.
- **Key config/symbols:** Uses ones’-complement plus `addxccc` to implement subtract with borrow; returns borrow flag via `movcc`.
- **Dependencies:** SPARC condition code behavior and VIS3-level ops.
- **Integration role:** Fast subtract primitive under VIS3.
- **Risks/study notes:** Borrow semantics are subtle; final return convention must match GMP expectations.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/sub_n.c`
- **Purpose:** IFUNC resolver for `__mpn_sub_n`.
- **Key config/symbols:** VIS3 hwcap conditional in `sparc_libm_ifunc`.
- **Dependencies:** gmp + sparc-ifunc.
- **Integration role:** Runtime binding for subtraction primitive.
- **Risks/study notes:** Low complexity; symbol consistency required.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/submul_1-generic.S`
- **Purpose:** Generic alias wrapper for `__mpn_submul_1_generic`.
- **Key config/symbols:** Macro rename + include base `submul_1.S`.
- **Dependencies:** Base SPARC64 routine.
- **Integration role:** Fallback for subtract-multiply limb kernel.
- **Risks/study notes:** Wrapper-only risk profile.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/submul_1-vis3.S`
- **Purpose:** VIS3 `__mpn_submul_1_vis3` (vector * limb subtract into accumulator).
- **Key config/symbols:** `mulx/umulxhi` plus subtract/carry chain, two-limb unroll, stack frame with local regs, return carry/borrow in `%o0`.
- **Dependencies:** VIS3, SPARC calling convention.
- **Integration role:** Accelerated bignum submul primitive.
- **Risks/study notes:** Mixed multiply/high-word and borrow propagation path is error-prone; tail path should be studied with odd limb counts.

### FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/multiarch/submul_1.c`
- **Purpose:** IFUNC resolver for `__mpn_submul_1`.
- **Key config/symbols:** `HWCAP_SPARC_VIS3` selects VIS3 implementation.
- **Dependencies:** gmp prototype types and sparc-ifunc macros.
- **Integration role:** Runtime dispatch for submul primitive.
- **Risks/study notes:** Straightforward; linkage and hidden-symbol visibility are key.

