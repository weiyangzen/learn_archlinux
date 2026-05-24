## `sources/virtualization-containers/qemu/target/arm/tcg/sve_helper.c` (CHUNK 1/2, bytes 0–262144)

**Purpose**
- Implements a large portion of ARM SVE/SVE2/SVE2.1/SME TCG helper routines in QEMU.
- Covers predicate logic, integer/vector ALU ops, FP ops/conversions/reductions, lane/permute/zip/uzp/trn helpers, and a major contiguous predicated load/store pipeline with fault/watchpoint/MTE handling.

**Important symbols and configuration**
- Core descriptor decoders: `simd_oprsz(desc)`, `simd_data(desc)`, `FIELD_EX32(... PREDDESC ...)`.
- Predicate flag logic: `iter_predtest_fwd`, `iter_predtest_bwd`, `PREDTEST_INIT`.
- Macro-generated helper families (key design pattern):
- `DO_ZPZZ`, `DO_ZPZ`, `DO_ZPZI`, `DO_ZZZ_TB`, `DO_ZZXW`, `DO_VPZ`, `DO_REDUCE`, etc. generate many typed/width variants.
- Extensive naming convention: `sve_*` (SVE), `sve2_*`, `sve2p1_*`, `sme_*`.
- Feature/config gates:
- `CONFIG_USER_ONLY` changes page probing and page attribute sources.
- Endianness-sensitive handling via `H1/H1_2/H1_4/H1_8` and `swap_memmove/swap_memzero`.
- MTE behavior via `tbi_check`, `tcma_check`, `mte_check`, tagged-page checks.

**Dependencies**
- CPU/emulation internals: `cpu.h`, `internals.h`, `helper*.h`, `vec_internal.h`, `sve_ldst_internal.h`.
- TCG/memory: `cpu-ldst.h`, `probe.h`, `helper-retaddr.h`, TLB/page headers.
- Softfloat: `fpu/softfloat.h` plus many scalar FP helpers.
- Relies heavily on shared bit/utility helpers: `extract32/64`, `deposit32`, `ctz/clz/ctpop`, `pow2floor`, saturating helpers, etc.

**Integration role**
- This file is the execution backend for decoded SVE/SVE2 ops when TCG runs translated ARM code.
- Translation layer encodes operation metadata into `desc`; helpers decode and execute lane-wise semantics.
- Load/store path integrates with MMU/TLB/probe/watchpoint/MTE machinery and fault model (`FAULT_ALL`, `FAULT_FIRST`, `FAULT_NO`).
- `set_helper_retaddr/clear_helper_retaddr` mark fault-attribution windows for memory access correctness (especially user-mode races).

**Risks and subtle points**
- Macro-heavy code is powerful but hard to audit; semantic bugs can replicate across many generated helpers.
- Endianness and in-place overlap are recurring hazards; code has explicit overlap scratch handling in many places.
- C UB avoidance is explicitly handled for division and edge saturating cases; similar care is needed for any new arithmetic helpers.
- FP/AH mode behavior is subtle (NaN/sign handling differences); easy regression area.
- No-fault/first-fault load behavior is intentionally conservative for cross-page/MMIO/watchpoint cases; behavior is architecturally permitted but nuanced.
- Predication mask expansion/compression (`expand_bits`, `compress_bits`) and predicate zip/uzp/trn logic are correctness-critical and nontrivial.

**Study notes**
- Best way to navigate: group by macro family first, then inspect one concrete instantiation per family.
- For memory ops, follow this chain: `sve_*ld*` wrapper → `sve_ldN_r`/`sve_ldnfff1_r` → `sve_cont_ldst_*` helpers.
- Validate tricky paths with targeted tests:
- first-fault/no-fault across page boundary,
- split-element cases,
- MMIO/watchpoint interactions,
- MTE-tagged page behavior,
- AH-mode FP edge cases (NaN/sign-preservation).
- This chunk ends mid-definition of `sve_stN_r_mte`; remaining store wrappers/related logic are likely in chunk 2.
