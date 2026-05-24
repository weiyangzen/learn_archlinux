# Research: sources/virtualization-containers/qemu/target/ppc/translate/processor-ctrl-impl.c.inc

Source group: `group-036749-7a49be5b8f3c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/ppc/translate/bhrb-impl.c.inc`
- **Purpose:** Implements decode/translation stubs for BHRB instructions (`MFBHRBE`, `CLRBHRB`), with host-build gating.
- **Important symbols/config:** `trans_MFBHRBE`, `trans_CLRBHRB`, `REQUIRE_INSNS_FLAGS2(ctx, ISA207S)`, compile guards `TARGET_PPC64 && !CONFIG_USER_ONLY`.
- **Dependencies:** TCG constants (`tcg_constant_i32`), helper calls (`gen_helper_mfbhrbe`, `gen_helper_clrbhrb`), invalid path (`gen_invalid`).
- **Integration role:** Small ISA feature hook in PPC translator; dispatches privileged/system behavior into helpers when supported, otherwise marks opcode invalid.
- **Risks:** Behavior differs by build target and user/system mode; easy to miss if testing only one build flavor.
- **Study notes:** Pair with helper implementations to confirm side effects on guest state and privilege/exceptions.

## `sources/virtualization-containers/qemu/target/ppc/translate/branch-impl.c.inc`
- **Purpose:** Handles `RFEBB` translation (return-from-event-based branch behavior).
- **Important symbols/config:** `trans_RFEBB`, `ISA207S` requirement, `translator_io_start`, `gen_update_branch_history(...BHRB_TYPE_NORECORD)`, `ctx->base.is_jmp = DISAS_CHAIN`.
- **Dependencies:** Branch history infra, `gen_helper_rfebb`, PPC64/system-mode compile gating.
- **Integration role:** Control-flow instruction that explicitly updates branch-history state and terminates TB via chained jump semantics.
- **Risks:** Wrong `is_jmp` mode would break control-flow linking; history update ordering matters.
- **Study notes:** Verify with broader branch decoder and helper exception/return semantics.

## `sources/virtualization-containers/qemu/target/ppc/translate/dfp-impl.c.inc`
- **Purpose:** Bulk translation of Decimal Floating Point instructions via macro-generated translators.
- **Important symbols/config:** `gen_fprp_ptr`, macro families (`TRANS_DFP_*`), feature gates `DFP`, `REQUIRE_FPU`, occasional `REQUIRE_VECTOR`.
- **Dependencies:** CPUPPCState VSR layout (`vsr[reg].u64[0]`), many `gen_helper_*` DFP helpers, CR1 update path (`gen_set_cr1_from_fpscr`).
- **Integration role:** High-coverage DFP frontend; normalizes operand extraction and helper invocation patterns for dozens of opcodes.
- **Risks:** Heavy macro expansion can hide per-op mismatches (field names, signedness, immediate routing); mixed scalar/vector DFP paths (`DCFFIXQQ`, `DCTFIXQQ`) are easy regression points.
- **Study notes:** Audit generated translators for consistent `rc` handling and verify helper signatures match macro argument conventions.

## `sources/virtualization-containers/qemu/target/ppc/translate/fixedpoint-impl.c.inc`
- **Purpose:** Core fixed-point translator: integer load/store, compare, arithmetic, logical ops, traps, selection, modern ISA300/310 additions, and hash/TLB-adjacent behaviors.
- **Important symbols/config:** Central helpers `do_ldst*`, `do_cmp_*`, `gen_op_arith_*`, `TRANS/TRANS64/TRANS_FLAGS2`; pervasive gates (`REQUIRE_64BIT`, `REQUIRE_INSNS_FLAGS2`, `REQUIRE_SV/HV`).
- **Dependencies:** TCG memory ops (`tcg_gen_qemu_ld/st_*`), arithmetic helpers (`gen_helper_DIVWE*`, etc.), CR/XER/OV/CA state variables, effective address helpers (`do_ea_calc`, `resolve_PLS_D`).
- **Integration role:** Main integer ISA translation layer; bridges decoded args to TCG IR while enforcing ISA-version and privilege constraints.
- **Risks:** Large surface area + mixed ISA generations; special-case behavior (endianness in quadword ops, BookE CMP invalid forms, OR-as-priority hint/pause semantics) is subtle and regression-prone.
- **Study notes:** Good entry points are `do_ldst`, compare logic (`do_cmp_X/D`), and overflow/carry pipelines (`gen_op_arith_add/subf`) to understand state flag propagation.

## `sources/virtualization-containers/qemu/target/ppc/translate/fp-impl.c.inc`
- **Purpose:** Standard FPU translation including arithmetic, conversion, compare, move/sign ops, FPSCR/CR1 control, and FP load/store forms.
- **Important symbols/config:** `gen_reset_fpstatus`, `gen_compute_fprf_float64`, `gen_set_cr1_from_fpscr`, helper wrappers (`do_helper_ab/ac/acb`, `do_round_convert`), FPSCR mutators (`gen_mcrfs`, `gen_mtfs*`).
- **Dependencies:** FPR accessor helpers (`get_fpr`, `set_fpr`), numerous `gen_helper_*` FP helpers, memory-access helpers for FP loads/stores, feature bits (`FLOAT`, `FLOAT_EXT`, `FP_CVT_*`).
- **Integration role:** Canonical scalar FP frontend used by decoder registration in `fp-ops.c.inc`; manages exception/status sequencing around helper calls.
- **Risks:** Ordering of `reset/check status` and CR1/FPSCR updates is correctness-critical; comments note intentional non-IEEE side behavior for some move ops (no NaN/status updates).
- **Study notes:** Track one instruction end-to-end (e.g., `FADD`, `FCTID`, `MFFSCRN`) to internalize status-flow and mask handling.

## `sources/virtualization-containers/qemu/target/ppc/translate/fp-ops.c.inc`
- **Purpose:** Opcode table entries wiring FP opcodes to translator handlers.
- **Important symbols/config:** `GEN_HANDLER_E`, `GEN_HANDLER`, local `GEN_STXF` macro expansion; feature masks (`PPC2_BOOKE206`, `PPC2_ISA205`, etc.).
- **Dependencies:** Handler functions defined in FP implementation files (`gen_lfdepx`, `gen_mtfsf`, etc.) and decode framework macros.
- **Integration role:** Declarative decode map layer; connects binary opcode patterns to translation functions.
- **Risks:** Mask/opcode mismatches here cause silent wrong-dispatch despite correct implementation code.
- **Study notes:** Cross-check entries against function names in `fp-impl.c.inc` when debugging decode misses.

## `sources/virtualization-containers/qemu/target/ppc/translate/misc-impl.c.inc`
- **Purpose:** Miscellaneous translation for memory barriers (`SYNC`, `EIEIO`) and `ATTN`.
- **Important symbols/config:** `trans_SYNC`, `trans_EIEIO`, `trans_ATTN`; barrier synthesis via `TCGBar`/`tcg_gen_mb`; ISA310 handling of `L`/`SC`.
- **Dependencies:** CPU feature flags (`PPC_MEM_SYNC`, `PPC_BOOKE`, `PPC2_ISA300/310`), TLB flush hook (`gen_check_tlb_flush`), optional helper `gen_helper_attn`.
- **Integration role:** Enforces architecture memory-ordering semantics in TCG IR and privilege/variant behavior across BookE/BookS generations.
- **Risks:** Barrier over/under-serialization impacts guest memory model correctness; special POWER9 hint bit path may be easily broken.
- **Study notes:** Validate barrier mapping choices against architecture docs if memory-order bugs appear.

## `sources/virtualization-containers/qemu/target/ppc/translate/ppe-impl.c.inc`
- **Purpose:** Implements IBM PPE-specific instructions (context load/store sequences, PPE vector-pair loads/stores, compare-and-branch variants, 64-bit pair shifts/rotates).
- **Important symbols/config:** PPE validity bitmaps (`vdr_is_valid`, `ppe_gpr_is_valid`), guard macros (`CHECK_VDR`, `CHECK_PPE_GPR`, `CHECK_PPE_LEVEL`), `is_ppe(ctx)`.
- **Dependencies:** PPE SPRs (`SPR_PPE42_EDR`, `SPR_SRR0/1`, `SPR_SPRG0`), TCG 64-bit pack/unpack ops, standard branch/CR helpers.
- **Integration role:** Adds non-generic ISA extensions with strict register-class constraints; heavily stateful save/restore flows.
- **Risks:** Complex register-pair mapping (`VDR_PAIR_REG`) and manual frame-layout sequencing are high-risk for off-by-one/ordering bugs.
- **Study notes:** Map each multiword memory transaction in `LCXU/STCXU` against expected PPE architectural stack frame layout.

## `sources/virtualization-containers/qemu/target/ppc/translate/processor-ctrl-impl.c.inc`
- **Purpose:** Processor-control messaging instructions (`MSGCLR/MSGSND`, plus `...P`, `MSGSYNC`).
- **Important symbols/config:** ISA fallback logic (`ISA207S` vs `PRCNTL`), privilege checks (`REQUIRE_HV`, `REQUIRE_SV`, `REQUIRE_64BIT`), Book3S-vs-generic helper routing.
- **Dependencies:** Non-user-mode helpers (`gen_helper_book3s_msg*`, `gen_helper_msg*`), architecture classifier `is_book3s_arch2x`.
- **Integration role:** Hypervisor/system control path in translator; primarily helper-dispatch wrappers with strict gating.
- **Risks:** Privilege matrix is nuanced (HV vs SV, ISA version); helper split can diverge behavior across machine classes.
- **Study notes:** Confirm expected exception class for each privilege failure in tests.

## `sources/virtualization-containers/qemu/target/ppc/translate/spe-impl.c.inc`
- **Purpose:** Major SPE translation unit: integer/vector-style SPE ops, SPE load/store formats, SPE scalar/vector FP ops, and opcode-dual behavior via `Rc`.
- **Important symbols/config:** `ctx->spe_enabled` checks, `cpu_gpr`/`cpu_gprh` paired-lane model, macro generators (`GEN_SPE`, `GEN_SPEOP_*`, `GEN_SPEFPUOP_*`), many inline helpers.
- **Dependencies:** TCG lane ops, SPE-specific helpers (`gen_helper_*`), decode field extractors (`rA/rB/rD/Rc`), memory helpers.
- **Integration role:** Execution backend for SPE opcodes registered in `spe-ops.c.inc`; implements both functional semantics and exception behavior.
- **Risks:** Enormous macroized surface with dual-meaning opcodes and high/low lane coupling; copy/paste-style patterns can hide subtle lane/order bugs.
- **Study notes:** Start with one family (e.g., `ev*` logical/arithmetic, then `ef*` FP conversions) and verify lane mapping consistency (`gpr` vs `gprh`).

## `sources/virtualization-containers/qemu/target/ppc/translate/spe-ops.c.inc`
- **Purpose:** SPE opcode registration table mapping bit patterns to dual handlers and load/store handlers.
- **Important symbols/config:** `GEN_HANDLER2(evsel*)`, `GEN_SPE -> GEN_OPCODE_DUAL`, `GEN_SPEOP_LDST -> GEN_HANDLER`.
- **Dependencies:** Translator functions in `spe-impl.c.inc`, feature classes (`PPC_SPE`, `PPC_SPE_SINGLE`, `PPC_SPE_DOUBLE`).
- **Integration role:** Decode glue for SPE; ensures Rc-selected dual semantics are discoverable by decoder.
- **Risks:** Any opcode/mask drift from implementation expectations produces wrong opcode dispatch with hard-to-debug symptoms.
- **Study notes:** Keep this synchronized with macro-generated implementation lists in `spe-impl.c.inc`.

## `sources/virtualization-containers/qemu/target/ppc/translate/storage-ctrl-impl.c.inc`
- **Purpose:** Storage/MMU control instruction translation: SLB operations and TLB invalidation (`TLBIE/TLBIEL`) with ISA-version-aware field handling.
- **Important symbols/config:** `trans_SLB*`, `do_tlbie`, include `mmu-book3s-v3.h`, privilege and mode checks (`REQUIRE_SV`, `ctx->pr/hv/hr/gtse`), ISA3.0 reserved-field normalization.
- **Dependencies:** MMU helpers (`gen_helper_SLB*`, `gen_helper_tlbie*`), `gen_check_tlb_flush`, `tlb_need_flush` flag updates in `CPUPPCState`.
- **Integration role:** Critical virtualization/MMU control path; some operations force TB exit/update (`DISAS_EXIT_UPDATE`) for async global flush correctness.
- **Risks:** Privilege logic is complex and architecture-dependent; wrong handling can break isolation or TLB coherence.
- **Study notes:** Trace `do_tlbie` branches for (pre-ISA300 vs ISA300+, local vs global, narrow vs 64-bit) to build a concise decision matrix.

