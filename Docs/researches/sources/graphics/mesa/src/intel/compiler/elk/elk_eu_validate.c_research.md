# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_eu_validate.c

Source group: `group-021493-9695f437b1ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/graphics/mesa/src/intel/compiler/elk/elk_eu_validate.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/intel/compiler/elk/elk_eu_validate.c)

- **Purpose**
  - Implements EU shader-assembly validation for Intel generations, enforcing PRM-style encoding/region/type/opcode rules before execution.
  - Aggregates human-readable validation errors and can annotate disassembly output.
  - Header explicitly requires strong unit-test coverage (mentions `test_eu_validate.cpp`) because false positives/negatives are costly.

- **Important symbols/configuration**
  - `struct string`, `cat`, `CAT`, `ERROR_IF`, `CHECK`: lightweight error-buffer and deduplicated error accumulation.
  - Entry points:
    - `elk_validate_instruction(...)`: validates one decoded instruction.
    - `elk_validate_instructions(...)`: walks instruction stream, uncompacts compact instructions, validates each.
  - Central rule families (each returns `struct string`):
    - `invalid_values`, `sources_not_null`, `send_restrictions`
    - `general_restrictions_based_on_operand_types`
    - `general_restrictions_on_region_parameters`
    - `special_restrictions_for_mixed_float_mode`
    - `region_alignment_rules`
    - `vector_immediate_restrictions`
    - `special_requirements_for_handling_double_precision_data_types`
    - `instruction_restrictions`
    - `send_descriptor_restrictions`
  - Generation/platform gating is pervasive via `devinfo->ver`, `devinfo->verx10`, `devinfo->platform`, and capability flags (`has_64bit_float`, `has_64bit_int`).
  - Encoding helpers model EU region math: `STRIDE`, `WIDTH`, `is_packed`, `is_linear`, `align1_access_mask`, `registers_read`, `execution_type`.

- **Dependencies**
  - Includes `elk_eu.h` for instruction decode/accessors, opcode/type enums, platform info, compact/uncompact helpers.
  - Includes `elk_disasm_info.h` for error annotation (`elk_disasm_insert_error`).
  - Relies on many external decode helpers (`elk_inst_*`, `elk_opcode_desc`, `elk_num_sources_from_inst`, etc.).

- **Integration role**
  - Sits on compiler backend validation boundary: catches ISA-invalid instruction encodings/semantics before hardware.
  - Designed for both pass/fail boolean result and developer diagnostics in disassembly tooling.
  - Check ordering matters: `invalid_values` first, then deeper semantic checks only when basic encoding is sane.

- **Risks / maintenance hotspots**
  - Heavy generation-specific branching and PRM interpretation assumptions; easy to regress when adding new GPU generations.
  - Several explicit uncertainty markers (`FIXME`, “assume rule applies”, “later patch”) indicate known semantic gray areas.
  - Some checks intentionally conservative (e.g., packed-word exception handling, mixed-float interpretations), which can reject hardware-accepted edge cases.
  - Error-string building uses repeated `realloc` without explicit allocation-failure handling.

- **Study notes**
  - Best reading path: start at `elk_validate_instruction`, then each `CHECK(...)` function in call order.
  - For debugging a failed instruction, map error text back to the specific rule function; most messages are directly tied to PRM statements in comments.
  - Pay attention to 3-source behavior: multiple paths intentionally skip or defer validation for 3-src instructions.

