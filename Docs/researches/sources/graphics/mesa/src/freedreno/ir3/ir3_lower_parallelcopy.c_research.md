# Research: sources/graphics/mesa/src/freedreno/ir3/ir3_lower_parallelcopy.c

Source group: `group-020931-c51fda9285aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_cse.c`
- Purpose: intra-block CSE for repeated IR3 expressions produced during NIR translation (currently mainly `OPC_META_COLLECT` and `OPC_MOV`).
- Important symbols/configuration: `hash_instr()`, `instrs_equal()`, `instr_can_cse()`, `_mesa_set_search_or_add()`, temporary reuse marker via `instr->data`.
- Dependencies: IR3 IR/data structures (`ir3.h`), Mesa set API, `xxhash` for structural hashing.
- Integration role: first pass records equivalent instructions per block; second pass rewires SSA sources to canonical defs and reports `progress`.
- Risks: only intra-block (no dominance/global CSE), correctness relies on hash/equality staying in sync with instruction semantics, uses `instr->data` as scratch state.
- Study notes: good entry point for understanding how IR3 does lightweight value numbering without full dataflow analysis.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_dce.c`
- Purpose: dead-code elimination with iterative fixpoint until no further removals.
- Important symbols/configuration: `instr_dce()`, `remove_unused_by_block()`, `find_and_remove_unused()`, `IR3_INSTR_UNUSED`, collect wrmask propagation/trimming rules.
- Dependencies: IR3 shader/block/array metadata, SSA use chains (`ir3_find_ssa_uses`), `util_last_bit`.
- Integration role: marks reachable/needed instructions from keeps/terminators, removes unused instructions/arrays/inputs, updates special tracking arrays (`a0_users`, `a1_users`).
- Risks: delicate collect behavior (only trailing component trim), false-dependency handling, special sysval exceptions and shading-rate quirk conditions.
- Study notes: this pass materially shapes register pressure and later legality by shrinking collects and pruning split/tex component usage.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_delay.c`
- Purpose: compute instruction delay-slot requirements for hazard handling, reused by scheduler and legalization.
- Important symbols/configuration: `ir3_src_read_delay()`, `ir3_delayslots()`, `ir3_delayslots_with_repeat()`, `compiler->delay_slots.*`.
- Dependencies: instruction classification helpers (`is_mad`, `is_flow`, `is_tex`, `needs_ss`, etc.), register size/number helpers.
- Integration role: central latency model for RA/post-RA scheduling and nop insertion.
- Risks: repeat-aware overlap math is subtle; relative accesses and special opcodes (`MOVMSK`) intentionally bail to conservative behavior.
- Study notes: key file for understanding why some hazards use sync flags vs explicit nops.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_disk_cache.c`
- Purpose: IR3 shader variant disk-cache keying, serialization, retrieval, and storage.
- Important symbols/configuration: `ir3_disk_cache_init()`, shader key via serialized NIR (`nir_serialize`), variant key composition (`shader->cache_key`, `v->key`, `binning_pass`), `debug` logging gate.
- Dependencies: Mesa disk cache API, BLAKE3 helpers, build-id note helpers, blob reader/writer, compiler props.
- Integration role: persists compiled binaries and associated variant state (including paired binning/non-binning VS cases) across runs.
- Risks: serialization compatibility/version drift, pointer-bearing fields needing explicit pack/unpack, config-dependent immediate-state handling (`load_shader_consts_via_preamble`).
- Study notes: important for startup/runtime performance and shader bisect workflows.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_dominance.c`
- Purpose: compute dominator tree and DFS intervals using Cooper-Harvey-Kennedy algorithm.
- Important symbols/configuration: `intersect()`, `calc_dominance()`, `ir3_calc_dominance()`, `ir3_block_dominates()`, `ir3_dominance_lca()`.
- Dependencies: CFG predecessor links and per-block indexing, dynamic child array insertion.
- Integration role: foundational analysis reused by later passes (coalescing/liveness-like dominance queries).
- Risks: assumes reverse-postorder indexing convention; stale CFG indices would invalidate results.
- Study notes: compact and clear implementation; useful baseline when tracing CFG-sensitive optimizations.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_image.c`
- Purpose: map SSBO/image NIR resources into IR3 IBO/texture/UAV addressing conventions and derive image op metadata.
- Important symbols/configuration: `ir3_ibo_mapping_init()`, `ir3_ssbo_to_ibo()`, `ir3_image_to_ibo()`, `ir3_*_to_tex()`, `ir3_get_image_coords()`, `ir3_get_type_for_image_intrinsic()`.
- Dependencies: IR3 build helpers (`create_immed`, `ir3_ADD_U`), NIR intrinsic metadata, pipe format utilities.
- Integration role: normalization layer between NIR image/SSBO semantics and backend instruction/resource encoding.
- Risks: bindless vs non-bindless paths, 64-bit atomic constraints, dimension/array flags must match hardware expectations.
- Study notes: pairs with texture/image lowering logic elsewhere; good place to trace resource index arithmetic.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_image.h`
- Purpose: public interface for image/SSBO mapping helpers and image-type utilities.
- Important symbols/configuration: declarations for `ir3_ibo_mapping_init`, `ir3_ssbo_to_ibo`, `ir3_image_to_ibo`, coordinate/type/component helpers.
- Dependencies: `ir3_context.h`, NIR/pipe format types via included headers.
- Integration role: small contract layer consumed by IR3 NIR translation/lowering code.
- Risks: header/API drift from `.c` implementations.
- Study notes: use as index of image-related helper surface.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_legalize.c`
- Purpose: major post-lowering legalization pass for sync flags, nop scheduling, control-flow branch materialization/cleanup, and several hardware/workaround transforms.
- Important symbols/configuration: `ir3_legalize_state`, `ir3_required_sync_flags()`, `ir3_required_delay()`, `legalize_block()`, `block_sched()`, `opt_jump()`, `prede_sched()`, helper/eolm/eogm feature schedulers, `track_last()`, `align_aliases()`.
- Dependencies: pervasive IR3 helpers (opcode classes, regmask/bitset ops, CFG utilities, reconvergence analysis, builder APIs), compiler `props` quirks and debug flags.
- Integration role: central convergence point before final encoding: enforces hazard correctness, shapes final CFG jumps/immediates, inserts required marker flags (`ss/sy/ei/jp/eq/eolm/eogm/last`), handles alias icache workaround.
- Risks: very high complexity and many architecture-specific branches (gen/props quirks); small changes can alter control-flow or scheduling correctness.
- Study notes: read in phases matching top-level `ir3_legalize()` pipeline; state merge across predecessors and feature_usage backward analyses are core patterns.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_legalize_relative.c`
- Purpose: mark `(ul)` on the last relative-address user before next `a0` reload, per block.
- Important symbols/configuration: `is_reg_relative()`, `is_dst_a0()`, `ir3_legalize_relative()`, `IR3_INSTR_UL`.
- Dependencies: block/instruction iteration and register flag checks.
- Integration role: lightweight pre-pass for correct relative addressing semantics before passes that can break per-block assumption.
- Risks: assumes block-local ordering invariant mentioned in comments; unusual `a0` load patterns may be delicate.
- Study notes: narrow, easy-to-verify pass with targeted flagging behavior.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_lexer.l`
- Purpose: Flex lexer for IR3 assembly/parser input.
- Important symbols/configuration: custom `YY_INPUT` line-buffer behavior, tokenization rules for opcodes/modifiers/registers/types/attributes, helpers `parse_wrmask()` and `parse_reg()`.
- Dependencies: parser interface (`ir3_parser.h`, `YYSTYPE`), IR3 token enums, `ralloc` for identifier strings.
- Integration role: front-end for textual IR3 parsing/testing/disassembly workflows.
- Risks: token precedence/order sensitivity, numeric/hex patterns, and custom buffering can cause subtle parse behavior differences.
- Study notes: opcode coverage here mirrors backend ISA naming; useful for tooling and debugging textual shaders.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_liveness.c`
- Purpose: compute SSA liveness (`live_in/live_out`) and annotate kill/unused flags.
- Important symbols/configuration: `ir3_calc_liveness_for()`, `compute_block_liveness()`, `ir3_def_live_after()`, handling of `OPC_META_PHI` source/destination timing.
- Dependencies: bitset APIs, CFG predecessor and physical predecessor edges, register filtering callbacks.
- Integration role: supports RA/coalescing/spilling decisions and per-use flagging (`IR3_REG_KILL`, `IR3_REG_FIRST_KILL`, `IR3_REG_UNUSED`).
- Risks: phi semantics and physical-edge shared propagation are easy to break if CFG conventions change.
- Study notes: `ir3_def_live_after()` is a key utility for interference checks in merge/coalescing passes.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_lower_parallelcopy.c`
- Purpose: lower `OPC_META_PARALLEL_COPY`/collect/split/phi artifacts into concrete moves/swaps/xor sequences post-RA.
- Important symbols/configuration: `copy_entry`, `_handle_copies()` 3-phase algorithm (path copies, split partially-blocked 32-bit copies, cycle swaps), `do_copy()`, `do_swap()`.
- Dependencies: RA physreg mapping helpers, IR3 instruction builders, compiler quirks (`mov_half_shared_quirk`, gen-dependent swap support).
- Integration role: resolves parallel move semantics safely under register overlap/interference constraints.
- Risks: half/full/shared register edge cases are complex; fallback swap/copy sequences for inaccessible half-reg space are intricate.
- Study notes: algorithmic core is worth tracing with small cycle/path examples to understand correctness guarantees.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_lower_shared_phi.c`
- Purpose: demote problematic shared-register phis when physical-edge structure prevents safe RA copy resolution on critical-like edges.
- Important symbols/configuration: `lower_phi()`, `ir3_lower_shared_phis()`, per-predecessor inserted MOVs and post-phi shared MOV.
- Dependencies: SSA use-def reconstruction (`ir3_find_ssa_uses`), pointer-set use tracking, CFG predecessor/physical predecessor metadata.
- Integration role: preserves correctness by converting hard shared-phi cases into ordinary regs + explicit transfers.
- Risks: relies on accurate use-set maintenance while rewriting defs; only triggers in specific physical-edge mismatch scenarios.
- Study notes: complements subgroup/control-flow lowering where physical edges can diverge from logical CFG.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_lower_spill.c`
- Purpose: post-RA cleanup/lowering of spill/reload macros into valid `ldp/stp` sequences.
- Important symbols/configuration: `handle_oob_offset_spill/reload()`, `split_spill()/split_reload()` into <=4 components, `MAX_CAT6_SIZE`, `add_spill_reload_deps()`.
- Dependencies: IR3 builder/cloning/dep APIs, RA register sizing assumptions.
- Integration role: bridges simplified spiller output to hardware/legal instruction constraints (component limits, signed immediate range, ordering deps).
- Risks: assumes base register model (base=0 workflow), dependency handling asserts no preexisting deps on split nodes.
- Study notes: critical for large spills/arrays and correctness of memory operation ordering after RA.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_lower_subgroups.c`
- Purpose: lower subgroup macro instructions and perform NIR-side subgroup/shuffle lowering tailored to IR3 hardware constraints.
- Important symbols/configuration: CFG surgery helpers (`split_block`, `link_blocks_*`, `create_if`), `lower_instr()` macro expansion patterns, scan/cluster lowering logic, `ir3_nir_opt_subgroups()`, `ir3_nir_lower_shuffle()`.
- Dependencies: IR3 CFG/instruction builders, NIR builder/intrinsic lowering APIs, compiler capability flags (`has_getfiberid`, `has_shfl`, `has_movs`).
- Integration role: converts abstract subgroup ops into executable control flow/instructions while respecting uniform-index and helper invocation constraints.
- Risks: complex control-flow rewrites and reconvergence marking; divergence assumptions and helper flags are easy failure points.
- Study notes: this file spans late backend IR lowering and earlier NIR transforms; read both halves separately.

## `sources/graphics/mesa/src/freedreno/ir3/ir3_merge_regs.c`
- Purpose: build/merge SSA “merge sets” for phi webs and copy-like ops to improve coalescing, spill slot sharing, and RA affinities.
- Important symbols/configuration: dominance-indexed instruction ordering, `get_merge_set()`, `merge_sets_interfere()`, value-chasing (`chase_copies()`), `ir3_create_parallel_copies()`, `ir3_merge_regs()`.
- Dependencies: dominance (`ir3_block_dominates`), liveness (`ir3_def_live_after`), IR3 linear allocator and metadata on defs/intervals.
- Integration role: foundational pre-RA optimization tying together CSSA-ish copy insertion, interference-safe merge decisions, and interval indexing.
- Risks: interference logic is subtle (offset/alignment/subregister overlaps/value-chasing); wrong merges can silently corrupt allocation correctness.
- Study notes: key conceptual file for IR3 RA behavior; especially relevant for collect/split-heavy shader patterns and spill quality.

