# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_remove_unreachable.c

Source group: `group-020934-23a0c87717ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_ra_validate.c`
- **Purpose:** Debug-time validator for IR3 register allocation; checks each source sees the expected reaching definition without clobbering.
- **Important symbols/config:** `UNKNOWN/UNDEF/OVERDEF` lattice sentinels, `ra_val_ctx`, `merge_*` lattice operators, `propagate_*` transfer funcs for normal/meta/spill ops, `check_reaching_src()`, `ir3_ra_validate()` (`VALIDATE` disabled under `NDEBUG`).
- **Dependencies:** `ir3_ra.h`, `ir3_shader.h`, Mesa hash table, IR3 block/instr iteration macros.
- **Integration role:** Runs after RA (including shared RA mode) to catch allocator/coalescing/liveness mistakes; understands split/collect/parallel-copy semantics and shared spill/reload modeling.
- **Risks:** `abort()` on failure (debug only), relies on accurate opcode-specific propagation, shared spill tracking keyed by register pointers can be brittle if defs are rewritten unexpectedly.
- **Study notes:** Focus on `propagate_instr()` and `chase_definition()` together; they encode the core “equivalence through meta ops” model.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_reconvergence.c`
- **Purpose:** Computes reconvergence points, physical CFG edges for shared-register liveness, and final `branchstack`.
- **Important symbols/config:** `calc_reconvergence(so, wave_pair_divergence)`, interval trees (`forward_edges`, `backward_edges`), per-block `first_divergent_pred`, worklist propagation, `block->reconvergence_point`, `block->wave_reconvergence_point`.
- **Dependencies:** `util/rb_tree.h`, interval-tree helpers, worklist utility, IR3 CFG helpers.
- **Integration role:** Prepares CFG metadata consumed by later passes (especially shared liveness/RA and branchstack emission).
- **Risks:** Complex edge cases (predicated branches, recursive rule (2), backward edges) can mis-model physical flow if assumptions about block order/terminators break.
- **Study notes:** Read comments around the if/else example and the two reconvergence rules first, then trace the worklist loop.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_remove_unreachable.c`
- **Purpose:** Removes logically unreachable blocks (often NIR artifacts), while preserving needed END-block behavior.
- **Important symbols/config:** `delete_block()`, phi source/predecessor compaction logic, special END handling (keep END, drop other instrs, clear `end->srcs_count`).
- **Dependencies:** IR3 block/instruction list utilities and phi conventions.
- **Integration role:** CFG cleanup pass that prevents dangling references and simplifies later legalization/RA/scheduling.
- **Risks:** Incorrect predecessor/phi compaction would corrupt SSA/phi mapping; assumes unreachable detection by `predecessors_count == 0` except start.
- **Study notes:** Verify phi update path (`swap_pred`) carefully; it is the correctness-critical part.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_rpt.c`
- **Purpose:** Handles repeat-group cleanup/merge and NIR vectorization eligibility for rpt-capable ops.
- **Important symbols/config:** `ir3_supports_vectorized_nir_op()`, `ir3_nir_vectorize_filter()`, `cleanup_rpt_instr()`, `try_merge()`, `merge_instr()`, `ir3_cleanup_rpt()`, `ir3_merge_rpt()`.
- **Dependencies:** IR3 instruction flags/opcode helpers, NIR ALU op enums.
- **Integration role:** Pre-RA normalization and post-group merge to reduce instruction count and improve encoding efficiency.
- **Risks:** Source-flag compatibility logic is strict and architecture-sensitive (`IR3_REG_R`, immed progression, shared mismatches); wrong merge can silently miscompile.
- **Study notes:** `srcs_rpt_compatible()` is the key policy function; most merge outcomes derive from it.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_sched.c`
- **Purpose:** Block-local pre-RA scheduler using DAG dependencies and register-pressure-aware heuristics.
- **Important symbols/config:** `ir3_sched_ctx`, DAG build (`sched_node_add_dep*`), selection pipeline (`choose_instr_prio/dec/inc`), live-pressure metric (`live_effect()`), delay tracking (`sy/ss`), address-register conflict splitting (`split_addr()`), barrier/const false-dep injection (`ir3_sched_add_deps()`).
- **Dependencies:** `util/dag.h`, IR3 dependency/use tracking, barrier metadata, opcode latency helpers.
- **Integration role:** Reorders instructions for fewer stalls and manageable pressure before allocation; also enforces ordering constraints not explicit in SSA.
- **Risks:** Heuristic regressions can increase pressure or stalls; special-register critical-section logic is subtle; deadlock fallback relies on cloning correctness.
- **Study notes:** Understand pass in two phases: (1) add deps (`ir3_sched_add_deps`), (2) per-block choose/schedule loop.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shader.c`
- **Purpose:** Core shader-variant lifecycle: constant/immediate management, compile+assemble, disasm/debug, variant cache integration, linkage helpers.
- **Important symbols/config:** immediate const helpers (`ir3_const_*`), `ir3_shader_assemble()`, variant creation (`alloc_variant/create_variant/compile_variant`), disk-cache hooks, roundtrip asm validation, `ir3_trim_constlen()`, stream-out translation and linkage helpers.
- **Dependencies:** NIR, ISA assembler/disassembler, disk cache, compiler props, shader key logic.
- **Integration role:** Central orchestration layer between NIR pipeline and final machine code variant objects used by driver runtime.
- **Risks:** Constlen/shared-const budgeting is cross-stage and hw-dependent; debug override/disasm paths alter execution flow; binning/non-binning const sharing constraints are easy to break.
- **Study notes:** Start with `create_variant()` call graph; it shows real compile-time control flow.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shader.h`
- **Purpose:** Primary public/internal IR3 shader interface and data model definitions.
- **Important symbols/config:** driver param structs/macros (`IR3_DP_*`), const allocation enums/state (`ir3_const_state`, `ir3_const_alloc_type`), shader key (`ir3_shader_key`), variant/shader structs, linkage helpers, constlen/max-const helpers, branchstack and subgroup helpers.
- **Dependencies:** NIR/compiler enums/util headers; consumed across most IR3 sources.
- **Integration role:** Contract for compilation pipeline, runtime metadata, variant selection, and cross-stage linkage.
- **Risks:** Large shared struct surface means ABI/layout changes are high-impact; many inline policy helpers encode hardware quirks.
- **Study notes:** Track three “centers”: `ir3_shader_variant`, `ir3_const_state`, `ir3_shader_key`.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shader_bisect.c`
- **Purpose:** Runtime bisect support for narrowing problematic shader variants via env vars.
- **Important symbols/config:** env options `IR3_SHADER_BISECT_*`, `get_shader_bisect_id()` (cache key + variant id hex), selection predicates `ir3_shader_bisect_select()` and `ir3_shader_bisect_disasm_select()`.
- **Dependencies:** debug option framework, hex utility, shader cache key.
- **Integration role:** Optional diagnostics path used during driver bug isolation; can dump IDs and gate compilation/disasm by ID range.
- **Risks:** Relies on deterministic ID generation assumptions across runs; dump path asserts on file open.
- **Study notes:** Pair this with the Python helper for practical workflow.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shader_bisect.py`
- **Purpose:** CLI helper to automate shader ID dump and binary-search style failure isolation.
- **Important symbols/config:** subcommands `dump-ids` and `bisect`, env injection (`IR3_SHADER_BISECT_DUMP_IDS_PATH`, `IR3_SHADER_BISECT_LO/HI`), forces `MESA_SHADER_CACHE_DISABLE=1`.
- **Dependencies:** Python stdlib (`argparse`, `subprocess`, `os`), driver-side bisect env support.
- **Integration role:** User-facing tooling layered over `ir3_shader_bisect.c`.
- **Risks:** Interactive good/bad loop is manual; command uses `shell=True`; assumes stable reproducibility of failures.
- **Study notes:** IDs are lexicographically sorted then bisected over `[lo, hi]` ranges.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shared_folding.c`
- **Purpose:** Aggressively fold shared->non-shared `mov` into producer to reduce shared-register pressure/traffic.
- **Important symbols/config:** `try_shared_folding()`, producer-type checks (phi/cat2/cat3/LDC/MOV), special handling for phi predecessors, conversion compatibility checks, insertion of compensating shared copy for remaining uses.
- **Dependencies:** SSA use-def maintenance, IR3 builder helpers, opcode/category constraints.
- **Integration role:** Canonicalization before/around shared RA so “default” values become non-shared when legal.
- **Risks:** Requires careful use-set updates and source rewrites; category-specific shared-source restrictions can invalidate folds.
- **Study notes:** The phi path is the most invasive rewrite and worth single-stepping mentally.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_shared_ra.c`
- **Purpose:** Shared-register allocator with integrated spilling/reloading tuned for physical CFG and shared-register constraints.
- **Important symbols/config:** `ra_interval`/`ra_ctx`, available-bitset + physreg interval RB-tree, gap/spill selection (`find_best_gap`, `find_best_spill_reg`), spill/reload materialization (`spill_interval`, `reload_*`), demotion path (`try_demote_instruction`), per-instr handlers (`handle_*`), post-pass lowering of mixed parallel copies (`lower_pcopy`), `ir3_ra_shared()` driver.
- **Dependencies:** Liveness (`ir3_liveness`), merge/coalesce metadata, IR3 RA utilities, CFG/phi/parallel-copy semantics, RA validator.
- **Integration role:** Specialized RA stage for `IR3_REG_SHARED`, then hands modified IR back to generic flow (recompute liveness, re-coalesce new split/collects).
- **Risks:** High complexity around phi/backedge/live-out reload and shared/non-shared copy lowering; subtle correctness depends on consistent interval-parent/child handling and spill provenance.
- **Study notes:** Read execution order in `ir3_ra_shared()` first, then inspect `handle_instr()` and `lower_pcopy()` as the core transformation steps.

