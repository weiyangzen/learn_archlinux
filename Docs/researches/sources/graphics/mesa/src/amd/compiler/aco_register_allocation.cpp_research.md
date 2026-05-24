# Research: sources/graphics/mesa/src/amd/compiler/aco_register_allocation.cpp

Source group: `group-020719-975812d17736`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/amd/compiler/aco_register_allocation.cpp`
- Purpose: Main ACO register allocator pass. Assigns physical SGPR/VGPR locations to SSA temps, repairs SSA when renaming/splitting happens, emits `p_parallelcopy`, handles fixed/tied operands, vector packing, subdword placement, call/return ABI constraints, and final register counts.
- Important symbols/configuration: `ra_ctx`, `assignment`, `RegisterFile`, `DefInfo`, `PhysRegInterval`, `parallelcopy`, `vector_info`; core allocators `get_reg_simple()`, `get_reg_impl()`, `get_reg()`, `get_reg_create_vector()`; rename/copy machinery `update_renames()`, `rename_operands_for_copy()`; CFG/phi handling `init_reg_file()`, `get_regs_for_phis()`, `handle_loop_phis()`; linear VGPR path `alloc_linear_vgpr()`/`compact_linear_vgprs()`; encoding tweaks `optimize_encoding_*`; entrypoint `register_allocation()`.
- Dependencies: `aco_ir.h`, util bitset/enum helpers, extensive reliance on IR helpers (`instr_info`, opcode/format utilities, dominance/live info, ABI-preserved/clobbered sets, wave/register limit queries).
- Integration role: Late backend pass after liveness/scheduling-style demand metadata exists; writes physical registers into operands/defs, injects move/split/recreate pseudos, updates `program->config->{num_vgprs,num_sgprs}`, and marks `CompilationProgress::after_ra`.
- Risks: High algorithmic complexity with many special cases (subdword SDWA/opsel rewrites, hardware bugs, VCC/M0 restrictions, linear VGPR partitioning). Correctness depends on tight invariants between register file state, kill flags, and rename maps; comments explicitly warn about copy-kill assumptions.
- Study notes: Start from `register_allocation()` control flow, then trace helper families in order: affinities -> block init/phis -> operand fixing -> definition allocation -> copy emission -> final cleanup. `print_regs()`/`print_reg()` are useful for invariant debugging.

### `sources/graphics/mesa/src/amd/compiler/aco_reindex_ssa.cpp`
- Purpose: Renumbers SSA temp IDs densely and consistently across the program.
- Important symbols/configuration: `idx_ctx` (`temp_rc`, `renames`), `reindex_defs()`, `reindex_ops()`, `reindex_program()`, public `reindex_ssa()`.
- Dependencies: `aco_ir.h`; uses block/instruction traversal and program temp metadata (`peekAllocationId()`, `program->temp_rc`, special temp members).
- Integration role: Canonicalization/cleanup pass after transformations that may leave sparse IDs; also rewrites liveness sets (`live_in`) to new IDs.
- Risks: Requires def-before-use renaming discipline; handled by two-phase phi logic (defs first, phi ops later). Missing any temp-bearing program member would desynchronize metadata.
- Study notes: Verify remapped fields beyond instructions: `private_segment_buffers`, `scratch_offsets`, `stack_ptr`, and `program->live.live_in`.

### `sources/graphics/mesa/src/amd/compiler/aco_repair_ssa.cpp`
- Purpose: Limited SSA repair for linear temporaries that dominate logically but not along linear CFG paths; inserts logical phis to restore usable dominance.
- Important symbols/configuration: `repair_state`; `create_phis()` (core insertion/rename logic); `repair_block<LoopHeader>()`; `repair_ssa()` driver and block marking (`block_needs_repair`, `dom_needs_repair`, `def_blocks`).
- Dependencies: `aco_ir.h`; dominance/pred APIs (`dominates_linear`, `dominates_logical`, `logical_idom`, preds/succs, loop block flags).
- Integration role: Repair pass before phi lowering; file comment states `aco::lower_phis()` must run after this pass.
- Risks: Intentionally limited semantics: values may be undefined on paths where defining path is not taken. Explicitly does not support creating loop-header phis (`assert`), so assumptions about CFG shape/order are critical.
- Study notes: Understand the two repair passes around loops (`repair_block<false>` over all blocks, then `repair_block<true>` on loop headers at exits). Track rename key packing (`block_idx | temp_id<<32`) for cached inserted phis.

### `sources/graphics/mesa/src/amd/compiler/aco_scheduler.cpp`
- Purpose: Bottom-up local scheduler that reorders instructions around memory/exports to hide latency while respecting SSA, hazards, and register-pressure caps.
- Important symbols/configuration: Window/move macros (`SMEM_WINDOW_SIZE`, `VMEM_MAX_MOVES`, clause grab distances, etc.); movement machinery `DownwardsCursor`, `UpwardsCursor`, `MoveState`; hazard system `hazard_query`, `memory_event_set`, `perform_hazard_query()`; per-class schedulers `schedule_SMEM()`, `schedule_VMEM()`, `schedule_LDS()`, `schedule_position_export()`, `schedule_VMEM_store()`; pass driver `schedule_program()`.
- Dependencies: `aco_ir.h`, `aco_util.h`, `common/amdgfxregs.h`; relies on sync metadata (`get_sync_info`), exec usage checks, clause formation checks, register-demand utilities, and live-var validator.
- Integration role: Runs as an optimization pass that mutates instruction order and recomputes per-block/program register demand; selects target waves/register budget heuristically, then validates liveness consistency.
- Risks: Heuristic balancing can be fragile; correctness depends on hazard modeling completeness and accurate register-demand updates during rotates. GFX-generation-specific export ordering and memory semantics constraints are deeply encoded.
- Study notes: Read cursor invariants and `move_element()` first, then follow one scheduler path (`schedule_VMEM`) end-to-end. The `improved_rar` mode and clause movement (`downwards_move_clause`) are key complexity hotspots.

