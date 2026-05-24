# Research: sources/graphics/mesa/src/intel/compiler/brw/brw_disasm_tool.c

Source group: `group-021473-4c19ab014ad5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_disasm_tool.c`
- **Purpose:** Standalone CLI disassembler for Intel EU binaries/C-literal blobs (Gfx9+), wrapping Mesa BRW disassembly APIs.
- **Important symbols/config:**
  - `opt_input_type` / `input_type`: selects `bin` vs `c_literal`.
  - `--gen` parsed via `intel_device_name_to_pci_device_id()`, then `intel_get_device_info_from_pci_id()`.
  - `i965_disasm_read_binary()` and `i965_disasm_read_c_literal_file()` load input buffer.
  - `brw_init_isa_info()` + `brw_disassemble_with_labels()` perform decode/print.
- **Dependencies:** `brw_disasm.h`, `brw_isa_info.h`, `intel_device_info`, `u_dynarray`, libc file/getopt APIs.
- **Integration role:** Developer/tooling entrypoint using the same ISA/disasm core used by compiler internals.
- **Risks:**
  - C-literal parsing is strict (`fscanf` format-sensitive).
  - Input file opened with `"r"` (not binary mode), potentially platform-sensitive.
  - `--help`/missing args path exits `0` even when required args missing.
- **Study notes:** Good first file to understand tool-facing flow: platform selection -> ISA init -> decode with labels.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu.c`
- **Purpose:** Core EU utility implementation: condition helpers, codegen state defaults, shader bin dump/override, label discovery, disassembly loop, ISA opcode mapping.
- **Important symbols/config:**
  - `brw_negate_cmod()`, `brw_swap_cmod()`.
  - `brw_init_codegen()` initializes instruction store/stacks/default state.
  - `brw_disassemble_with_labels()` + `brw_disassemble()` drive readable output.
  - `opcode_descs[]` + `brw_init_isa_info()` build IR/HW opcode lookup per gfx version.
  - `brw_num_sources_from_inst()` handles opcode/mathy special cases.
- **Dependencies:** `brw_eu.h`, `brw_disasm.h`, `intel_debug`, `ralloc`, device info + instruction accessors.
- **Integration role:** Bridges low-level instruction encoding/decoding and higher-level compiler passes; shared by disasm tool and backend.
- **Risks:**
  - Many correctness assumptions guarded by `assert`/`UNREACHABLE`.
  - Assembly override path trusts external binary size/alignment.
  - Label/disasm traversal depends on valid compact/uncompact decoding.
- **Study notes:** `opcode_descs[]` + `brw_init_isa_info()` are the key map for generation-aware opcode interpretation.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu.h`
- **Purpose:** Main EU backend interface: codegen state structs, instruction emit API, compaction/validation declarations, and dense inline descriptor builders.
- **Important symbols/config:**
  - `struct brw_codegen`, `struct brw_insn_state`, push/pop state model.
  - Message descriptor builders: `brw_message_desc`, sampler/dataport/fb/LSC helpers.
  - LSC utility helpers (`lsc_msg_desc*`, size/vector/address helpers).
  - Scheduling model helpers (`tgl_swsb` usage declared here; encoding in defines header).
- **Dependencies:** `brw_eu_inst.h`, `brw_isa_info.h`, `brw_eu_defines.h`, `intel_wa.h`, `bitset`.
- **Integration role:** Contract layer for instruction emitters, validator/compactor, and backend lowering passes.
- **Risks:**
  - Very assert-heavy inline API; misuse in release builds may silently produce bad bitfields.
  - Extensive generation branching increases maintenance cost and regression surface.
- **Study notes:** Treat this as the “public surface” of BRW EU backend; pair with `brw_eu.c` for behavior and `brw_eu_defines.h` for constants.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu_compact.c`
- **Purpose:** Implements instruction compaction/uncompaction across generations (Gfx9/11/12/XeHP/Xe2), including control-flow offset fixups post-compaction.
- **Important symbols/config:**
  - Large per-gen mapping tables (`*_control_index_table`, `*_datatype_table`, `*_subreg_table`, source index tables).
  - `compaction_state` + `compaction_state_init()` choose tables by device generation.
  - `try_compact_instruction()` / `brw_try_compact_instruction()`.
  - `uncompact_instruction()` / `brw_uncompact_instruction()`.
  - `precompact()` canonicalizes some encodings to improve compactability.
  - `brw_compact_instructions()` rewrites stream, fixes JIP/UIP/relocs/group offsets.
- **Dependencies:** `brw_eu.h`, disasm helpers for debug diffing, `INTEL_DEBUG(DEBUG_NO_COMPACTION)`.
- **Integration role:** Late backend size/perf optimization pass; essential for instruction-cache efficiency and final binary layout.
- **Risks:**
  - Highly table-driven and generation-specific; small table/bitfield mismatch can corrupt codegen.
  - Complex branch-target adjustment logic is correctness-critical.
  - Memory allocations via `calloc` are not explicitly checked for NULL.
- **Study notes:** For debugging control-flow issues after compaction, focus on `update_uip_jip()` and final relocation/group-offset rewrite loops.

### `sources/graphics/mesa/src/intel/compiler/brw/brw_eu_defines.h`
- **Purpose:** Canonical constants/macros/enums for EU encoding, opcodes, message formats, LSC semantics, and SWSB scheduling.
- **Important symbols/config:**
  - Bit helpers: `INTEL_MASK`, `SET_BITS`, `GET_BITS`.
  - Core enums: `opcode`, `brw_conditional_mod`, `brw_predicate`, `brw_reg_file`, stride/width/exec size.
  - Message/descriptor constants for sampler/dataport/URB/RT/LSC.
  - `struct tgl_swsb` + `tgl_swsb_encode()/decode()` for sched dependency encoding.
- **Dependencies:** `util/macros.h`, `intel_device_info.h`, stdint/stdlib.
- **Integration role:** Shared semantic baseline used by emitters, disassembler, compactor, validator, and IR-lowering logic.
- **Risks:**
  - Macro bit math must be used with valid ranges; incorrect field widths can silently truncate in non-assert builds.
  - Massive cross-generation constant surface makes accidental misuse easy.
- **Study notes:** Keep this open as reference when reading emit/compact/disasm code; most “magic numbers” elsewhere resolve to this header.

