# Research: sources/virtualization-containers/qemu/target/arm/tcg/sve_helper.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/virtualization-containers/qemu/target/arm/tcg/sve_helper.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/sve_helper.c/chunk-7cb3aa304105-00001-of-00002_research.md` |
| 2 | 262144-322212 | `Docs/researches/chunks/sources/virtualization-containers/qemu/target/arm/tcg/sve_helper.c/chunk-7cb3aa304105-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7cb3aa304105-00001-of-00002`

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

### Chunk 2: `chunk-7cb3aa304105-00002-of-00002`

## `sve_helper.c` (chunk `7cb3aa304105-00002-of-00002`) research notes

### Purpose
This chunk implements a large portion of AArch64 SVE/SVE2/SVE2.1 TCG helpers for:
- Predicated vector memory operations (indexed gather/scatter loads/stores, including first-fault variants).
- MTE-aware memory access behavior.
- SVE2/SVE2.1 data-processing helpers (bitwise ternary ops, match/histogram ops, XAR, FMMLA, FCVT narrow/widen top-half, predicate extract).

### Important symbols and configuration
- `sve_stN_r_mte`: wraps multi-register store path with early MTE suppression via `tbi_check`/`tcma_check`.
- Macro families generating many ABI-visible helpers:
- `DO_STN_1`, `DO_STN_2` for `sve_st{N}*` variants (+ `_mte`).
- `DO_LD1_ZPZ_S/D/Q` and `DO_ST1_ZPZ_S/D/Q` for indexed gather/scatter.
- `DO_LDFF1_ZPZ_S/D` for first-fault indexed gather loads.
- `DO_LD1_2`, `DO_ST1_2` for SVE2.1 consecutive-register LE/BE variants.
- Core indexed offset extractors:
- `off_zsu_s`, `off_zss_s`, `off_zsu_d`, `off_zss_d`, `off_zd_d`.
- Core engines:
- `sve_ld1_z`, `sve_ldff1_z`, `sve_st1_z`.
- `sve2p1_ld1_c`, `sve2p1_st1_c` with `sve2p1_cont_ldst_elements`.
- Descriptor-driven behavior:
- `desc >> 32` carries `mtedesc`.
- `simd_oprsz(desc)`, `simd_data(desc)` set vector length and scaling.
- Page/TLB path split:
- Fast path uses `host_fn` with probed host pointer.
- Slow/exception/MMIO path uses `tlb_fn`.

### Dependencies and external contracts
- MMU/TLB and fault machinery: `sve_probe_page`, `sve_cont_ldst_pages`, `record_fault`, TLB flags (`TLB_MMIO`, `TLB_WATCHPOINT`, `TLB_INVALID_MASK`).
- MTE: `mte_check`, `mte_probe`, `tbi_check`, `tcma_check`, `allocation_tag_from_addr`.
- Debug/watchpoints: `cpu_check_watchpoint`, `cpu_watchpoint_address_matches`.
- Predicate iteration/layout helpers: `find_next_active`, `decode_counter`, `pred_esz_masks`, `iter_predtest_fwd`, `do_whilel`, `do_whileg`.
- Floating-point helpers: `float32_*`, `float64_*`, `sve_f16_to_f32`, `sve_f32_to_f16`, `float32_to_bfloat16`.
- Requires correct endian/element-layout macros (`H1_*`, `H4`, etc.) and `set_helper_retaddr` discipline around direct host accesses.

### Integration role
- This is the execution back-end that translated SVE/SVE2 instructions call at runtime.
- Provides both architectural correctness paths (fault ordering, first-fault semantics, predicate masking, MTE/watchpoints) and optimized RAM fast paths.
- Serves as a combinatorial helper generator: decode/translator can select precise helper symbol per element width, sign/zero extension, endian, register-count, and MTE enablement.

### Risks and tricky areas
- Explicit TODOs in `_mte` wrappers: indexed 32-bit offset cases may allow further TBI/TCMA pre-filtering; current logic may be conservative/less optimized.
- Fault-order sensitivity:
- `sve_ld1_z` defers writeback via scratch copy to preserve exception behavior.
- `sve_st1_z` does two-pass probe/store; MMIO can still trigger unavoidable `SyncExternal`.
- Cross-page element handling is subtle (`in_page < msize`, split-element logic in `sve2p1_cont_ldst_elements`).
- Alias hazards are partially mitigated (`vd == vm` in first-fault load, `d==n/m` scratch in histogram helpers); similar patterns must be preserved in future edits.
- Performance hotspots:
- Per-element MTE checks in `sve2p1_cont_ldst_mte_check` noted as suboptimal (granule-level optimization TODO).
- Heavy macro expansion increases maintenance/debugging complexity and risk of inconsistent parameterization.

### Study notes
- Read `sve_ld1_z`, `sve_ldff1_z`, `sve_st1_z` first; most generated helpers are thin wrappers around them.
- For SVE2.1 consecutive loads/stores, focus on `sve2p1_cont_ldst_elements` to understand page split math and active-range derivation.
- Keep a mental model of three execution tiers: pure host RAM fast path, split-page slow path, MMIO TLB path.
- Verify architectural intent by tracking where zeroing happens:
- full false predicate zeroing (`sve_ldff1_z`, `sve2p1_ld1_c`),
- post-fault zeroing (`swap_memzero` + `record_fault`),
- no-op on fully false store predicates.
