# Research: sources/virtualization-containers/qemu/tcg/tci.c

Source group: `group-036789-35e70c94e6fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/virtualization-containers/qemu/tcg/tcg.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tcg/tcg.c)

**Purpose**
- Core of QEMU TCG codegen pipeline: IR lifecycle, optimization/liveness passes, register allocation, helper-call ABI layout, relocation/label handling, code emission finalization, TB/prologue setup, and optional JIT debug registration for GDB.

**Important symbols / configuration**
- Global contexts: `tcg_init_ctx`, thread-local `tcg_ctx`, `tcg_ctxs[]`, `tcg_register_thread()`.
- Codegen flow: `tcg_func_start()` → `tcg_optimize()`/`reachable_code_pass()`/`liveness_pass_*()` → `tcg_reg_alloc_*()` → `tcg_gen_code()`.
- Emission plumbing: `tcg_out_*` family, `all_outop[]`, `TCGOutOp*` structs, `op_args_ct()/process_constraint_sets()`.
- Memory helpers: `qemu_ld_helpers[]`, `qemu_st_helpers[]`, helper metadata `info_helper_*_mmu`.
- Slow paths/finalization: `tcg_out_ldst_finalize()`, `tcg_out_pool_finalize()`, `tcg_resolve_relocs()`.
- ABI/layout logic: `init_call_layout()` + `TCGCallArgumentLoc` handling (normal, extend, by-ref, i128 return policies).
- Build/runtime switches: `CONFIG_TCG_INTERPRETER`, `CONFIG_USER_ONLY`, `CONFIG_PLUGIN`, vector feature macros, split W^X (`tcg_splitwx_*`), optional `ELF_HOST_MACHINE` JIT registration path.

**Dependencies**
- Heavy coupling with target backend include: `tcg-target.c.inc` and constraint includes (`tcg-target-con-set.h`, `tcg-target-con-str.h`).
- Exec/memory subsystems: TLB/MMU helpers, `TranslationBlock`, region allocation, icache flush.
- QEMU infra: atomics, logging, perf hooks, glib containers/alloc/hash.
- Optional libffi path for interpreter-mode helper layout initialization.

**Integration role**
- Acts as architecture-neutral TCG orchestrator and policy engine; target backends provide concrete instruction encoders and constraints.
- Bridges translated IR and executable TBs, including helper-call ABI mediation and correctness barriers around globals/calls/branches.

**Risks**
- Very high complexity in liveness + register allocation + alias/pair constraints; regressions can be subtle and target-specific.
- Carry-chain state (`carry_live`) correctness is fragile across transforms.
- Helper-call layout (`i128`, by-ref, stack slots, endianness) is ABI-sensitive and easy to break.
- Overflow/restart paths (`tcg_raise_tb_overflow`, high-water checks, `UINT16_MAX` offset limits) require careful invariants.
- Split WX / relocation / pool finalization ordering bugs can produce hard-to-debug runtime faults.

**Study notes**
- Best reading order: `tcg_gen_code()` first, then `liveness_pass_1`, `tcg_reg_alloc_op`, call path (`tcg_gen_callN` + `tcg_reg_alloc_call`), then relocation/pool finalization.
- Keep a map of temp states (`TEMP_*`, `TEMP_VAL_*`, `TS_*`) and where they transition.
- Track how `TCGOutOp` tables encode legal lowering paths per opcode/type/flags.

---

## FILE: [sources/virtualization-containers/qemu/tcg/tci.c](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/qemu/tcg/tci.c)

**Purpose**
- Tiny Code Interpreter (TCI): executes TCG bytecode instead of native JIT machine code; also provides matching disassembler (`print_insn_tci`).

**Important symbols / configuration**
- Interpreter entry: `tcg_qemu_tb_exec()` (`QEMU_DISABLE_CFI` due to indirect helper/binary calls).
- Decoders: `tci_args_*` helpers unpack instruction fields.
- Condition evaluation: `tci_compare32()`, `tci_compare64()`.
- Memory/MMU bridge: `tci_qemu_ld()`, `tci_qemu_st()` dispatch to `helper_ld*/st*_mmu`.
- Helper invocation: `INDEX_op_call` path uses libffi (`ffi_call`) and `tci_tb_ptr` return-address tracking.
- Build behavior: `tci_assert` enabled only with `CONFIG_DEBUG_TCG`.

**Dependencies**
- TCG opcode definitions and helper metadata (`tcg/tcg.h`, `tcg/helper-info.h`, `tcg/tcg-ldst.h`).
- libffi for runtime helper ABI marshaling.
- QEMU bit/host utility macros (`extract32`, `sextract32`, rotates, popcount, etc.).

**Integration role**
- Serves as fallback/portable execution backend and debugging reference semantics for many scalar TCG ops.
- Shares helper ABI contracts with `tcg.c` call-layout machinery.

**Risks**
- Opcode coverage is manual; missing/new opcodes can hit `g_assert_not_reached()` at runtime.
- Raw host-memory dereferences for `ld/st` forms assume valid translated accesses and host alignment behavior.
- libffi result/argument packing (especially return widths/`Int128`) is sensitive to ABI/libffi behavior.
- Carry flag emulation (`carry` local state) must stay consistent with TCG carry op semantics.

**Study notes**
- Read `tcg_qemu_tb_exec()` switch first; it is the semantic ground truth for TCI-supported ops.
- Compare call handling (`INDEX_op_call`) with `tcg.c` helper layout expectations to understand ABI alignment.
- Use `print_insn_tci()` as a quick map from encoded words to semantic operands while tracing TB execution.

