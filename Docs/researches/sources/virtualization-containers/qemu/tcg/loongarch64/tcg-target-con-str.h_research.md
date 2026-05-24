# Research: sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-con-str.h

Source group: `group-036791-a164dcf1457a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-insn-defs.c.inc`
- **Purpose:** Auto-generated LoongArch encoding/emission layer for TCG; maps symbolic opcodes to 32-bit encodings and provides `tcg_out_opc_*` emitters.
- **Important symbols/config:**
  - `LoongArchInsn` enum: opcode bit patterns for scalar, FP, LSX (`v*`), LASX (`xv*`), control-flow, load/store.
  - `encode_*` helpers: field packers for instruction formats (`d/j/k/...` slots), with signed/unsigned immediate-width variants.
  - `tcg_out_opc_*`: one wrapper per instruction; emits via `tcg_out32`.
- **Dependencies:** `TCGReg`, `TCGContext`, `tcg_out32`, `tcg_debug_assert`; register-class convention uses `0..31` GPR and `0x20..0x3f` FP/vector.
- **Integration role:** Included by `tcg-target.c.inc`; this is the backend’s low-level instruction vocabulary used by all higher TCG lowering.
- **Risks:**
  - Generated file: manual edits will be lost.
  - Range checks are `tcg_debug_assert`; release builds rely on caller correctness.
  - Tight coupling to generator source commit/opcode DB; drift can silently break encodings.
- **Study notes:** Read as 3 layers: opcode enum -> bitfield encoders -> emission wrappers. Pattern recognition is more useful than line-by-line review.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-con-set.h`
- **Purpose:** Declares reusable operand-constraint set combinations for LoongArch TCG ops.
- **Important symbols/config:** `C_O*_I*` macros encode output/input arity and allowed operand classes (`r`, `w`, immediates, `rz`, tied `0`).
- **Dependencies:** Constraint letters come from `tcg-target-con-str.h`; consumed by op descriptors in `tcg-target.c.inc`.
- **Integration role:** Drives register allocation/legalization choices for each opcode lowering path.
- **Risks:** Wrong set declaration can cause illegal encodings, extra moves, or missed immediate forms.
- **Study notes:** Correlate each `outop_*` `.static_constraint` with actual emitter logic to verify immediate/register assumptions.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-con-str.h`
- **Purpose:** Defines LoongArch-specific constraint letters for register classes and constant classes.
- **Important symbols/config:**
  - `REGS('r', ALL_GENERAL_REGS)`, `REGS('w', ALL_VECTOR_REGS)`.
  - `CONST`: `I`(S12), `J`(S32), `U`(U12), `W`(word-size literal), `M`(vector-compare imm), `A`(vector-add imm).
- **Dependencies:** Bitmasks (`TCG_CT_CONST_*`, `ALL_*_REGS`) defined in `tcg-target.c.inc`.
- **Integration role:** Feeds constraint matching and instruction selection for immediates and vector forms.
- **Risks:** Letter semantics must stay consistent with `tcg_target_const_match`; mismatch causes backend miscompiles.
- **Study notes:** Treat this file and `tcg_target_const_match` as a single contract.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-has.h`
- **Purpose:** Advertises backend capabilities to generic TCG (scalar/vector ops, widths, special ops).
- **Important symbols/config:**
  - Feature gating via `cpuinfo & CPUINFO_LSX/LASX`.
  - Vector capability matrix (`TCG_TARGET_HAS_*_vec`) and `qemu_ldst_i128` support.
  - `tcg_target_sextract_valid` custom logic (supports `ofs+len==32` for i64, plus 8/16 at ofs 0).
- **Dependencies:** `host/cpuinfo.h`, TCG type/feature macros.
- **Integration role:** Controls which generic ops are emitted directly vs expanded/fallback.
- **Risks:** Overstating capability causes illegal instruction emission at runtime on weaker CPUs.
- **Study notes:** Cross-check with actual emitters in `tcg-target.c.inc` before changing any `HAS_*` flag.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-mo.h`
- **Purpose:** Sets target default memory-order semantics.
- **Important symbols/config:** `#define TCG_TARGET_DEFAULT_MO 0`.
- **Dependencies:** Generic TCG memory-op framework.
- **Integration role:** Baseline ordering assumption for generated memory ops.
- **Risks:** Minimal here; ordering behavior mostly enforced by explicit barriers (`dbar`) elsewhere.
- **Study notes:** Pair with `tcg_out_mb` implementation when auditing memory-model correctness.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target-opc.h.inc`
- **Purpose:** Placeholder/header for target-specific pseudo-opcodes used by vector expansion machinery.
- **Important symbols/config:** No concrete opcode definitions present in this snapshot.
- **Dependencies:** Intended consumer is `tcg_expand_vec_op`.
- **Integration role:** Currently effectively inert; backend emits vector ops directly in `tcg_out_vec_op`.
- **Risks:** Easy to assume custom UNSPEC-like ops exist when they do not.
- **Study notes:** Consistent with `tcg_expand_vec_op()` being `g_assert_not_reached()` in `tcg-target.c.inc`.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target.c.inc`
- **Purpose:** Core LoongArch64 TCG backend: register policy, immediate materialization, reloc/branching, memory helpers, scalar/vector op lowering, prologue/epilogue, JIT registration.
- **Important symbols/config:**
  - ABI/register setup: allocation order, call arg/ret regs, callee-save set, reserved regs.
  - Constraint constants/masks: `TCG_CT_CONST_*`, `ALL_GENERAL_REGS`, `ALL_VECTOR_REGS`, `tcg_target_const_match`.
  - Custom relocations: `R_LOONGARCH_BR_SK16`, `R_LOONGARCH_BR_SD10K16` + patchers.
  - Instruction layer include: `#include "tcg-insn-defs.c.inc"`.
  - Key lowering helpers: `tcg_out_movi`, `tcg_out_addi`, setcond/movcond paths, `tcg_out_ld/st`, softmmu `prepare_host_addr`, vector emission in `tcg_out_vec_op`.
  - Init/prologue: CPU hwcap checks (UAL), LSX/LASX gating, frame layout, unwind debug frame.
- **Dependencies:** TCG core APIs, QEMU SoftMMU/TLB structures, host hwcap/cpuinfo, generated opcode emitters.
- **Integration role:** This is the architecture-specific implementation behind generic TCG IR on LoongArch host.
- **Risks:**
  - Many ops marked `C_NotImplemented`; unsupported IR paths must be expanded elsewhere.
  - Immediate/relocation edge cases are correctness-critical (branch ranges, PC-relative materialization).
  - Feature gating split across `cpuinfo`, `hwcap`, and `TCG_TARGET_HAS_*`; inconsistencies can surface only at runtime.
  - i128 path has atomic/non-atomic split; alignment assumptions are subtle.
- **Study notes:**
  - Best reading order: init/capabilities -> const matching/constraints -> emit helpers -> scalar ops -> memory/softmmu -> vector ops -> prologue/patching.
  - When debugging wrong codegen, inspect constraint choice + `tcg_target_const_match` + selected `tgen_*` path together.

## `sources/virtualization-containers/qemu/tcg/loongarch64/tcg-target.h`
- **Purpose:** Public target descriptor for LoongArch TCG backend (register enum and core constants).
- **Important symbols/config:**
  - `TCG_TARGET_INSN_UNIT_SIZE = 4`, `TCG_TARGET_NB_REGS = 64`.
  - `TCGReg` enum: 32 GPR + 32 vector regs (`V0..V31`).
  - Aliases: `TCG_AREG0=S0`, temporaries `TMP0/1/2`, `VEC_TMP0=V23`.
- **Dependencies:** Used throughout backend and generic TCG register typing/sets.
- **Integration role:** Canonical register numbering contract matching encoder expectations in generated file.
- **Risks:** Any renumbering/alias change breaks encoding assumptions (`<32` GPR vs `>=32` vector/FP class).
- **Study notes:** This file is the root mapping that explains all register range checks in encoders (`0..31` vs `0x20..0x3f`).

