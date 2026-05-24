# Research: sources/graphics/mesa/src/amd/compiler/aco_opt_value_numbering.cpp

Source group: `group-020716-0c6fcd3cb271`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/aco_opcodes.py`

**Purpose**
- Canonical opcode metadata source for ACO: declares instruction formats, classes, operand/definition typing, fixed-register constraints, and per-GFX-generation encodings.
- Builds a global `instructions` table used by code generators (`aco_opcodes_h.py`, `aco_opcodes_cpp.py`).

**Important symbols/config**
- `InstrClass`, `Format`: semantic class + binary encoding format taxonomy.
- `Opcode` namedtuple: per-arch opcode slots (`gfx6`…`gfx12`) with fill-forward behavior in `op(...)`.
- `SrcDestInfo` + constants (`U32`, `F16`, `VCC`, `EXEC_LOHI`, etc.): typed operand/def descriptors.
- `Instruction` class and `insn(...)`: validated registration pipeline.
- Massive per-format opcode sets (`SOP*`, `VOP*`, `SMEM`, `DS`, `MUBUF`, `MIMG`, `FLAT`, `GLOBAL`, `SCRATCH`, etc.) plus pseudo-ops.
- End-of-file duplicate opcode validation, with explicit exception cases.

**Dependencies**
- Python stdlib (`enum`, `collections`, `itertools`, `sys`).
- Contractually tied to C++ side (`aco_op_info`/`aco_ir` expectations) and generator scripts.

**Integration role**
- Single source of truth for generated opcode enums/info tables and backend instruction semantics across AMD GPU generations.

**Risks**
- Drift risk is explicitly called out (“must be kept in sync”).
- Very high maintenance surface: manual per-generation opcode edits can silently break correctness.
- `Format.get_builder_fields()` contains a suspicious unreachable second `return` under `Format.MIMG` (likely stale code path).

**Study notes**
- Start with `Format` helpers (`get_builder_fields`, `get_builder_initialization`) to understand generated C++ instruction payloads.
- Then trace one family (e.g., `VOP2`) from `insn(...)` registration to generator output.

---

## `sources/graphics/mesa/src/amd/compiler/aco_opcodes_cpp.py`

**Purpose**
- Mako template script generating C++ opcode info blob (`aco::Info instr_info`) from `instructions`.

**Important symbols/config**
- `opcode_names = sorted(instructions.keys())`: defines stable enum/table ordering.
- `is_atomic` bitstring: packed atomic-op flag set.
- `operand_mods`: per-op bitmask indicating which operands allow modifiers.
- Emits per-GFX opcode arrays (`gfx7`, `gfx9`, `gfx10`, `gfx11`, `gfx11_7`, `gfx12`) and rich operand/definition metadata.

**Dependencies**
- Imports `instructions` from `aco_opcodes`.
- Requires `mako.template.Template`.
- Output depends on `aco_ir.h` data layout (`aco::Info`, `Format`, `instr_class`, fixed-reg enums).

**Integration role**
- Bridges Python opcode DB into compile-time C++ lookup tables used by optimizer/lowering/scheduler logic.

**Risks**
- Sorting must exactly match enum generation in header script; ordering mismatch would corrupt opcode-indexed tables.
- Bitstring direction (`reversed(opcode_names)`) is easy to regress if refactored.

**Study notes**
- Compare this template with `aco_opcodes_h.py` to verify both use identical `opcode_names` ordering assumptions.

---

## `sources/graphics/mesa/src/amd/compiler/aco_opcodes_h.py`

**Purpose**
- Generates the C++ header enums for opcode ecosystem: base types, fixed registers, formats, instruction classes, and `aco_opcode`.

**Important symbols/config**
- Emits:
  - `enum aco_base_type`
  - `enum fixed_reg`
  - `enum class Format`
  - `enum class instr_class`
  - `enum class aco_opcode` with `last_opcode` and `num_opcodes`.
- Uses same `opcode_names = sorted(instructions.keys())` strategy as cpp generator.

**Dependencies**
- Imports `instructions`, `InstrClass`, `Format`, `AcoBaseType`, `FixedReg` from `aco_opcodes`.
- Uses Mako templating.

**Integration role**
- Defines ABI-stable enum IDs consumed throughout ACO C++ pipeline; must stay index-compatible with generated `instr_info`.

**Risks**
- Any change in name ordering or enum values impacts serialized/array-indexed logic across backend.
- Tight coupling to generated cpp table means partial regeneration can break build/runtime assumptions.

**Study notes**
- Treat header + cpp generation as an atomic pair; review diffs together after opcode changes.

---

## `sources/graphics/mesa/src/amd/compiler/aco_opt_value_numbering.cpp`

**Purpose**
- Implements dominator-tree value numbering + copy-propagation + local DCE for ACO IR (based on Briggs/Cooper/Simpson).

**Important symbols/config**
- `InstrHash` / `InstrPred`: structural hash/equality of instruction RHS (ignores defs as values, but checks format/opcode/operands/modifiers/format payload fields).
- `vn_ctx`: pass state (`expr_values`, `renames`, `uses`, `exec_id`).
- `can_eliminate(...)`: conservatively gates CSE-eligible instructions (blocks side-effecting/unsafe formats).
- `dominates(...)`: dominance plus loop-depth constraints.
- `process_block(...)`: rename operands, exec tracking, call barriers, trivial copy folding, value-numbering replacement.
- `value_numbering(...)`: pass driver with CFG-depth-sensitive `exec_id` updates and phi operand renaming.

**Dependencies**
- `aco_ir.h`, `aco_util.h`.
- Utility APIs: `dead_code_analysis`, `is_dead`, `is_phi`, `dominates_logical`, `get_sync_info`, block kind flags, FP mode compatibility checks.

**Integration role**
- Mid-level optimization pass reducing redundant computations while respecting control-flow/exec-mask semantics and memory ordering constraints.

**Risks**
- Correctness is sensitive to `exec_id` bookkeeping across merges/loops/discards; mistakes can mis-CSE divergent code.
- Hash/equality must remain aligned with instruction field semantics; missing a relevant field can cause unsound replacements.
- Unsupported formats are intentionally excluded; future opcode/format additions require explicit predicate/hash updates.

**Study notes**
- Validate behavior around calls, loop exits, and discard/demote instructions first.
- When extending instruction formats, update both `InstrPred` and `can_eliminate` together to avoid unsafe CSE.

