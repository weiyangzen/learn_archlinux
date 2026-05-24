# Research: sources/graphics/mesa/src/imagination/vulkan/pds/pvr_rogue_pds_encode.h

Source group: `group-021449-abef71492626`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_disasm.c`
- **Purpose:** Decodes raw 32-bit PDS instruction words into typed IR structs (`struct pvr_instruction` and per-op subclasses) and provides per-type cleanup.
- **Important symbols/configuration:** `pvr_pds_disassemble_instruction2()` is the top-level opcode router; `pvr_pds_disassemble_regs*()` functions decode operand register classes; `pvr_pds_free_instruction()` dispatches to type-specific free helpers; `PVR_TYPE_OPCODE*` bits drive A/B/C/SP opcode family selection.
- **Dependencies:** Uses field masks/shifts from `pvr_rogue_pds_defs.h`, encode/decode helpers from `pvr_rogue_pds_encode.h`, IR definitions from `pvr_rogue_pds_disasm.h`, and `BITFIELD_BIT` from `util/macros.h`.
- **Integration role:** Forms the parsing half of the PDS tooling pair, feeding `pvr_pds_printer.c` with structured instruction objects and supporting debug/introspection of generated programs.
- **Risks:** Heavy dynamic allocation plus `assert()`-on-OOM behavior; `error_reg_range()` allocates `error.text` with unclear ownership; unknown opcodes may return `NULL` and callers must handle; decode correctness depends on exact mask/shift table consistency with defs.
- **Study notes:** Trace one opcode end-to-end (e.g., `DDMAD` or `SFTLP64`) through bit extraction, operand class mapping, and free path to validate IR lifecycle and signed/immediate handling.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pds_printer.c`
- **Purpose:** Converts disassembled IR instructions/operands into human-readable assembly-like strings for logs/debug dumps.
- **Important symbols/configuration:** `pvr_pds_disassemble_instruction()` is the central print dispatcher; `pvr_pds_disassemble_operand()` formats register/literal operands; opcode-specific formatters (`*_add32`, `*_ddmad`, `*_bra`, etc.) encode semantic text conventions.
- **Dependencies:** Consumes IR types/enums from `pvr_rogue_pds_disasm.h`; uses macro-generated string tables (`PVR_PDS_LOP`, `PVR_PDS_DOUT_DSTS`); optional output path via `mesa_logd` when `DUMP_PDS` is enabled.
- **Integration role:** User-facing/debug-facing view layer for the disassembler and encoder output; useful for validating generated pipeline programs.
- **Risks:** Formatting assumes enum values are valid indices; LD/ST formatting is intentionally partial (`?` placeholders), so output is not a full semantic memory decode; no structural validation beyond null instruction guard.
- **Study notes:** Compare printed text against expected opcode semantics in `pvr_rogue_pds_defs.h` to verify condition codes, predicate handling, and immediate shift direction rendering.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_pipeline_pds.c`
- **Purpose:** Builds executable PDS programs and constant maps for Vulkan pipeline tasks, primarily vertex primary programs and descriptor upload programs.
- **Important symbols/configuration:** Register encoding helpers (`R32_*`, `R64_*`); allocation helpers `pvr_find_constant2()` and `pvr_get_temps2()`; write-state helpers for variable-size const-map entries; `PVR_PDS_MODE_TOGGLE` supports “count-only” vs “emit-code” modes.
- **Dependencies:** Relies on device feature checks (`PVR_HAS_FEATURE`), instruction encoders from `pvr_rogue_pds_encode.h`, ISA constants from `pvr_rogue_pds_defs.h`, and PDS data structures from `pvr_pds.h`/`pvr_types.h`.
- **Integration role:** Core codegen stage connecting high-level pipeline input (`*_program_input`) to low-level PDS code/data plus a driver-consumable map describing per-draw constants/buffers.
- **Risks:** Very stateful flow with many flag/feature branches; correctness depends on synchronized tracking of `running_dma_count`, const usage masks, and map entry sizing; most bounds safety is assert-based; robust vertex fetch paths are particularly complex and regression-prone.
- **Study notes:** Read this file with a concrete scenario matrix (direct vs indirect draw, robust fetch on/off, DDMADT feature on/off) and verify generated instruction/count/const-map invariants for each branch.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_rogue_pds_defs.h`
- **Purpose:** Canonical ISA definition header for Rogue PDS: opcodes, field masks/shifts, register ranges, predicate values, and semantic comments.
- **Important symbols/configuration:** Opcode families (`OPCODEA/B/C/SP`), register class ranges (`REGS32/64/...`), DOUT/DDMAD/STM field layouts, condition/predicate enums, and immediate masks.
- **Dependencies:** Consumed by both encoder/disassembler and pipeline codegen; effectively the single source of bit layout truth for this subsystem.
- **Integration role:** Contract layer that keeps encode, decode, pretty-print, and program generators aligned to hardware instruction formats.
- **Risks:** Macro-heavy and manually maintained; any mask/shift mismatch propagates silently across codegen/disasm; comments encode critical semantics that are easy to diverge from implementation.
- **Study notes:** Treat as a reference spec; when debugging instruction bugs, first confirm field width/alignment and register-class ranges here before touching generator logic.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_rogue_pds_disasm.h`
- **Purpose:** Defines the PDS disassembly IR, instruction/operand enums, debug-print macros, and disassembler/printer public APIs.
- **Important symbols/configuration:** X-macro tables (`PVR_INSTRUCTIONS`, `PVR_PDS_OPERAND_TYPES`, `PVR_PDS_LOP`, `PVR_PDS_DOUT_DSTS`) generate enums and string-mapping structure; instruction structs (`pvr_add`, `pvr_ddmad`, etc.); error model via `struct pvr_dissassembler_error` and `PVR_ERR_CALLBACK`.
- **Dependencies:** Includes `util/log.h` for optional debug dumping; shared by encoder, disassembler, printer, and generator code.
- **Integration role:** Shared data model boundary: encode/decode helpers and debug tooling all speak this IR/API.
- **Risks:** Optional instructions in `PVR_INSTRUCTIONS` are macro-toggled (e.g., empty `PVR_INSTRUCTION_STMP`), so enum ordering depends on macro expansion discipline; ownership/lifetime expectations for nested pointers are implicit.
- **Study notes:** Keep this header open while reading disasm/printer C files; it is the schema for all casts and switch dispatches.

## FILE: `sources/graphics/mesa/src/imagination/vulkan/pds/pvr_rogue_pds_encode.h`
- **Purpose:** Inline instruction encoder library plus small register-range decoder helpers used by disassembly and codegen.
- **Important symbols/configuration:** `pvr_pds_inst_encode_*` functions for each opcode form (`add32/64`, `mad`, `cmp/cmpi`, `ddmad`, `dout`, `bra`, SP ops); range classifiers (`pvr_pds_inst_decode_field_range_*`) for register class validation.
- **Dependencies:** Bit definitions from `pvr_rogue_pds_defs.h`; debug hooks/macros from `pvr_rogue_pds_disasm.h`; utility attributes/macros from `util/macros.h`.
- **Integration role:** Central assembly emitter used heavily by `pvr_pipeline_pds.c`; also supports decode-side operand-class checking.
- **Risks:** Header-only inline API makes consistency critical across translation units; encode helpers do minimal validation beyond masking, so callers must supply correctly typed/register-aligned operands.
- **Study notes:** For any suspected codegen bug, reconstruct the final word by following one encoder function’s field writes and compare against the matching defs comments/masks.

