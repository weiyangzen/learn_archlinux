# Research: sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_privileged.c.inc

Source group: `group-036729-a7ec84bd2350`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_arith.c.inc`
- **Purpose:** Core integer arithmetic/logic translation helpers for LoongArch scalar ops, plus PC-relative immediate forms.
- **Important symbols/config:** `gen_rrr/gen_rri_v/gen_rri_c/gen_rrr_sa`, `gen_pc`, `prep_divisor_d/du`, `avail_64`, `DisasExtend` (`EXT_SIGN/EXT_ZERO/EXT_NONE`), many `TRANS(...)` mappings.
- **Dependencies:** TCG scalar generators (`tcg_gen_*`), register access helpers (`gpr_src/gpr_dst/gen_set_gpr`), address helper (`make_address_pc`), feature gates (`avail_64`).
- **Integration role:** Acts as a reusable translation layer; `TRANS` entries bind decoded opcodes to generic helper patterns and extension semantics.
- **Risks:** Division prep intentionally rewrites divisors for `/0` and `INT64_MIN / -1` to avoid host traps; correctness depends on ISA “undefined” behavior assumptions for some cases.
- **Study notes:** Good file to understand how LoongArch 32-bit result sign-extension is encoded in translation (`dst_ext`) rather than in every opcode body.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_atomic.c.inc`
- **Purpose:** LL/SC, SC.Q, CAS, and atomic memory op translation.
- **Important symbols/config:** `gen_ll`, `gen_sc`, `gen_sc_q`, `gen_cas`, `gen_am`, `avail_SCQ`, acquire/release barriers (`TCG_BAR_LDAQ`, `TCG_BAR_STRL`), many `TRANS/TRANS64`.
- **Dependencies:** Atomic TCG ops (`tcg_gen_atomic_*`), CPU LL state fields (`lladdr/llval/llval_high/llbit_scq`), memory ops (`MemOp`, `MO_ALIGN`), logging (`qemu_log_mask`).
- **Integration role:** Implements atomic ISA semantics and links with memory model via barriers and compare-exchange primitives.
- **Risks:** Correctness is sensitive to LL/SC state transitions and alignment-dependent SC.Q path; register overlap in `gen_am` is explicitly rejected.
- **Study notes:** SC.Q path is special: LL.D may opportunistically snapshot 16B for later `sc_q`; this is the main nontrivial control-flow in the file.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_bit.c.inc`
- **Purpose:** Bit-manipulation, bitfield insert/extract, count-leading/trailing ops, byte/halfword reorder ops.
- **Important symbols/config:** `gen_bstrins`, `gen_bstrpick`, `gen_clz/clo/ctz/cto` (`_w/_d`), `gen_revb_*`, `gen_revh_*`, `gen_maskeqz/gen_masknez`.
- **Dependencies:** TCG bit ops (`extract/deposit/bswap/rot/ctz/clz`), helper calls (`gen_helper_bitswap`, `gen_helper_bitrev_*`), shared generic wrappers (`gen_rr`, `gen_rrr` etc.).
- **Integration role:** Covers non-arithmetic scalar bit ISA space with mixed pure-TCG and helper-backed implementations.
- **Risks:** `ls > ms` validation returns `false` (decode rejection path); correctness relies on 32/64 width handling and extension flags in `TRANS`.
- **Study notes:** Compare `_w` vs `_d` variants to see where sign-extension is explicit versus delegated to destination extension mode.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_branch.c.inc`
- **Purpose:** Control-flow translation for unconditional/conditional branches and link forms.
- **Important symbols/config:** `trans_b`, `trans_bl`, `trans_jirl`, shared `gen_bc`, `ctx->base.is_jmp = DISAS_NORETURN`.
- **Dependencies:** TB chaining helpers (`gen_goto_tb`, `tcg_gen_lookup_and_goto_ptr`), GPR helpers, condition flags in env (`cf[]`) for FP condition branches.
- **Integration role:** Terminates TBs correctly for jumps and emits two-way conditional branch dispatch.
- **Risks:** Branch target/return-address computations depend on `pc_next` conventions; errors here break control-flow globally.
- **Study notes:** `gen_bc` pattern (fall-through TB + taken TB) is the standard template to reuse when adding branch forms.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_extra.c.inc`
- **Purpose:** Miscellaneous instructions: exceptions (`break/syscall`), assertions, timer reads, CPU config query, CRC ops.
- **Important symbols/config:** `trans_break`, `trans_syscall`, `gen_rdtime`, `trans_cpucfg`, `gen_crc`, `TRANS(... CRC ...)`.
- **Dependencies:** Exception generator, helper calls (`gen_helper_asrt*`, `gen_helper_rdtime_d`, `gen_helper_cpucfg`, CRC helpers), `translator_io_start`.
- **Integration role:** Bridges special ISA instructions to helper/runtime state, especially side-effectful timer/config paths.
- **Risks:** `gen_rdtime` writes two architectural outputs (`rd`, `rj`) via `gpr_dst` directly; behavior depends on register-write helper semantics.
- **Study notes:** CRC wrappers swap argument order when calling helpers (`src2, src1`) and force signed destination extension.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_farith.c.inc`
- **Purpose:** Scalar floating-point arithmetic and unary FP transforms.
- **Important symbols/config:** `CHECK_FPE` macro (system-mode EUEN guard), `gen_fff/gen_ff/gen_muladd`, SP/DP gating (`avail_FP_SP`, `avail_FP_DP`), fused-muladd flag variants.
- **Dependencies:** FP helper functions (`gen_helper_f*`), FPR access (`get_fpr/set_fpr`), nanboxing helper for SP paths.
- **Integration role:** Main scalar FP arithmetic translator with privilege/enable checks and helper dispatch.
- **Risks:** FPE-disabled behavior differs by build mode (`CONFIG_USER_ONLY` removes CHECK_FPE); ensure expected exception model per target.
- **Study notes:** Bitwise implementations (`fcopysign/fabs/fneg`) are useful references for non-helper FP ops and nanboxing treatment.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_fcmp.c.inc`
- **Purpose:** Scalar FP compare-condition translation into LoongArch condition flags (`cf[]`).
- **Important symbols/config:** `get_fcmp_flags`, `trans_fcmp_cond_s/d`, invalid condition trap (`EXCCODE_INE`), signaling-vs-quiet helper selection by `fcond & 1`.
- **Dependencies:** FP compare helpers (`gen_helper_fcmp_*`), `CHECK_FPE`, `avail_FP_SP/DP`, env `cf[]`.
- **Integration role:** Decodes LoongArch compare condition encoding and stores boolean result into condition-flag slots for later branch/use.
- **Risks:** Uses `uint32_t` with `-1` sentinel for invalid flags; works in practice but is a subtle type pattern to watch.
- **Study notes:** This file is tightly coupled to condition-encoding semantics; verify against ISA tables before modifying `get_fcmp_flags`.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_fcnv.c.inc`
- **Purpose:** FP conversion/rounding instruction mapping (mostly declarative).
- **Important symbols/config:** Pure `TRANS/TRANS64` table for convert/round/int conversion families (`fcvt`, `ftintr*`, `ffint*`, `frint*`).
- **Dependencies:** Relies on generic `gen_ff` wrapper and helper implementations defined elsewhere.
- **Integration role:** Provides opcode-to-helper bindings; little local logic.
- **Risks:** Behavior correctness is almost entirely in shared wrappers/helpers, so regressions often come from external changes.
- **Study notes:** Treat as dispatch manifest; use it to locate helper coverage gaps quickly.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_fmemory.c.inc`
- **Purpose:** Floating-point load/store translation (immediate/indexed/asserted variants).
- **Important symbols/config:** `maybe_nanbox_load`, `gen_fload_i/gen_fstore_i`, `gen_floadx/gen_fstorex`, asserted address forms `*_gt/*_le`, `CHECK_FPE`.
- **Dependencies:** Address helpers (`make_address_i/x`), FP regs (`get_fpr/set_fpr`), assertion helpers (`gen_helper_asrtgt_d/asrtle_d`), qemu ld/st TCG ops.
- **Integration role:** Implements FP memory ISA and enforces SP nanboxing on 32-bit loads.
- **Risks:** Assertion forms depend on helper side effects for bounds/order checks; memory access happens regardless of host-side speculation assumptions.
- **Study notes:** Nanboxing is only on load of MO_32, not on store; this mirrors architectural register encoding expectations.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_fmov.c.inc`
- **Purpose:** FP move/select and FP-control-register transfer instructions.
- **Important symbols/config:** `fcsr_mask[]`, `trans_fsel`, `gen_f2f/gen_r2f/gen_f2r`, `trans_movgr2fcsr/trans_movfcsr2gr`, CF move ops.
- **Dependencies:** FP availability/FPE checks, env fields (`fcsr0`, `cf[]`), rounding-mode helper (`gen_helper_set_rounding_mode`).
- **Integration role:** Connects GPR/FPR/CF/FCSR state domains and updates runtime FP rounding config when needed.
- **Risks:** Partial FCSR writes are mask-based; incorrect mask constants would silently corrupt control bits.
- **Study notes:** `FCSR3` handling is explicit: any write touching `FCSR0_M3` triggers rounding-mode reinstall.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_memory.c.inc`
- **Purpose:** Scalar integer memory ops, pointer forms, asserted forms, barriers, prefetch placeholders.
- **Important symbols/config:** `gen_load/gen_store` (+ indexed), SCQ-aware `ld_d` special case using `llval_high`, `trans_dbar`, `trans_ibar`, `trans_preld/preldx`.
- **Dependencies:** Address helpers, qemu ld/st ops, LL/SC env state, assertion helpers, barrier flags (`TCG_MO_*`, `TCG_BAR_SC`), feature gate `avail_DBAR_HINT`.
- **Integration role:** Central scalar memory translation plus memory-ordering instruction mapping.
- **Risks:** `dbar` fine-grained hint decode is subtle; special-case `0x700` and reserved hints make behavior easy to mis-handle in refactors.
- **Study notes:** `preld/preldx` are currently no-ops; intentional placeholders for prefetch semantics.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_privileged.c.inc`
- **Purpose:** Privileged ISA translation: CSR/IOCSR/TLB/cache/return-from-exception/idle/debug ops.
- **Important symbols/config:** `#ifdef CONFIG_USER_ONLY` false translators, `check_plv`, CSR dispatch wiring (`loongarch_csr_translate_init`), `check_csr_flags`, `trans_csrrd/csrwr/csrxchg`, TLB ops.
- **Dependencies:** CSR metadata (`CSRInfo`, `get_csr`), helper calls for privileged actions, env/MMU state, jump state controls (`DISAS_EXIT/STOP/EXIT_UPDATE`).
- **Integration role:** Enforces privilege rules and wires architectural privileged side effects to helper/runtime.
- **Risks:** Undefined CSR behavior is implemented as read-0/write-ignore; must stay aligned with target spec expectations. MMU-index-sensitive ops force exits via `check_mmu_idx`.
- **Study notes:** Good file for understanding translation-time privilege enforcement versus helper-time behavior.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_shift.c.inc`
- **Purpose:** Scalar shift/rotate translation for word/doubleword and immediate/register variants.
- **Important symbols/config:** `gen_sll/srl/sra_*`, `gen_rotr_*`, `gen_sari_w`, shift-count masking (`0x1f/0x3f`), `TRANS` mappings using shared arithmetic wrappers.
- **Dependencies:** TCG shift/rotate ops, shared wrappers from arithmetic translation unit (`gen_rrr`, `gen_rri_c/v`), extension modes.
- **Integration role:** Encodes ISA-defined masked shift counts and 32-bit sign-extension behavior.
- **Risks:** Immediate semantics for `srai_w` are custom (`sextract`) and differ from generic right-shift pattern.
- **Study notes:** Compare register-shift and immediate-shift forms to see where sign/zero extensions are applied pre-vs-post operation.

## `sources/virtualization-containers/qemu/target/loongarch/tcg/insn_trans/trans_vec.c.inc`
- **Purpose:** Major LSX/LASX vector translation backend (integer, bitwise, saturating, widening/narrowing, compare, FP vector, shuffle/permute, vector memory, scalar-vector moves).
- **Important symbols/config:** `check_vec` (EUEN SXE/ASXE checks), generic wrappers (`gen_vvv*`, `gvec_*`), large `TRANS` tables, custom immediate decode (`vldi_get_value`), many `GVecGen*` structures with fast-path opcodes.
- **Dependencies:** TCG gvec framework (`tcg_gen_gvec_*`, vector ops), numerous helper functions (`gen_helper_*`), vector register access helpers (`get_vreg64/set_vreg64/vec_full_offset`), shared FP compare flag logic.
- **Integration role:** Central SIMD translator; mixes optimized generic-vector lowering with helper fallbacks per element size and operation class.
- **Risks:** Very high semantic surface area; edge cases cluster in custom code paths (e.g., `vldi` mode decode, `vbsll/vbsrl`, `vbit*`, endian handling in `gen_vreplve_vl`, 128/256-bit load/store assembly).
- **Study notes:** Prioritize auditing nontrivial handwritten generators first; simple `TRANS(... gen_helper_...)` entries are mostly dispatch plumbing. The `check_vec` pattern intentionally returns translation success after raising exception (`return true` at callers).

