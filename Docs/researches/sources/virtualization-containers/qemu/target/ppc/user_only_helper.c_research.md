# Research: sources/virtualization-containers/qemu/target/ppc/user_only_helper.c

Source group: `group-036748-86413b2745d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/ppc/translate.c`

**Purpose**
- Core PowerPC TCG translator: decodes guest opcodes and emits TCG IR for integer/branch/load-store/system/cache/SPR operations.
- Bridges CPU feature flags and privilege state into decode-time behavior, exceptions, and helper calls.
- Builds/uses opcode dispatch tables and drives TB lifecycle via `TranslatorOps`.

**Important symbols/configuration**
- `DisasContext`: central per-TB/per-insn state (PCs, opcode, privilege bits, endian mode, MMU mem index, feature flags, PMU/single-step flags).
- `ppc_translate_init()`: binds `CPUPPCState` fields to global TCG vars (`cpu_gpr[]`, `cpu_crf[]`, `cpu_nip`, `cpu_msr`, reservation fields, etc.).
- Decode/dispatch:
  - New decodetree paths: `decode_insn32()`, `decode_insn64()` (via included `decode-insn*.c.inc`).
  - Legacy fallback: `decode_legacy()` + macro-built `opcodes[]` + indirect opcode tables.
- TB integration:
  - `ppc_tr_init_disas_context`, `ppc_tr_translate_insn`, `ppc_tr_tb_stop`, `ppc_translate_code()`.
  - Jump/exit handling via `DISAS_*`, `gen_goto_tb`, `gen_lookup_and_goto_ptr`.
- Feature gating:
  - `insns_flags` / `insns_flags2`, `REQUIRE_*` macros, `CHK_SV/HV/HVRM`.
  - Compile/runtime split by `TARGET_PPC64`, `CONFIG_USER_ONLY`, `NARROW_MODE`.

**Dependencies**
- Heavy dependence on QEMU TCG APIs (`tcg_gen_*`, `tcg_gen_qemu_ld/st_*`, atomic ops).
- Helper ABI from `helper-proto.h`/`helper-gen.h` (`gen_helper_*` calls for MMU, PMU, SPR side effects, exceptions, timers, etc.).
- Pulls large instruction-family implementations from `translate/*.c.inc` and PMU register logic from `power8-pmu-regs.c.inc`.

**Integration role**
- Central execution frontend for PPC TCG: translates guest instructions into TBs and controls precise exception/privilege behavior.
- `create_ppc_opcodes()` filters opcode availability by CPU class flags; `ppc_fixup_cpu()` masks unsupported features to TCG-supported subsets.

**Risks**
- Very high complexity and macro indirection (easy to introduce decode/flag regressions).
- Semantic divergence risk in “implemented as no-op/invalid” paths (e.g., copy/paste facility, TM simplifications, cache ops).
- Concurrency/serialization sensitivity around atomics and SMT (`CF_PARALLEL`, `gen_serialize*`).
- Subtle correctness hazards in 32/64-bit crossover behavior (carry/overflow, endian, prefixed-instruction boundary rules).

**Study notes**
- Best reading path: `ppc_tr_translate_insn()` flow first, then `decode_legacy()` and `opcodes[]`, then specific `gen_*` families.
- Track three recurring mechanisms: privilege checks, `gen_set_access_type()`, and exception helpers (`gen_exception_*`).
- For behavior deltas, compare decodetree `trans_*` includes vs legacy handlers for same instruction classes.

---

## `sources/virtualization-containers/qemu/target/ppc/user_only_helper.c`

**Purpose**
- User-mode MMU fault bridge: converts host segfault context into PPC guest exception state and exits back to CPU loop.

**Important symbols/configuration**
- `ppc_cpu_record_sigsegv(...)`:
  - Instruction fetch faults -> `POWERPC_EXCP_ISI`.
  - Data faults -> `POWERPC_EXCP_DSI`, sets `SPR_DAR` and `SPR_DSISR`.
  - Store faults set DSISR store bit (`0x02000000`); base fault bit is `0x40000000`.
  - Commits `cs->exception_index` and `env->error_code`, then `cpu_loop_exit_restore(cs, retaddr)`.

**Dependencies**
- Uses PPC CPU/env structures (`CPUState`, `CPUPPCState`) plus SPR indices/constants from target headers.
- Tied to linux-user exception delivery path via `cpu_loop_exit_restore`.

**Integration role**
- Key user-only fault handoff point so linux-user signal frame sees PPC-style fault metadata (DAR/DSISR-like state).

**Risks**
- `maperr` currently unused; granularity of fault cause mapping is limited.
- File comments note trap-number population is incomplete (`FIXME`), so signal-frame fidelity is not full.
- Hardcoded DSISR patterns may miss architecture-specific nuances.

**Study notes**
- Validate downstream consumers in linux-user signal-frame code for `exception_index`, `error_code`, `SPR_DAR`, `SPR_DSISR`.
- If extending fault fidelity, this is the minimal chokepoint to add trap-number/state enrichment.

