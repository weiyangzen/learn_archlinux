# Research: sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_alu_readport_validation.cpp

Source group: `group-021112-4a00b59856c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/.clang-format`
- **Purpose:** Local formatting policy for `sfn` C/C++ sources.
- **Important config:** Inherits parent style, 90-column limit, 3-space tabs, regrouped includes, custom include category priorities (local paths before generic).
- **Dependencies:** Relies on `clang-format`; applies only to formatting/tooling, not runtime behavior.
- **Integration role:** Keeps large opcode/map tables and IR code style consistent across contributors.
- **Risks / study notes:** Include-order rules can silently change include grouping; verify generated diffs around include sorting and constructor initializer wrapping.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/.editorconfig`
- **Purpose:** Minimal editor behavior override for C/C++ headers/sources.
- **Important config:** `indent_style = space` for `*.{cpp,c,h}`.
- **Dependencies:** Consumed by editors/IDEs, not build system.
- **Integration role:** Aligns manual edits with style expected by `.clang-format`.
- **Risks / study notes:** No indent size specified here; size comes from formatter/editor defaults.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_alu_defines.cpp`
- **Purpose:** Concrete metadata tables for ALU ops, inline constants, and LDS ops.
- **Important symbols/config:** `alu_ops`, `alu_src_const`, `lds_ops`; `AluOp` unit masks via `A/V/T/X` aliases.
- **Dependencies:** `sfn_alu_defines.h` enums/types; chip-class-dependent channel masks in `AluOp`.
- **Integration role:** Used by printing, parsing, scheduling, validation, and NIR lowering logic.
- **Risks / study notes:** High risk of enum↔table drift; review completeness when adding opcodes/constants.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_alu_defines.h`
- **Purpose:** Core ALU/LDS opcode and flag definitions for the SFN backend IR.
- **Important symbols/config:** `EAluOp`, `AluModifiers`, `AluBankSwizzle`, `AluOp`, `AluInlineConstants`, `ESDOp`, `KCacheLine`, register limits (`g_registers_end`, clause-local range).
- **Dependencies:** `r600_isa.h` hardware constants/macros (`LDS_OP*` mappings).
- **Integration role:** Central contract shared by IR construction, scheduling, and assembler emission.
- **Risks / study notes:** Many hardware-encoded magic values; update paths must keep header enums and `.cpp` maps synchronized.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_alu_readport_validation.cpp`
- **Purpose:** Implements ALU source readport reservation/validation for vector and trans scheduling.
- **Important symbols/config:** `AluReadportReservation`; visitor hierarchy (`ReserveReadport*`); `max_const_readports = 2`; `cycle_vec`/`cycle_trans` mapping tables.
- **Dependencies:** `VirtualValue` subclasses and `AluInstr`; bank swizzle enums.
- **Integration role:** Guards source replacement/splitting/group scheduling against illegal readport usage.
- **Risks / study notes:** Assertion-heavy failure paths; constant/readport limits are strict and hardware-specific, so optimization passes must respect them.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_alu_readport_validation.h`
- **Purpose:** Public API/state container for ALU readport reservation.
- **Important symbols/config:** Readport arrays (`m_hw_gpr`, const bank/chan/address arrays), literal tracking (`m_literals`, `m_nliterals`), scheduling helpers.
- **Dependencies:** `sfn_instr_alu.h` types (`AluInstr`, `AluBankSwizzle`, value classes).
- **Integration role:** Shared by ALU instruction replacement checks and ALU group scheduling.
- **Risks / study notes:** Data structure dimensions are fixed (`4` channels, `3` GPR ports); any architecture variant needs explicit changes.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_assembler.cpp`
- **Purpose:** Lowers SFN IR instructions/blocks to `r600_bytecode` CF/ALU/TEX/VTX/GDS/RAT instructions.
- **Important symbols/config:** `AssamblerVisitor` (visitor-based emitter), `opcode_map`, `ds_opcode_map`, `emit_*` helpers, state flags (`sf_vtx/sf_tex/sf_alu`), jump/callstack tracking.
- **Dependencies:** r600 bytecode APIs (`r600_bytecode_add_*`), many IR instruction classes, `sfn_callstack`, `sfn_conditionaljumptracker`.
- **Integration role:** Final backend emission stage before hardware bytecode consumption.
- **Risks / study notes:** Very stateful; barrier/CF forcing/index loading rules are fragile. Multiple `assert/UNREACHABLE` paths imply hard-fail on malformed IR.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_assembler.h`
- **Purpose:** Thin façade class for invoking assembler lowering.
- **Important symbols/config:** `Assembler::lower(Shader*)`, stored `r600_shader*` and shader key.
- **Dependencies:** `r600_shader_common.h`, `sfn_shader.h`.
- **Integration role:** Entry point used by backend pipeline to run emission.
- **Risks / study notes:** Minimal logic here; behavior is entirely in `sfn_assembler.cpp`.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_callstack.cpp`
- **Purpose:** Tracks control-flow stack usage and computes maximum stack depth for bytecode metadata.
- **Important symbols/config:** `push/pop/update_max_depth`, frame types `FC_PUSH_VPM/FC_PUSH_WQM/FC_LOOP`, gfx-level-specific extra-element rules.
- **Dependencies:** `r600_bytecode` stack info fields.
- **Integration role:** Used during assembler CF emission (`if/loop/push/pop`) to keep stack accounting valid.
- **Risks / study notes:** Hardware-branch-specific formulas are subtle; regressions can cause runtime hangs or invalid stack sizing.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_callstack.h`
- **Purpose:** Declares call-stack accounting helper.
- **Important symbols/config:** `CallStack` API (`push`, `pop`, `update_max_depth`).
- **Dependencies:** `r600_asm.h` for bytecode stack structs/constants.
- **Integration role:** Utility used by assembler control-flow emit logic.
- **Risks / study notes:** Interface is simple; correctness depends on balanced caller usage.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_conditionaljumptracker.cpp`
- **Purpose:** Defers and patches CF jump addresses for `if/else/endif` and loops.
- **Important symbols/config:** `ConditionalJumpTrackerImpl`, `IfFrame`, `LoopFrame`, `fixup_mid`, `fixup_pop`.
- **Dependencies:** `r600_bytecode_cf` and assembler CF IDs/offset conventions.
- **Integration role:** Ensures emitted branch/break/continue targets resolve after full structure emission.
- **Risks / study notes:** Offset handling (`+2` vs extended cases) is sensitive; stack mismatch returns false and can silently break emission flow.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_conditionaljumptracker.h`
- **Purpose:** API for jump target tracking/fixup.
- **Important symbols/config:** `JumpType`, `push/pop/add_mid`.
- **Dependencies:** `r600_asm.h` CF instruction structs.
- **Integration role:** Called from assembler control-flow visitors.
- **Risks / study notes:** Requires strict push/pop discipline by caller for correctness.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_debug.cpp`
- **Purpose:** Logging backend and runtime debug-flag parsing for SFN.
- **Important symbols/config:** `sfn_debug_options`, global `SfnLog sfn_log`, `R600_NIR_DEBUG` parsing, `SfnTrace` begin/end scoped tracing.
- **Dependencies:** `util/u_debug.h`, NIR print helpers.
- **Integration role:** Cross-cutting diagnostics used in IR build/schedule/assembly phases.
- **Risks / study notes:** Global mutable logger is not thread-isolated; default mask toggling (`^= err`) is non-obvious behavior.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_debug.h`
- **Purpose:** Declares SFN logging API and trace macro.
- **Important symbols/config:** `SfnLog::LogFlag` bitmask, templated stream operator, `SFN_TRACE_FUNC`.
- **Dependencies:** NIR headers and C++ stream types.
- **Integration role:** Common debug interface consumed throughout backend source files.
- **Risks / study notes:** Bit allocations include gaps; maintain flag consistency with option table in `.cpp`.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_defines.h`
- **Purpose:** Backend-wide enums for CF opcodes, fetch opcodes/formats, and index modes.
- **Important symbols/config:** `ECFAluOpCode`, `ECFOpCode`/`ECFOpCodeEG`, `EVFetch*` enums, `EBufferIndexMode`.
- **Dependencies:** `r600_isa.h` and `amd_family.h` constants.
- **Integration role:** Shared translation layer between IR semantics and hardware opcode fields.
- **Risks / study notes:** Duplication between generic and EG-specific enums can drift; verify against ISA constants during updates.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_docu.txt`
- **Purpose:** Historical project status/TODO notes for the NIR backend effort.
- **Important symbols/config:** Mentions supported chips (Cayman/Evergreen/NI), optimization TODOs, known hangs and piglit gaps.
- **Dependencies:** Informational only.
- **Integration role:** Developer context for known weak spots (spilling arrays, scheduling/merge reliance).
- **Risks / study notes:** Likely stale; treat as directional context, not source of truth.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr.cpp`
- **Purpose:** Base IR instruction/block infrastructure, dependency readiness logic, equality/comparison visitors, and block-level resource handling.
- **Important symbols/config:** `Instr` lifecycle/flags, `Block::set_type`, kcache reservation (`try_reserve_kcache`), LDS group accounting, parsing helpers (`sel_and_szw_from_string`).
- **Dependencies:** All major instruction subclasses; `KCacheLine`/buffer index definitions.
- **Integration role:** Core IR container semantics used by schedulers, optimizers, and assembler.
- **Risks / study notes:** KCache packing logic is complex and stateful; many assertions imply malformed IR or ordering bugs become hard failures.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr.h`
- **Purpose:** Declares instruction hierarchy, visitors, `Block`, and `Resource` abstractions.
- **Important symbols/config:** `Instr::Flags`, readiness/scheduling APIs, visitor interfaces, `InstrWithVectorResult`, `Resource::resource_index_mode`.
- **Dependencies:** ALU/CF/fetch/value definitions.
- **Integration role:** Primary type contract for all SFN backend passes.
- **Risks / study notes:** Large polymorphic surface; adding a new instruction requires consistent visitor updates across many files.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_alu.cpp`
- **Purpose:** Implements ALU IR behavior and major NIR ALU lowering into SFN ALU instructions/groups.
- **Important symbols/config:** `AluInstr` constructors/printing/splitting/replacement/readiness; `from_nir` opcode switch; many `emit_*` helpers for scalar/trans/64-bit ops.
- **Dependencies:** `alu_ops`/`lds_ops` metadata, `AluGroup`, `Shader`, `ValueFactory`, readport validation.
- **Integration role:** Main semantic bridge from NIR ALU ops to hardware-constrained backend IR.
- **Risks / study notes:** Very high complexity and hardware-specific branching; unsupported/unknown ops assert. Readport/channel rules and multislot transforms are key bug hotspots.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_alu.h`
- **Purpose:** Declares `AluInstr` API, modifiers, source/output modes, and ALU visitor utility.
- **Important symbols/config:** `SourceMod`, `OutputMod`, `Op2Options`, flags APIs, source replacement APIs, split/readport-related methods.
- **Dependencies:** `sfn_instr.h` and ALU defs.
- **Integration role:** Central ALU instruction interface for scheduling, optimization, and assembly.
- **Risks / study notes:** Many mutable knobs (flags, masks, slots) can create invalid combinations if callers bypass invariants.

### `sources/graphics/mesa/src/gallium/drivers/r600/sfn/sfn_instr_alugroup.cpp`
- **Purpose:** Schedules ALU instructions into hardware group slots under channel/readport/indirect-address constraints.
- **Important symbols/config:** `add_instruction`, `add_vec_instructions`, `add_trans_instructions`, `try_readport`, `update_readport_reserver`, static chip config (`s_max_slots`, `s_chip_class`).
- **Dependencies:** `AluReadportReservation`, `AluInstr`, debug logging, chip-class config.
- **Integration role:** Critical scheduler unit that turns independent ALU IR into valid grouped issue packets.
- **Risks / study notes:** Strong state coupling (slot mask, addr/index exclusivity, pin mutation). Revalidation paths (`replace_source`) assume strict group invariants.

