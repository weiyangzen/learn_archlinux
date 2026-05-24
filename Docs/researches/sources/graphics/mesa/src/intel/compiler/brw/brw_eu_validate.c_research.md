# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_eu_validate.c

Source group: `group-021474-f074eecf4d88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu_emit.c`

- **Purpose:** Core EU instruction emitter for Intel Mesa backend. It builds `brw_eu_inst` words from `brw_reg` abstractions, manages instruction storage/alignment, emits control-flow/send/math helpers, and records relocations.
- **Important symbols/configuration:**
  - Operand encoders: `brw_set_dest`, `brw_set_src0`, `brw_set_src1`.
  - Instruction lifecycle: `brw_append_insns`, `brw_next_insn`, `brw_append_data`, `brw_realign`.
  - ALU constructors: `brw_alu1/2/3`, `ALU1/2/3` macro-generated op wrappers.
  - Complex encoders: `brw_dpas_three_src`, `brw_SEND`, `brw_set_desc_ex`, `brw_BFN`.
  - Flow control patching: `brw_IF/ELSE/ENDIF`, `patch_IF_ELSE`, loop stack helpers.
  - Runtime patch hooks: `brw_add_reloc`, `brw_update_reloc_imm`, `brw_MOV_reloc_imm`.
  - Heavy generation gating via `devinfo->ver` / `verx10` and multiple HW workaround paths.
- **Dependencies:** `brw_eu_inst.h` bitfield setters/getters, `brw_eu.h` codegen/reg/state APIs, `intel_device_info`, and `util/ralloc` (`reralloc` growth).
- **Integration role:** Main bridge from compiler IR lowering/scheduling to final EU machine encoding. Validator/disassembler consume what this file emits; relocation handling supports later patch-time fixups.
- **Risks/hotspots:**
  - Many constraints enforced by `assert` only; release builds rely on callers being correct.
  - Version-specific send/control-flow behavior is fragile (e.g., split send, Gfx11 ELSE workaround, Gfx20+ UGM ex-desc bits).
  - Pointer invalidation hazards are explicitly called out (`next_insn()` may reallocate store).
  - 3-src immediate/type restrictions depend on prior optimization assumptions (e.g., `ADD3` immediate folding).
- **Study notes:** Read alongside `brw_eu_inst.h` field definitions and `brw_eu_validate.c` checks to map “emit-time assumptions” vs “validate-time enforcement.” Focus first on SEND, 3-src, and control-flow patching paths.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu_inst.h`

- **Purpose:** Canonical hardware-format bitfield API for EU instructions (`brw_eu_inst` and compact form). This is the low-level encoding/decoding contract used by emitter, validator, compactor, and disassembler.
- **Important symbols/configuration:**
  - Macro families (`F`, `FC`, `F20`, `FD20`, `FF`, `FK`, `FDC`) generate generation-aware accessors.
  - Core bit ops: `brw_eu_inst_bits`, `brw_eu_inst_set_bits` (and compact variants).
  - Register file/type helpers: `brw_reg_file_to_hw_reg_file`, `*_file_type` helpers, type encode/decode wrappers.
  - Special encodings: 3-src align1/align16, DPAS fields, SEND desc/ex_desc packing, flow JIP/UIP immediates, indirect-address immediate split fields.
  - Opcode mapping wrappers: `brw_eu_inst_set_opcode`, `brw_eu_inst_opcode`.
- **Dependencies:** `brw_eu_defines.h`, `brw_isa_info.h`, `brw_reg_type.h`, `intel_device_info.h`; relies on ISA encode/decode and type encode/decode utilities.
- **Integration role:** Single source of truth for instruction layout across generations (pre-12, 12+, 20+, some 30+ semantics). All higher layers depend on these helpers for correct binary layout.
- **Risks/hotspots:**
  - Macro-heavy logic is hard to audit; subtle generation gates can silently misencode.
  - Discontiguous bitfield mappings (`MD12`, `FDC`/`FD20`) are error-prone.
  - Assertions catch width/range misuse in debug, but misuse may slip in optimized builds.
  - Some fields alias or become constants by generation (`FK`), so wrong accessor choice can corrupt encoding.
- **Study notes:** Build a small map of field families (basic operands, 3-src, DPAS, SEND, branch) and track one field end-to-end from emitter call to raw bit position per generation.

---

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu_validate.c`

- **Purpose:** Instruction legality validator for EU assembly. Decodes raw instructions into a normalized struct and applies PRM/BSpec-derived rule checks, with disasm-integrated error reporting.
- **Important symbols/configuration:**
  - Decode model: `brw_hw_decoded_inst`, `brw_hw_decode_inst`, instruction format enum (`FORMAT_*`).
  - Rule groups: `send_restrictions`, `general_restrictions_*`, mixed float/bfloat checks, region alignment, double-precision restrictions, per-opcode restrictions, send descriptor restrictions, scalar register restrictions.
  - Validation entry points: `brw_validate_instruction`, `brw_validate_instructions` (includes uncompaction path).
  - Error plumbing: `report_error`, `ERROR_IF`/`RETURN_ERROR_IF`.
- **Dependencies:** `brw_eu.h`, `brw_disasm_info.h`, `brw_eu_inst.h` accessors, opcode metadata (`brw_opcode_desc`), device feature/workaround queries.
- **Integration role:** Safety net for backend encoding correctness and spec compliance; also provides actionable diagnostics through disassembly tooling. Closely tied to unit tests (`test_eu_validate.cpp` per file header requirement).
- **Risks/hotspots:**
  - High complexity and evolving hardware rules make false positives/negatives likely if rules drift from specs.
  - Contains explicit TODO/FIXME/assumption areas (not all BSpec constraints fully enforced).
  - Decode-time implied region reconstruction (especially 3-src align1 width inference) can mismatch edge encodings.
  - Check ordering matters: decode errors short-circuit later semantic checks.
- **Study notes:** Trace one opcode family (e.g., SEND, DPAS, MUL, mixed-float MATH) from decode to all related checks; cross-compare with emit-side asserts to find gaps where invalid encodings could be emitted but only caught here.

