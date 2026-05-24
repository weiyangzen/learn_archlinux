# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_lower_divergent_indirects.c

Source group: `group-021718-c5e172dc1bc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/IR_pseudo.xml`
- **Purpose:** Declares pseudo Bifrost IR ops used for optimization/scheduling/RA convenience, then lowered to real encodings later.
- **Important symbols/config:** `TEXC_DUAL`, `SEG_ADD.i64`, `ATOM*_RETURN`, `ATOM.i32`, `CUBEFACE`, `FABSNEG.*`, `FCLAMP.*`, `DISCARD.b32`, SSA utility ops `PHI/COLLECT/SPLIT`, spill model op `MEMMOV`.
- **Dependencies:** Consumed by ISA/codegen generators (`parse_instructions(... include_pseudo=True)` paths), optimizer/lowering passes that know these pseudo op semantics.
- **Integration role:** Defines IR vocabulary enabling higher-level transforms before final lowering/packing.
- **Risks/study notes:** Pseudo immediates/modifiers like `sr_count`, `lod_mode`, `skip` are semantic-only fields; must be removed/mapped correctly or encoding/RA invariants break.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/Notes.txt`
- **Purpose:** Human reverse-engineering notes about opcode behavior and hardware semantics.
- **Important symbols/config:** `*_FREXPM/FREXPE`, `LSHIFT_ADD_*` pairing rules, `FRCP/FRSQ` table ops, `MUX`, `LD_VAR_ADDR/ST_VAR`, `DISCARD`, `ATEST`, `BLEND`.
- **Dependencies:** Informal reference for developers; not compiled.
- **Integration role:** Background for implementing/lowering/scheduling correctness.
- **Risks/study notes:** Some entries are historical/heuristic; treat as guidance, validate against current XML/opcode tables and tests.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/README.md`
- **Purpose:** Quick ABI/register-file notes for blend and fragment contexts.
- **Important symbols/config:** Fixed register ranges (`R0-R7` inputs, `R48` return/link, fragment preload ranges incl. `R57-R63`).
- **Dependencies:** Used by RA/scheduler/debug reasoning.
- **Integration role:** Documents hard constraints that backend passes must preserve.
- **Risks/study notes:** Minimal and partial; cross-check with current preload/arch code paths before relying on it for new work.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_builder.h.py`
- **Purpose:** Generates inline builder helpers to construct `bi_instr` objects per opcode.
- **Important symbols/config:** `SKIP` modifier set, `ZEXT_DEFAULT` workaround for sub-32-bit load/store, `nirtypes()/condition()`, overload dispatch by type/bitsize, default round-mode logic.
- **Dependencies:** `bifrost_isa` parsing utilities, Mako templates, generated enums/modifier tables.
- **Integration role:** Central constructor API used by most optimization/lowering passes.
- **Risks/study notes:** Signature generation is sensitive to opcode naming/type suffixes and modifier skip rules; mismatches cause silent IR misbuilds.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_debug.c`
- **Purpose:** Runtime parsing and accessors for `BIFROST_MESA_DEBUG` flags.
- **Important symbols/config:** `bifrost_debug_options[]`, `DEBUG_GET_ONCE_FLAGS_OPTION`, `bifrost_will_dump_shaders`, `bifrost_want_debug_info`.
- **Dependencies:** Mesa debug option framework (`util/u_debug.h`) and bit definitions in `bi_debug.h`.
- **Integration role:** Global feature toggles for diagnostics and pass behavior.
- **Risks/study notes:** `init` is called in accessors each time; values are cached by macro but behavior assumes option parsing model stays stable.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_debug.h`
- **Purpose:** Declares debug flag bitmask constants and debug API.
- **Important symbols/config:** `BIFROST_DBG_*` bit assignments up to `DEBUGINFO`.
- **Dependencies:** Included by many backend modules for conditional behavior.
- **Integration role:** Shared contract between env parsing and pass checks.
- **Risks/study notes:** Bit values must stay unique/stable; adding flags requires synchronized option table update.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_dominance.c`
- **Purpose:** Computes immediate dominators, dominance frontier, dom-tree children, and DFS indices.
- **Important symbols/config:** `intersect`, fixed-point `calc_dominance`, `calc_dom_frontier`, `bi_block_dominates`.
- **Dependencies:** CFG predecessor/successor structure and set utilities.
- **Integration role:** Foundational analysis used by loop/SSA/optimization logic.
- **Risks/study notes:** Entry block temporarily self-dominates then reset; unreachable handling relies on sentinel pre/post indices.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_helper_invocations.c`
- **Purpose:** Determines helper-thread requirements and marks clause terminate-discarded (`td`) plus texture `skip` bits.
- **Important symbols/config:** `bi_instr_uses_helpers`, `bi_analyze_helper_terminate`, `bi_mark_clauses_td`, `bi_analyze_helper_requirements`.
- **Dependencies:** Fragment-stage semantics, CFG traversal, SSA dependency bitsets.
- **Integration role:** Ensures derivative/texture/voting correctness while minimizing helper work.
- **Risks/study notes:** Must run at correct pipeline points; wrong skip/td decisions can cause rendering errors, especially with branches/loops.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_iterator_schedule.c`
- **Purpose:** Repositions simple iterator-update instructions (feeding PHIs) later in block to reduce extra post-RA moves.
- **Important symbols/config:** `phi_src_is_simple_iterator`, `get_new_iterator_position`, `bi_iterator_schedule`.
- **Dependencies:** SSA def lookup maps, block-local instruction reorder primitives.
- **Integration role:** Micro scheduling cleanup before RA for induction-style patterns.
- **Risks/study notes:** Only handles strict “simple iterator” form; conservative checks avoid moving across uses/branches.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_layout.c`
- **Purpose:** Computes clause size/offset math used by scheduler and branch offset calculation.
- **Important symbols/config:** `bi_ec0_packed`, `bi_clause_quadwords`, `bi_block_offset`.
- **Dependencies:** Clause tuple/constant counts and block/clause iteration APIs.
- **Integration role:** Lets scheduling reason about packability and PC-relative jumps without full final packing.
- **Risks/study notes:** Constant-free-slot rules are architecture-specific packing assumptions; changes in packer format must sync here.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_liveness.c`
- **Purpose:** SSA liveness analysis with kill-bit annotation and block live-in/live-out sets.
- **Important symbols/config:** `bi_liveness_ins_update_ssa`, `bi_compute_liveness_ssa`.
- **Dependencies:** Worklist utility, phi-edge semantics, SSA index space.
- **Integration role:** Feeds pressure scheduling, demand estimation, DCE, and other analyses.
- **Risks/study notes:** Phi handling is edge-based; incorrect predecessor indexing breaks liveness and downstream RA quality/correctness.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_lower_divergent_indirects.c`
- **Purpose:** Lowers divergent indirect accesses into per-lane if-chains to avoid undefined divergent behavior.
- **Important symbols/config:** `bi_lower_divergent_indirects_impl`, supported intrinsic cases (`load_input`, image ops, output stores).
- **Dependencies:** NIR builder/intrinsic pass framework and divergence metadata.
- **Integration role:** Frontend legalization before Bifrost backend lowering.
- **Risks/study notes:** Expands code size by lane count; correctness relies on accurate divergent-source detection and stage-specific exclusions.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_lower_mkvec_swz.c`
- **Purpose:** Canonicalizes/lower `MKVEC/SWZ` forms into cheaper instructions or legal forms across Bifrost/Valhall.
- **Important symbols/config:** `build_mkvec_v4i8_to`, `build_swz_v2i16_to`, constant compaction, `bi_i8_pair_as_i16`.
- **Dependencies:** Builder ops, swizzle utilities, arch checks (`arch >= 9`).
- **Integration role:** Reduces vector-construction overhead and improves schedulability/encoding legality.
- **Risks/study notes:** Heavy pattern matching with swizzle constraints; architecture differences are critical.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_lower_swizzle.c`
- **Purpose:** Eliminates unsupported source swizzles and normalizes destination swizzles.
- **Important symbols/config:** `va_op_swizzles`, `bi_op_supports_swizzle`, `lower_swizzle`, 16-bit replication analysis.
- **Dependencies:** Bifrost/Valhall opcode metadata (`valhall.h`, `va_src_info`), swizzle helper tables.
- **Integration role:** Legalization pass before scheduling/RA; also cleanup/normalization pass.
- **Risks/study notes:** Special cases (`FCLAMP`, conversion ops) prevent unsafe rewrites; regression risk is high around mixed 8/16-bit swizzles.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opcodes.c.py`
- **Purpose:** Generates runtime opcode property table `bi_opcode_props`.
- **Important symbols/config:** Properties include message type, size, staging behavior, branch/table/unit support, propagable modifiers.
- **Dependencies:** Parsed ISA (including pseudo) and type-size inference.
- **Integration role:** Core metadata consumed by virtually all passes and printer/packer logic.
- **Risks/study notes:** Derivations from naming conventions (e.g., float detection) can drift; verify against ISA XML when adding opcodes.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opcodes.h.py`
- **Purpose:** Generates opcode/modifier enums and `bi_op_props` struct definition.
- **Important symbols/config:** `enum bi_opcode`, `enum bi_sr_count`, `enum bi_size`, modifier enums for non-boolean domains.
- **Dependencies:** Same ISA/modifier ordering pipeline as other generators.
- **Integration role:** Compile-time ABI between generated tables and C passes.
- **Risks/study notes:** Enum ordering/values must remain consistent with generated `.c` and parser expectations.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_constant_fold.c`
- **Purpose:** Small constant-folding pass for selected scalar/vector constructor and bit-manip patterns.
- **Important symbols/config:** `bi_fold_constant`, folds `SWZ/MKVEC`, `LSHIFT_OR_I32`, limited `F32_TO_U32`.
- **Dependencies:** Swizzle application helpers, builder for replacement `MOV`.
- **Integration role:** Cleans frontend-generated constant patterns before broader optimizations.
- **Risks/study notes:** Intentionally conservative; unsupported cases must return `unsupported=true` to avoid wrong-fold bugs.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_control_flow.c`
- **Purpose:** Removes trivial “simple blocks” and redundant branch-to-next-blocks.
- **Important symbols/config:** `is_simple_block`, `try_remove_simple_block`, `inverse_cmpf`, reconvergence safety via `blocks_seen`.
- **Dependencies:** CFG predecessor/successor rewriting and condition inversion support.
- **Integration role:** Late CFG simplification to reduce control-flow noise.
- **Risks/study notes:** Backward-jump handling is conservative due to reconvergence concerns; CFG rewrites must preserve predecessor arrays exactly.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_copy_prop.c`
- **Purpose:** Copy propagation at word and byte/swizzle granularity, including SPLIT/COLLECT cleanup.
- **Important symbols/config:** `bi_opt_word_prop`, byte-prop hash entries, `entry_as_word`, swizzle-aware source replacement.
- **Dependencies:** Swizzle helpers, opcode swizzle support queries, hash tables.
- **Integration role:** Major IR simplification enabling later CSE/DCE/scheduling wins.
- **Risks/study notes:** FAU constraints and staging-source restrictions are subtle; byte-chasing must preserve exact lane semantics.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_cse.c`
- **Purpose:** Intra-block common subexpression elimination on pure instructions.
- **Important symbols/config:** `hash_instr`, `instrs_equal`, `instr_can_cse`, replacement table.
- **Dependencies:** `util/set`, XXHash, opcode side-effect/message properties.
- **Integration role:** Early cleanup after NIR lowering to reduce duplicated ALU work.
- **Risks/study notes:** Equality excludes destination identity and liveness-only bits (`kill_ssa`); purity filter is conservative for message ops.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_dce.c`
- **Purpose:** Pre-RA SSA DCE and post-RA register-liveness-based destination nulling.
- **Important symbols/config:** `bi_opt_dce(partial)`, `bi_postra_liveness`, `bi_opt_dce_post_ra`.
- **Dependencies:** Side-effect checks, live bitsets, register read/write width helpers.
- **Integration role:** Removes dead defs and post-bundling leftovers to reduce pressure and code size.
- **Risks/study notes:** Loop-header phi assumptions are explicit; post-RA culling excludes ops like `BLEND`/staging writes for correctness.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_dual_tex.c`
- **Purpose:** Fuses pairs of matching `TEXS_2D_*` into one `TEXC_DUAL`.
- **Important symbols/config:** `bi_can_fuse_dual_tex`, coordinate hash/equality set, descriptor build `bi_dual_tex_as_u32`, skip-bit AND rule.
- **Dependencies:** Texture op semantics, helper-analysis ordering (must run after skip computation).
- **Integration role:** Reduces instruction count and exploits dual-texture hardware capability.
- **Risks/study notes:** Strict constraints (LOD mode, immediate indices <4, same coords); wrong fusion can alter helper behavior or fetch format.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_mod_props.c`
- **Purpose:** Forward/backward modifier propagation and peephole fusion; lowers optimizer-only pseudo ops.
- **Important symbols/config:** `bi_takes_fabs/fneg/clamp`, `bi_fuse_discard_fcmp`, small-int-to-f32 patterns, `bi_optimizer_result_type`, `bi_lower_opt_instructions`.
- **Dependencies:** Opcode property table, swizzle composition, arch-specific hazards.
- **Integration role:** Collapses multi-op patterns and migrates modifiers to legal encode points.
- **Risks/study notes:** Many encoding hazards and arch exceptions; propagation must respect unsupported abs/clamp combos.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_opt_push_ubo.c`
- **Purpose:** Promotes eligible UBO loads into FAU-pushed constants and optionally reorders pushed uniforms.
- **Important symbols/config:** `bi_is_pushable_ubo`, range analysis blocks, `bi_pick_blend_constants`, `bi_opt_reorder_push`.
- **Dependencies:** Driver pushability mask, `pan_ubo_push` structures, FAU indexing rules.
- **Integration role:** Reduces runtime UBO load traffic and instruction count.
- **Risks/study notes:** Must preserve special blend/sysval slot conventions; push graph reordering must update both IR and push table consistently.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_packer.c.py`
- **Purpose:** Generates instruction bit-packing functions and top-level `bi_pack_fma/add`.
- **Important symbols/config:** source/modifier packing, swizzle bucket mapping, derived-field expression compiler, per-state condition dispatch.
- **Dependencies:** ISA parser, modifier ordering, Mako templates.
- **Integration role:** Final lowering from IR fields to machine words.
- **Risks/study notes:** Packing correctness depends on exact modifier-domain mapping and swap/remap handling; small generator bugs create hard-to-debug binary errors.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_pressure_schedule.c`
- **Purpose:** Bottom-up local scheduler targeting reduced register pressure.
- **Important symbols/config:** DAG construction (`create_dag`), memory/coverage/barrier dependencies, greedy `calculate_pressure_delta` chooser.
- **Dependencies:** SSA liveness, DAG utilities, opcode message classes.
- **Integration role:** Optional scheduling pass to lower max live ranges in blocks.
- **Risks/study notes:** Alias model is conservative; scheduling-barrier TODO indicates known incompleteness for some side-effect ordering.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_print.c`
- **Purpose:** Prints IR/clauses/scoreboard state with optional debug location info.
- **Important symbols/config:** `bi_print_instr`, `bi_print_shader`, clause printer (`id`, deps, flow, `td`, constants), slot/scoreboard dump helpers.
- **Dependencies:** Generated instruction printer impl, debug info structures.
- **Integration role:** Primary introspection/debug surface for compiler output.
- **Risks/study notes:** Output format stability matters for tooling/tests; debug-info de-dup logic tracks last seen fields.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_print_common.c`
- **Purpose:** Shared stringification for message types and flow-control enums.
- **Important symbols/config:** `bi_message_type_name`, `bi_flow_control_name`.
- **Dependencies:** `bifrost.h` enum definitions.
- **Integration role:** Used by compiler printer and disassembler-facing components.
- **Risks/study notes:** Must stay synchronized with enum additions to avoid “reserved/XXX” outputs for valid modes.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_print_common.h`
- **Purpose:** Header contract for shared print-name helpers.
- **Important symbols/config:** Two function declarations plus required includes.
- **Dependencies:** `stdio.h`, `bifrost.h`.
- **Integration role:** Common include point for print/disasm modules.
- **Risks/study notes:** Low risk; mainly ABI consistency for C linkage/signatures.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_printer.c.py`
- **Purpose:** Generates `bi_print_instr_impl` with opcode-specific operand/modifier formatting.
- **Important symbols/config:** swizzle string table, FAU/pass-through names, index printer, generated modifier-to-string helpers, per-op switch.
- **Dependencies:** ISA parser/modifier tables, Mako template engine.
- **Integration role:** Human-readable MIR textual representation for debugging and tests.
- **Risks/study notes:** Assumes specific swizzle enum coverage; missing new swizzles/modifiers will trigger `UNREACHABLE`.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_quirks.h`
- **Purpose:** Encodes GPU-model quirks requiring backend workarounds/features.
- **Important symbols/config:** `BIFROST_NO_FP32_TRANSCENDENTALS`, `BIFROST_LIMITED_CLPER`, `bifrost_get_quirks(gpu_id)` switch by arch major/minor.
- **Dependencies:** `pan_model` macros for GPU ID decoding.
- **Integration role:** Runtime capability/errata gating for lowering/codegen decisions.
- **Risks/study notes:** New GPU IDs must be added explicitly; default `0` can hide needed workarounds.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_ra.c`
- **Purpose:** Main register allocator pipeline: LCRA constraint building/solving, spill/fill insertion, out-of-SSA lowering, register installation.
- **Important symbols/config:** `lcra_state`, interference/affinity logic, spill node selection, TLS load/store wrappers, tied operand handling (`TEXC`, atomics), final `bi_register_allocate`.
- **Dependencies:** Liveness/dominance/loop analyses, builder ops, debug flags, architecture constraints (Valhall alignment, preload ABI).
- **Integration role:** Central backend stage deciding physical registers, TLS spill size/cost, and final registerized MIR.
- **Risks/study notes:** Very high complexity; correctness hinges on many invariants (kill bits, preload pinning, coalescing safety, spill alignment).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_ra_ssa.c`
- **Purpose:** SSA-side register demand estimator and class/width accounting, used for pre-spill decisions.
- **Important symbols/config:** `reserved_size`, `bi_calc_register_demand`, power-of-two rounding and late-kill adjustment.
- **Dependencies:** SSA liveness and RA class inference (`ra_class_for_index`).
- **Integration role:** Guides early spilling before expensive full RA.
- **Risks/study notes:** Demand model includes conservative assumptions for vectors/reserved temporaries; inaccuracies affect spill aggressiveness/perf.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_reindex_ssa.c`
- **Purpose:** Compacts SSA IDs to dense range after transformations.
- **Important symbols/config:** `bi_reindex_ssa` with dest-first remap then source rewrite.
- **Dependencies:** Valid SSA property on input.
- **Integration role:** Keeps `ssa_alloc` tight for bitset-based analyses and memory usage.
- **Risks/study notes:** Assumes no duplicate dest IDs (“input is SSA” assert); broken SSA upstream will trip assertions.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_repair_ssa.c`
- **Purpose:** Repairs broken SSA form (Braun et al.) after transformations that violate SSA, inserting/finishing PHIs and cleaning trivial PHIs.
- **Important symbols/config:** `resolve_read`, `seal_block/seal_loop_headers`, `add_phi_operands`, `bi_opt_trivial_phi`, final `bi_reindex_ssa`.
- **Dependencies:** CFG predecessor order, hash tables, builder insertion points, block loop-header metadata.
- **Integration role:** Restores analyzable SSA before passes that require strict SSA invariants.
- **Risks/study notes:** Loop sealing and phi source placement are subtle; kill-bit sanitization on PHIs is required for RA correctness.

