# Research: sources/virtualization-containers/qemu/target/arm/tcg/sve_ldst_internal.h

Source group: `group-036691-f33a0b7896d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/sve.decode`
- **Purpose:** Declarative decode specification for AArch64 SVE/SVE2/SVE2.1/SVE2p1 instructions, consumed by `scripts/decodetree.py`.
- **Important symbols/config:** `%...` named bitfield extractors (many with transform helpers like `tszimm_*`, `expand_imm_*`, `msz_dtype`), `&...` argument attribute sets, `@...` reusable instruction formats, and large mnemonic pattern blocks grouped by architecture chapter.
- **Dependencies:** Relies on decodetree helper functions (`plus_1`, `times_2`, `tszimm_esz`, etc.) and downstream translator handlers generated/linked from AArch64 TCG decode/translate code.
- **Integration role:** Front door for SVE opcode recognition; determines operand extraction/aliasing before execution helpers in translator/gvec code.
- **Risks:** Heavy overlap and alias space (ordering-sensitive); many architectural constraints are comments plus translator checks (e.g., `esz` restrictions), so decode-only edits can introduce silent behavioral mismatches.
- **Study notes:** Trace an opcode path as `pattern -> @format -> &argset -> generated arg struct -> trans_* handler`; pay special attention to `MOVPRFX`-propagated operands via `%reg_movprfx`.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/sve_ldst_internal.h`
- **Purpose:** Internal SVE load/store helper declarations and macro-generated inline primitives for host and TLB-backed element accesses.
- **Important symbols/config:** `DO_LD_*`/`DO_ST_*` macro families generate many `sve_ld1*`/`sve_st1*` helpers; `SVEHostPage`, `SVEContLdSt`, `SVEContFault` model page probing and contiguous predicated operations; explicit 128-bit `qq` endian-aware helpers.
- **Dependencies:** `accel/tcg/cpu-ldst.h`, `CPUARMState`, host-endian/target-endian load-store helpers, user/system build split via `CONFIG_USER_ONLY`.
- **Integration role:** Shared substrate used by SVE contiguous/gather/scatter translators and runtime helpers to execute memory ops with correct page-split, watchpoint, and MTE behavior.
- **Risks:** Explicit non-atomicity note for 128-bit operations; subtle endian/layout assumptions for `ARMVectorReg`; correctness depends on page split bookkeeping (`mem_off_*`, `reg_off_*`) staying consistent with translator expectations.
- **Study notes:** Read macro expansions as naming grammar (`ld1bhu`, `st1sd_le`, etc.), then follow `sve_cont_ldst_elements/pages/watchpoints/mte_check` call chain for real execution flow.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/t16.decode`
- **Purpose:** Thumb-1 (16-bit) decode tree specification for AArch32 TCG.
- **Important symbols/config:** `&... !extern` argument schemas shared with translator; `%s !function=t16_setflags` drives IT-block-aware flag setting; compact `@...` templates encode common register/immediate forms.
- **Dependencies:** `scripts/decodetree.py`, decode helper functions (`times_2`, `times_4`, `t16_push_list`, `t16_pop_list`), and translator `trans_*` implementations.
- **Integration role:** Determines Thumb-1 instruction classification and operand extraction before emission in A32 translation.
- **Risks:** Overlap handling is structural (brace groups/order); reserved-hint spaces intentionally decode as `NOP`; BL/BLX split handling depends on external `thumb_insn_is_16bit()` gating.
- **Study notes:** Review grouped alternatives for architecturally overlapping encodings (`CPS`, hints, conditional branches) to understand precedence.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/t32.decode`
- **Purpose:** Thumb-2 (32-bit) decode tree with ARMv7/ARMv8/M-profile extensions including MVE overlaps.
- **Important symbols/config:** Extensive shared arg schemas (`&s_rrr_shi`, `&ldst_*`, `&mcr*`, `&strex/ldrex`), immediate expansion helpers (`t32_expandimm_*`, `t32_branch24`), and overlap-aware grouped patterns.
- **Dependencies:** `scripts/decodetree.py`, many decode helper functions, and translator handlers for ALU, memory, control, coprocessor, and MVE instructions.
- **Integration role:** Primary Thumb-2 decode source feeding A32 translator; also handles nuanced architectural aliases/hints/UNDEF regions.
- **Risks:** Very high overlap density (e.g., PLD/PLI/NOP vs loads, MVE shift encodings vs MOV/ORR) makes ordering critical; feature-gated instructions rely on translator checks for final legality.
- **Study notes:** Start with major blocks (`data-processing`, `load/store`, `branches`) and map each `@template` to emitted operand fields before diving into extension-specific groups.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/tlb-insns.c`
- **Purpose:** Implements TLBI system-register write behaviors and registers CP-reg descriptors for AArch32/AArch64 TLB maintenance instructions.
- **Important symbols/config:** Trap filters `access_ttlb/access_ttlbis/access_ttlbos`; broadcast policy via `tlb_force_broadcast()` (`HCR_FB`); large `ARMCPRegInfo` tables by feature level (`v7`, `v8`, `EL2/EL3`, range, OS, RME).
- **Dependencies:** TLB core APIs (`tlb_flush*`), CP register framework (`define_arm_cp_regs`), virtualization/security state helpers (`arm_hcr_el2_eff`, `aa64_va_parameters`, mmu index masks).
- **Integration role:** Architectural TLBI instruction semantics bridge: converts sysreg writes into concrete local/global/per-regime TLB invalidation operations.
- **Risks:** Many ops intentionally collapsed to broader flush behavior (performance and precision tradeoff); range decode (`tlbi_aa64_get_range`) can silently no-op on invalid granule; feature gating errors could expose/omit privileged registers.
- **Study notes:** Follow `define_tlb_insn_regs()` for registration conditions, then inspect representative handlers (`tlbi_aa64_vae1_write`, `do_rvae_write`) for regime/mask/bit-width logic.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/tlb_helper.c`
- **Purpose:** Central ARM TLB fault and abort delivery path for translation failures, alignment faults, and external aborts.
- **Important symbols/config:** `arm_deliver_fault()` orchestrates exception target EL, syndrome composition, FAR/HPFAR/MFAR updates; helpers `merge_syn_data_abort`, `compute_fsr_fsc`, `report_as_gpc_exception`.
- **Dependencies:** MMU translation (`get_phys_addr`), exception helpers (`raise_exception`, syndrome builders), CPU feature/state checks (VNCR, GPC/RME, stage2, AArch32/AArch64 FSR format).
- **Integration role:** Runtime fault boundary between memory subsystem and architectural exception model for both system and user builds.
- **Risks:** Subtle precedence rules (alignment vs translation, VNCR reroute, GPC escalation) are easy to regress; syndrome field correctness depends on template/runtime merge discipline.
- **Study notes:** Read `arm_cpu_tlb_fill_align()` with `arm_deliver_fault()` together; that pair explains probe vs faulting behavior and why some checks happen before page walk.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/trace-events`
- **Purpose:** Declares tracepoints for `target/arm/tcg` (currently focused on `gicv5-cpuif.c` events).
- **Important symbols/config:** Event definitions with typed parameters and format strings (`gicv5_recalc_ppi_hppi`, `gicv5_cdia`, `gicv5_update_irq_fiq`, etc.).
- **Dependencies:** QEMU tracing generator and runtime (`docs/devel/tracing.rst` syntax contract).
- **Integration role:** Build-time generation of trace APIs consumed by ARM TCG/GICv5 code for diagnostics and observability.
- **Risks:** Signature mismatches with callsites break compile/runtime tracing; sparse event set may limit diagnosability for non-GICv5 paths.
- **Study notes:** Add events here first, then verify generated headers and callsite argument types.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/trace.h`
- **Purpose:** Thin include shim for generated target-specific trace header.
- **Important symbols/config:** `#include "trace/trace-target_arm_tcg.h"`.
- **Dependencies:** Generated tracing headers from build system.
- **Integration role:** Stable include point for ARM TCG sources to use trace macros without direct generated-path coupling.
- **Risks:** Build/config issues in trace generation surface as missing include errors.
- **Study notes:** No logic here; treat as generated-interface boundary.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/translate-a32.h`
- **Purpose:** Shared AArch32 translation declarations/utilities for TCG codegen.
- **Important symbols/config:** Prototypes for disassemblers and helpers; CPU field load/store macros with compile-time size guards; register access helpers (`load_reg`, `store_reg`); AA32 memory op wrappers (`gen_aa32_ld/st*`).
- **Dependencies:** `DisasContext`, `CPUARMState` layout, TCG APIs and MemOp encoding.
- **Integration role:** Common contract used across A32 translator units, reducing duplication and enforcing consistent register/memory access codegen.
- **Risks:** Offset/size macro misuse can corrupt state; correctness tied to `CPUARMState` field sizes and endian/memop consistency.
- **Study notes:** Understand `load_cpu_field*`/`store_cpu_field*` and `gen_aa32_ld/st_*` layers first; they are the backbone of most instruction translators.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/translate-a64.h`
- **Purpose:** Shared AArch64 translation declarations/utilities, especially FP/SVE/SME vector and predicate access helpers.
- **Important symbols/config:** Access checks (`sve_access_check`, `sme_enabled_check*`), vector/predicate offset/size helpers, debug guard `assert_fp_access_checked()`, gvec sizing (`size_for_gvec`), SVE load/store generator prototypes.
- **Dependencies:** `DisasContext` fields (`vl`, `svl`, `fpcr_ah`), `CPUARMState.vfp` layout, TCG ptr/scalar ops, FP status flavors.
- **Integration role:** Common utility layer enabling consistent A64 scalar+vector translation and safe addressing into architectural state.
- **Risks:** Big-endian element-offset behavior is subtle (explicit caveat for 16-byte elements); debug-only FP access assertion means release builds rely on translator discipline.
- **Study notes:** When adding vector ops, verify `vec_reg_offset`/`pred_full_reg_size` assumptions and whether gvec alignment (`size_for_gvec`) must be applied.

## FILE: `sources/virtualization-containers/qemu/target/arm/tcg/translate-m-nocp.c`
- **Purpose:** M-profile-special translation path for instructions that interact with NOCP/FP enable semantics and security-state-specific behavior.
- **Important symbols/config:** `trans_VLLDM_VLSTM`, `trans_VSCCLRM`, `trans_VMSR_VMRS`, `trans_VLDR_sysreg`, `trans_VSTR_sysreg`, `trans_NOCP`; shared sysreg access framework (`gen_M_fp_sysreg_write/read`, callback-based load/store).
- **Dependencies:** `translate.h`, `translate-a32.h`, generated `decode-m-nocp.c.inc`, VFP/MVE feature checks, exception helpers.
- **Integration role:** Ensures architectural precedence for UNDEF/NOCP/NOP cases before generic VFP decode paths, especially for v8.1M secure/nonsecure and lazy FP context behavior.
- **Risks:** Exception-priority and side-effect ordering are delicate (e.g., memory access vs writeback vs FP state updates); multiple runtime condition branches around `fpInactive` and secure checks are regression-prone.
- **Study notes:** Follow one full path (`VMSR/VMRS` or `FPCXT_NS`) through `fp_sysreg_checks -> read/write common helper -> callback` to understand how decode legality and execution side effects are separated.

