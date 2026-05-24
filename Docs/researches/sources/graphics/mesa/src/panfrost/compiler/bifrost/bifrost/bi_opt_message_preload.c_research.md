# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_opt_message_preload.c

Source group: `group-021722-db1a8a869409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_disasm.h`

- **Purpose**: Declares Bifrost instruction disassembly entry points for FMA/ADD halves, destination decoding, and source pretty-printing.
- **Important symbols/config**: `bi_disasm_fma`, `bi_disasm_add`, `bi_disasm_dest_fma`, `bi_disasm_dest_add`, `dump_src`; forward-declared `struct bi_constants` and `struct bifrost_regs` show disassembly depends on decoded register/control state plus constant/modifier metadata.
- **Dependencies**: Uses `FILE *` I/O and Bifrost-specific register/constant structs defined elsewhere.
- **Integration role**: API layer consumed by `disassemble.c` to print per-tuple decoded assembly from packed clause bits.
- **Risks**: Interface is tightly coupled to bit-level decode conventions (staging register, branch offset, “first/last” tuple semantics); mismatches with packer/ISA tables will silently mis-disassemble.
- **Study notes**: Read alongside `disassemble.c` and register control LUT definitions to understand source index mapping and temp/staging naming (`t0/t1`).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_opt_message_preload.c`

- **Purpose**: Late IR optimization for Bifrost v7 message preloading; detects eligible varying/texture message ops and rewrites them to consume preloaded registers.
- **Important symbols/config**: `bi_is_regfmt_float`, `bi_can_interp_at_sample`, `bi_can_preload_ld_var`, `bi_is_var_tex`, main pass `bi_opt_message_preload`; hard cap `nr_preload == 2`; writes `ctx->info.bifrost->messages[]`.
- **Dependencies**: Builder helpers (`bi_builder.h`), opcode/sample/register-format enums, register counting and collect/move construction utilities.
- **Integration role**: Transforms first-block message instructions before packing/scheduling output metadata is finalized; communicates preload plan through driver-visible shader info.
- **Risks**: Semantic assumptions around `.center` vs `.sample` interpolation rely on spec interpretation; only first block scanned; partial TODO for `+VAR_TEX` behavior suggests feature incompleteness.
- **Study notes**: Verify downstream consumers of `messages[]` and confirm architecture gating (comment says v7-only) is enforced at pass pipeline level.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_pack.c`

- **Purpose**: Final backend emission pass converting scheduled Bifrost IR clauses/tuples into binary words, including header encoding, register slot packing, constants placement, and branch fixups.
- **Important symbols/config**: `bi_pack_header`, slot assignment (`bi_assign_slot_read`, `bi_assign_slots`), register mode packing (`bi_pack_register_mode`, `bi_pack_registers`), clause/format emitters (`bi_pack_format`, `bi_pack_clause`), branch relocation (`bi_assign_branch_offset`), entrypoint `bi_pack`.
- **Dependencies**: ISA structs/LUTs (`bifrost_header`, `bifrost_regs`, clause format tables), dynamic array emission utilities, scheduled clause metadata (dependencies, staging barriers, constants, pcrel index).
- **Integration role**: Consumes scheduled + scoreboarded clauses and emits machine code consumed by GPU; also records blend return offsets and lowers `TEXC_DUAL` to hardware form just before emission.
- **Risks**: Many invariant-heavy asserts and bit tricks (e.g., “63-x”, mode remapping, packed 78-bit tuples); bugs can become invalid encodings or wrong control flow. Constant/format positional logic is complex and architecture-sensitive.
- **Study notes**: Trace one clause end-to-end: tuple regs/fma/add -> subwords -> 128-bit clause chunks -> extra constant quads. Cross-check against `disassemble.c` decoding symmetry.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_schedule.c`

- **Purpose**: Core post-RA scheduler: builds dependency graph, forms tuples/clauses under Bifrost constraints, handles pseudo-op lowering for pairing, allocates tuple FAU/constants, and rewrites passthrough usage.
- **Important symbols/config**: worklist/dependency structs, `bi_create_dependency_graph`, schedulability checks (`bi_instr_schedulable`), chooser/cost (`bi_choose_index`, `bi_instr_cost`), clause builder (`bi_schedule_clause`), FAU lowering (`bi_lower_fau`), top-level `bi_schedule`.
- **Dependencies**: Opcode property tables, liveness (`bi_postra_liveness`), builder mutation utilities, tuple/clause IR data structures, debug flags (`BIFROST_DBG_*`), NIR float-control mode for FTZ compatibility.
- **Integration role**: Produces packed-ready clause IR ordering and tuple structure consumed by scoreboard and pack passes; enforces message-per-clause, temp passthrough hazards, constant merging/modifiers.
- **Risks**: Constraint space is dense (reads/writes/temp hazards/staging/message/last-tuple limits); wrong predicate can cause unschedulable leftovers or illegal encodings. Numerous pseudo-lowerings alter instruction streams mid-schedule.
- **Study notes**: Start from `bi_schedule_block` and follow one clause formation loop; then study constant merge/modifier path and passthrough rewrites, since those directly affect `bi_pack` correctness.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/bi_scoreboard.c`

- **Purpose**: Assigns scoreboard slots and inter-clause dependency/staging-barrier bits after scheduling.
- **Important symbols/config**: slot constants (`BI_NUM_*`, serial slot), serialization predicate `bi_should_serialize`, slot choice `bi_choose_scoreboard_slot`, mask builders `bi_instr_read_mask`/`bi_instr_write_mask`, dependency propagation `bi_assign_scoreboard`.
- **Dependencies**: Clause message metadata from scheduler, opcode message properties, CFG/worklist utilities for forward dataflow across blocks.
- **Integration role**: Fills `clause->scoreboard_id`, `dependencies`, and `staging_barrier`, which `bi_pack_header` encodes into hardware header fields.
- **Risks**: Current policy is intentionally conservative (serializing varying/memory-like ops); correctness-first but may reduce performance. Subtle staging read/write tracking errors could cause hazards.
- **Study notes**: Compare local clause hazard handling (`bi_set_dependencies`) with cross-block fixed-point propagation (`scoreboard_block_update`) to see where waits originate.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/disassemble.c`

- **Purpose**: Binary disassembler for Bifrost clauses; decodes packed clause formats/tags, registers, constants/modifiers, and emits readable per-clause/per-instruction text.
- **Important symbols/config**: bit extractor `bits`, clause parser `dump_clause`, header/register printers (`dump_header`, `dump_regs`, `DecodeRegCtrl`), constant modifier decode tables (`M1_table`, `M2_table`, `decode_M`), top-level `disassemble_bifrost`.
- **Dependencies**: ISA layout structs/LUTs (`bifrost_header`, `bifrost_regs`, `bifrost_reg_ctrl_lut`, clause format semantics), helper API from `bi_disasm.h`, print-name helpers.
- **Integration role**: Debug/validation tool for backend output; acts as practical inverse of packer encoding decisions.
- **Risks**: Tag/format decode logic is dense and assertion-heavy; unsupported or malformed encodings hit `UNREACHABLE`. Any drift from pack-side conventions leads to misleading diagnostics.
- **Study notes**: Pair with `bi_pack.c` to confirm encode/decode symmetry for headers, constants (M modifiers), and tuple register control edge cases (first tuple and `r2==r3` behavior).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost/disassemble.h`

- **Purpose**: Public header exposing Bifrost disassembly entrypoint.
- **Important symbols/config**: `disassemble_bifrost(FILE *fp, const void *code, size_t size, bool verbose)`.
- **Dependencies**: Standard C types and `FILE`; implementation in `disassemble.c`.
- **Integration role**: Lightweight interface for tools/tests/debug paths needing textual decode of compiled Bifrost code blobs.
- **Risks**: Minimal by itself; behavior/compatibility risks live in implementation and ISA evolution.
- **Study notes**: Use as API boundary marker; detailed semantics are entirely in `disassemble.c`.

