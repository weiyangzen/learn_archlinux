# Research: sources/virtualization-containers/qemu/target/xtensa/xtensa-isa-internal.h

Source group: `group-036774-ec6927252421`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/target/xtensa/translate.c`

**Purpose**
- Core Xtensa TCG translator: decodes Xtensa instructions and emits QEMU IR, including control flow, memory ops, exceptions, register window behavior, and optional coprocessor/FPU instruction sets.

**Important symbols/configuration**
- `DisasContext`: per-TB/per-insn translation state (`pc`, privilege ring, loop metadata, window state, debug/icount flags, coprocessor enable mask, SAR tracking).
- Global TCG handles for architectural state: `cpu_R`, `cpu_SR`, `cpu_UR`, `cpu_FR/cpu_FRD`, `cpu_windowbase_next`, exclusive-load/store scratch.
- Init/mapping helpers: `xtensa_collect_sr_names`, `xtensa_translate_init`, `xtensa_get_regfile_by_name`.
- Translation pipeline: `disas_xtensa_insn`, `xtensa_tr_*` hooks, `xtensa_translate_code`.
- Slot scheduling/dependency logic for multi-slot formats: `slot_prop`, `op_depends_on`, `break_dependency`, `tsort`.
- Opcode descriptor tables: `core_ops`, `fpu2000_ops`, `fpu_ops` (`XtensaOpcodeOps` arrays with `.translate`, `.test_exceptions`, `.op_flags`, `.coprocessor`).

**Dependencies**
- QEMU translator/TCG stack (`exec/translator.h`, `tcg/tcg-op.h`, `translator_loop`, `tcg_gen_*`).
- Xtensa ISA metadata APIs (`xtensa_opcode_decode`, operand/state descriptors, format/slot APIs), config options (`xtensa_option_enabled`).
- Runtime helper calls (`gen_helper_*`) for privileged/complex behavior (MMU/TLB, window exceptions, atomics, timers, interrupts, semihosting).

**Integration role**
- Central bridge between declarative ISA descriptions and executable translated TBs.
- Enforces architecture rules during translation: privilege checks, option gating, coprocessor availability, debug/syscall/illegal op handling.
- Coordinates TB exit/postprocess policy (`XTENSA_OP_EXIT_TB_*`, interrupt checks, window sync) so runtime state remains coherent.

**Risks**
- Very high complexity and large opcode surface; regression risk is high when touching generic flow (`disas_xtensa_insn`, op flags, postprocess).
- Multi-slot dependency breaking uses temporary copies only for regfile resources; unsupported state-dependency cycles become illegal-instruction paths.
- Some instructions are deliberate `nop`/`ILL` stubs; behavior differences vs hardware may exist for uncommon extensions.
- Privileged vs user-only `#ifdef` paths can diverge semantically.

**Study notes**
- Read in this order: `DisasContext` → `disas_xtensa_insn` → `gen_postprocess`/jump helpers → one opcode family table.
- Treat `op_flags` as the contract between per-op translators and TB-level control flow.
- When debugging wrong execution, inspect: slot ordering (`tsort`), window checks (`gen_window_check`), and TB exits around `XTENSA_OP_EXIT_TB_*`.

---

## `sources/virtualization-containers/qemu/target/xtensa/win_helper.c`

**Purpose**
- Implements Xtensa register-window runtime helpers (window rotation/sync, overflow/underflow, `entry`/`retw` semantics, OWB restore, `movsp` validation).

**Important symbols/configuration**
- Data movers: `copy_window_from_phys`, `copy_phys_from_window`.
- Window index helpers: `windowbase_bound`, `windowstart_bit`.
- Public sync/rotation: `xtensa_sync_window_from_phys`, `xtensa_sync_phys_from_window`, `xtensa_rotate_window`, `HELPER(sync_windowbase)`.
- Exception-sensitive helpers:
  - `HELPER(window_check)` for overflow trap path.
  - `HELPER(test_ill_retw)` and `HELPER(test_underflow_retw)` for `retw` validation/underflow.
  - `HELPER(entry)`, `HELPER(retw)`, `HELPER(movsp)`.

**Dependencies**
- `CPUXtensaState` layout (`regs`, `phys_regs`, `sregs`, `windowbase_next`, config `nareg`).
- Exception machinery via helper calls (`HELPER(exception)`, `HELPER(exception_cause)`).
- Bit utility `ctz32`, architectural constants (`PS_*`, `WINDOW_*`, exception codes).

**Integration role**
- Called by generated code from `translate.c` for architecturally hard parts of windowed ABI behavior.
- Keeps logical current window (`regs[0..15]`) and backing physical register file consistent across control-flow events and exceptions.

**Risks**
- Off-by-one/wraparound bugs are easy around `nareg` boundaries.
- Correctness depends on keeping sync points (`xtensa_sync_phys_from_window`/`from_phys`) paired with translation-side windowbase updates.
- Exception-path state updates (`PS`, `EPC1`, `pc`) are subtle and security/ABI critical.

**Study notes**
- Verify invariants: active window always mirrors `phys_regs` at `WINDOW_BASE*4`.
- Trace `entry` + `retw` + overflow/underflow as a sequence, not isolated helpers.
- Good target for directed tests with different `nareg` values and nested call depths.

---

## `sources/virtualization-containers/qemu/target/xtensa/xtensa-isa-internal.h`

**Purpose**
- Internal schema for Xtensa ISA description library: defines metadata structures, flags, and function-pointer types used for decode/encode, operands, states, regfiles, and lookup tables.

**Important symbols/configuration**
- Flag families:
  - Operand: `XTENSA_OPERAND_IS_*`
  - Opcode: `XTENSA_OPCODE_IS_*`
  - State/interface: `XTENSA_STATE_IS_*`, `XTENSA_INTERFACE_HAS_SIDE_EFFECT`
- Core internal structs:
  - Format/slot: `xtensa_format_internal`, `xtensa_slot_internal`
  - Operand/class/opcode: `xtensa_operand_internal`, `xtensa_iclass_internal`, `xtensa_opcode_internal`
  - Regfile/state/sysreg/interface/function-unit descriptors.
  - Top-level container: `xtensa_isa_internal` (all tables + decode hooks + lookup tables).
- Error globals: `xtisa_errno`, `xtisa_error_msg`.

**Dependencies**
- Relies on public Xtensa ISA types (`xtensa_*` handles, `xtensa_insnbuf`, etc.) and stdint.
- Consumed by Xtensa decode/translate code that queries these tables for instruction semantics.

**Integration role**
- Acts as the backing model the translator uses indirectly through `xtensa_isa_*` APIs; translates ISA generation output into runtime-decodable structures.

**Risks**
- Tight coupling of table sizes and indices; corruption/mismatch in generated metadata can break decode globally.
- Assumes 256 max sysreg number buckets for fast lookup; changing ISA limits would require redesign.
- Many function-pointer hooks mean silent miswiring can produce wrong decode without compile-time failure.

**Study notes**
- Best read alongside one concrete generated ISA instance to map IDs to actual opcodes/fields.
- Focus first on `xtensa_isa_internal` aggregate, then drill into per-table record types and lookup strategy.

