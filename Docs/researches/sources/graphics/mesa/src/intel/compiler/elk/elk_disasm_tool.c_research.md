# Research: sources/graphics/mesa/src/intel/compiler/elk/elk_disasm_tool.c

Source group: `group-021491-792a4a71c973`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_disasm.c`
- **Purpose:** Core textual disassembler for Intel EU instructions (`elk_inst`) across generations, including operand formatting, control-flow label rendering, and SEND message descriptor decoding.
- **Important symbols/configuration:** `elk_disassemble_inst`, `elk_disassemble_find_end`, `elk_disassemble_with_errors`; feature gates `elk_has_jip`, `elk_has_uip`, `elk_has_branch_ctrl`; large per-gen string tables for opcodes/modifiers/SFID/message types; global `column` for aligned output.
- **Dependencies:** Heavy use of `elk_inst_*` bitfield accessors, `elk_opcode_desc()` from ISA info, descriptor helpers from `elk_eu.h` (`elk_*_desc_*`, `lsc_*`), labels/validation from disasm-info and EU code, `ralloc`.
- **Integration role:** Main decode/print engine used by both library disassembly paths and CLI tooling; also used in debug validation/error reporting flows.
- **Risks:** Very branch-heavy per-generation logic; easy to regress decode correctness when adding opcodes/SFIDs; some unsupported paths are textual fallbacks; global `column` makes formatting state non-reentrant; partial TODO/FINISHME logic (e.g., ternary region width comment, branch control “join” note).
- **Study notes:** Best read top-down by pipeline: opcode/features -> dst/src decode helpers -> immediate decode -> SEND descriptor decode -> trailing instruction controls.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_disasm.h`
- **Purpose:** Public disassembly API declarations (single-inst, range disassembly, label building, error-aware disassembly).
- **Important symbols/configuration:** `elk_disassemble_inst`, `elk_disassemble`, `elk_disassemble_with_labels`, `elk_disassemble_with_errors`, `elk_disassemble_find_end`, label helpers.
- **Dependencies:** Relies on opaque `elk_isa_info`, `elk_inst`, and `elk_label` types; used by EU core, debug paths, and standalone tool.
- **Integration role:** Boundary header connecting codegen/validation/CLI to disassembly implementation.
- **Risks:** API is low-level and pointer/offset-based; callers must provide correct instruction range and device-specific ISA setup.
- **Study notes:** Use this as the entry-point map before diving into `elk_disasm.c` and `elk_eu.c`.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_disasm_info.c`
- **Purpose:** Maintains disassembly annotation metadata (`inst_group` list), CFG block boundaries, and validation error placement; prints annotated assembly dumps.
- **Important symbols/configuration:** `elk_dump_assembly`, `elk_disasm_initialize`, `elk_disasm_new_inst_group`, `elk_disasm_annotate`, `elk_disasm_insert_error`; `use_tail` workaround for gfx6+ `DO` pseudo-flow.
- **Dependencies:** CFG structures (`elk_cfg_t`, block links), NIR printing, disassembler API, intel debug flags, `ralloc`/`brw_list`.
- **Integration role:** Bridges backend IR/CFG context with textual disassembly so dumps include block topology and instruction annotations.
- **Risks:** Linked-list surgery in `elk_disasm_insert_error` is subtle; correctness depends on stable offset ordering and matching group boundaries.
- **Study notes:** Follow how groups are created/consumed together with `elk_validate_instructions` and `elk_dump_assembly`.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_disasm_info.h`
- **Purpose:** Data model and API for disassembly annotation groups and per-pass disassembly context.
- **Important symbols/configuration:** `struct inst_group` (offset, error, CFG start/end, IR/annotation), `struct elk_disasm_info` (group list, ISA/CFG, block cursor), and helper prototypes.
- **Dependencies:** `brw_list` for intrusive list links; forward declarations for CFG/backend instruction types.
- **Integration role:** Shared contract between codegen/validator/disassembler for attaching metadata to instruction offsets.
- **Risks:** `inst_group` carries mixed responsibilities (errors + CFG + annotation), increasing coupling across debug/validation paths.
- **Study notes:** Keep this open while reading `elk_disasm_info.c` and compaction offset rewrites in `elk_eu_compact.c`.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_disasm_tool.c`
- **Purpose:** Standalone CLI utility to disassemble EU binaries or C-literal instruction arrays for a specified Intel platform.
- **Important symbols/configuration:** option parsing (`--input-path`, `--type`, `--gen`), readers `i965_disasm_read_binary` / `i965_disasm_read_c_literal_file`, and final call to `elk_disassemble_with_labels`.
- **Dependencies:** device lookup (`intel_device_name_to_pci_device_id`, `intel_get_device_info_from_pci_id`), ISA init (`elk_init_isa_info`), dynamic array helper for C-literal parsing.
- **Integration role:** External debugging/test harness around the same disassembler library used internally.
- **Risks:** Input parser is strict and format-sensitive; `fopen(...,"r")` for binary is platform-sensitive (fine on Linux); minimal diagnostics for malformed streams.
- **Study notes:** Useful quick repro entrypoint when testing disassembly behavior without full compiler pipeline.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu.c`
- **Purpose:** Core EU support layer: codegen state defaults, label/disassembly orchestration, shader binary dump/override helpers, ISA opcode mapping, and opcode/source-count queries.
- **Important symbols/configuration:** `elk_init_codegen`, default state setters, `elk_find_label`/`elk_create_label`/`elk_label_assembly`, `elk_disassemble*` wrappers, static `opcode_descs[]`, `elk_init_isa_info`, `elk_num_sources_from_inst`.
- **Dependencies:** `elk_eu.h` interfaces, disassembler functions, instruction compact/uncompact paths, debug/env helpers, filesystem I/O, reloc/validation helpers.
- **Integration role:** Central glue between instruction emission, ISA metadata, control-flow labeling, and debug disassembly output.
- **Risks:** Multi-role file with high coupling; many generation-specific branches/assert assumptions; assembly override path mutates program size/layout and must stay consistent with validation.
- **Study notes:** Read in two passes: (1) state/utility helpers, (2) opcode table + ISA initialization logic.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu.h`
- **Purpose:** Primary EU public interface and inline helper library for instruction encoding, descriptor construction/parsing, LSC helpers, codegen structs, and backend entrypoints.
- **Important symbols/configuration:** `struct elk_codegen`, `struct elk_insn_state`, `struct elk_label`; many `elk_*_desc*` helpers (sampler/dataport/fb/urb/lsc), control-flow helpers, compaction/validation prototypes, `elk_jump_scale`.
- **Dependencies:** `elk_inst.h`, `elk_isa_info.h`, `elk_eu_defines.h`, reg/compiler headers, and generated/accessor macros (`GET_BITS`/`SET_BITS`).
- **Integration role:** Shared contract across almost all ELK compiler components; disassembler relies on the same descriptor decode helpers to print SEND semantics.
- **Risks:** Large inline surface with extensive generation-specific asserts; easy to misuse descriptor helpers if devinfo/version constraints are not respected.
- **Study notes:** Pair encode/decode helper families with disassembler message print paths to verify semantic consistency.

### `sources/graphics/mesa/src/intel/compiler/elk/elk_eu_compact.c`
- **Purpose:** Implements instruction compaction/uncompaction across generations (G45+), including table-driven bit remapping, immediate compaction rules, and post-compaction control-flow/reloc fixups.
- **Important symbols/configuration:** per-gen mapping tables; `compaction_state`; `try_compact_instruction`, `elk_try_compact_instruction`, `uncompact_instruction`, `elk_uncompact_instruction`; `precompact`; `elk_compact_instructions`; jump fixups (`update_uip_jip`, `update_gfx4_jump_count`).
- **Dependencies:** EU opcode/bitfield accessors, disassembler/debug hooks, disasm-info groups (offset rewrites), reloc tables, generation/platform metadata.
- **Integration role:** Size/perf optimization pass after instruction emission, with correctness-critical updates to branch targets, offsets, and debug group mapping.
- **Risks:** Extremely bit-layout-sensitive and generation-fragile; control-flow target adjustment depends on accurate compacted-count bookkeeping; special cases for immediate and 3-src encodings are easy regression points.
- **Study notes:** Validate understanding by tracing one instruction through `precompact -> try_compact -> uncompact -> compare`, then trace CFG jump fixup logic in `elk_compact_instructions`.

