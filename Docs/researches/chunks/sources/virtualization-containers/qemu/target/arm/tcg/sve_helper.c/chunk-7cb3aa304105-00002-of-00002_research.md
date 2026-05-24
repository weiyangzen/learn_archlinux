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

