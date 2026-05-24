# Research: sources/graphics/mesa/src/asahi/compiler/agx_opt_compact_constants.c

Source group: `group-020793-2fdb77bca5e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_subgroups.c`
- **Purpose:** AGX-specific subgroup lowering on top of `nir_lower_subgroups`, including votes, scans, shuffle fixes, and subgroup count/ID behavior.
- **Key symbols/config:** `lower()`, `lower_subgroup_filter()`, `agx_nir_lower_subgroups()`, `subgroup_size=32`, `ballot_bit_size=32`; custom `nir_udiv_round_up`.
- **Dependencies/integration:** Uses NIR builder/intrinsic APIs plus AGX intrinsics (`nir_quad_ballot_agx`, `nir_load_active_subgroup_*_agx`). Runs as a backend NIR pass in Asahi pipeline.
- **Risks/study notes:** Several paths assume AGX hardware properties (MSB-friendly, quad behavior, scan op support). The `ballot(true)->bit_count` peephole is fragile by-use-shape and worth rechecking if upstream NIR patterns change.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_lower_texture.c`
- **Purpose:** Major AGX texture/image lowering pass: rewrites texture/image ops to AGX-legal forms, enforces 16-bit sampler/image fields, handles robustness, and inserts required fences.
- **Key symbols/config:** `agx_nir_lower_texture_early`, `agx_nir_lower_texture`, `lower_regular_texture`, `lower_buffer_texture`, `lower_images`, `lower_robustness`, `AGX_RESIDENT`, `AGX_TEXTURE_FLAG_NO_CLAMP`.
- **Dependencies/integration:** Heavy use of NIR texture/image helpers plus `libagx_*` descriptor-crawl helpers; couples to descriptor lowering order and driver-provided 2D remapping for buffers.
- **Risks/study notes:** Many correctness-sensitive rewrites (array layer clamp, txf robustness, sparse residency inversion, RGB32 buffer fallback). Pass ordering is load-bearing (constant-fold before clamp checks; crawl lowering after source legalization).

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_opt_preamble.c`
- **Purpose:** Configures and post-processes NIR preamble hoisting for AGX, including class-based storage budgets and bindless image/sampler special handling.
- **Key symbols/config:** `preamble_options`, cost model (`instr_cost`, `rewrite_cost`, `alu_cost`), classing via `preamble_class()`, post passes `lower_store_preamble` / `lower_preamble`.
- **Dependencies/integration:** Hooks into `nir_opt_preamble`; interacts with AGX bindless intrinsics and descriptor sets, and rewrites preamble loads/stores back into shader-domain forms where needed.
- **Risks/study notes:** Hardware/storage limits encoded as heuristics (`480/32/16` slots). The image-handle un-optimization path is subtle and likely easy to regress if preamble classes or bindless lowering change.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_nir_texture.h`
- **Purpose:** Shared texture-lowering constants/flags for AGX backend.
- **Key symbols/config:** `AGX_TEXTURE_FLAG_NO_CLAMP`, `AGX_TEXTURE_FLAG_CLAMP_TO_0`, `AGX_TEXTURE_BUFFER_WIDTH=16384`, max-height/size constants.
- **Dependencies/integration:** Included by texture lowering/driver code to keep buffer remap and backend flags consistent.
- **Risks/study notes:** Buffer dimension constants are ABI-like assumptions; changing them requires coordinated driver/runtime support.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opcodes.c.py`
- **Purpose:** Codegen script producing `agx_opcodes_info[]` table from Python opcode definitions.
- **Key symbols/config:** Mako template, `make_encoding()`, generated fields: name/srcs/dests/immediates/encoding/schedule class/flags.
- **Dependencies/integration:** Consumes `agx_opcodes.py`; output is runtime metadata used by optimizer/scheduler/packer.
- **Risks/study notes:** Any schema drift between Python model and C struct layout breaks many backend stages.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opcodes.h.py`
- **Purpose:** Generates opcode enums, immediate bitmasks, enum stringifiers, and `agx_opcode_info` ABI struct declaration.
- **Key symbols/config:** `enum agx_opcode`, generated `enum agx_*`, `agx_encoding`, `agx_opcode_info`, `AGX_IMMEDIATE_*` bit flags.
- **Dependencies/integration:** Shared contract for codegen, optimizer, printer, scheduler, and packer.
- **Risks/study notes:** Generated enum values and immediates ordering are compatibility-critical across all backend components.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opcodes.py`
- **Purpose:** Canonical opcode database: defines instruction set, immediates, enums, schedule classes, encodings, and pseudo-ops.
- **Key symbols/config:** `Opcode/Immediate/Encoding`, helpers `op()`, `immediate()`, `enum()`, extensive opcode list including ALU/memory/texture/CF/barriers/pseudos.
- **Dependencies/integration:** Source-of-truth feeding `*.h.py`/`*.c.py`; also encodes optimizer and packer assumptions (`can_eliminate`, `can_reorder`, `schedule_class`).
- **Risks/study notes:** Contains known TODO/“XXX WRONG SIZE”/unknown barrier semantics; edits require synchronized updates in packing and lowering passes.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_break_if.c`
- **Purpose:** Pattern-matches `if_cmp { break } + pop_exec` into `break_if_*cmp` pseudo-instruction.
- **Key symbols/config:** `match_block()`, `agx_opt_break_if()`, requires `nest==1`, singular then/else blocks.
- **Dependencies/integration:** Depends on prior `agx_opt_empty_else`; simplifies CFG/control-flow sequence for later optimization.
- **Risks/study notes:** Highly structural matcher; sensitive to CFG shape and pass ordering.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_compact_constants.c`
- **Purpose:** Losslessly shrinks float `mov_imm` constants from 32-bit to 16-bit when all uses are float and representable.
- **Key symbols/config:** `agx_opt_compact_constants()`, use-type bitsets (`src_float/src_other`), half conversion checks.
- **Dependencies/integration:** Runs on AGX IR and updates both defs and corresponding source sizes.
- **Risks/study notes:** Currently float-only (`TODO ints`); correctness depends on exact roundtrip conversion and use classification.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_cse.c`
- **Purpose:** Intra-block CSE for eliminable/reorderable AGX instructions.
- **Key symbols/config:** hash/equality (`hash_instr`, `instrs_equal`), `instr_can_cse()` via `agx_opcodes_info` flags, per-block replacement map.
- **Dependencies/integration:** Uses Mesa set+XXH32 utilities; expected early-mid optimizer stage after NIR lowering.
- **Risks/study notes:** Intra-block only (no dominance/global CSE). Equality is field-selective; newly added opcode fields must be reflected here.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_empty_else.c`
- **Purpose:** Removes redundant `else n=1` in blocks that are exactly `else; pop_exec`.
- **Key symbols/config:** small FSM (`STATE_ELSE/POP_EXEC`), `match_block()`, `agx_opt_empty_else()`.
- **Dependencies/integration:** Late/post-RA safe transform noted in comments due to CFG effects.
- **Risks/study notes:** Strict matcher; assumes exact block content and nesting semantics.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_jmp_none.c`
- **Purpose:** Inserts conservative `jmp_exec_none*` forward branches to skip predicated-off regions and improve control-flow performance.
- **Key symbols/config:** heuristic constants (`COST_JMP=19`), `cost_between`, `try_insert_jmp`, handling for `if/else` and `break_if`.
- **Dependencies/integration:** Relies on AGX predication model and CFG block targets; affects packed branch fixups later.
- **Risks/study notes:** Heuristic tuning is workload-sensitive (comment cites Dolphin). Nest/target handling around loops is intentionally conservative.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_promote_constants.c`
- **Purpose:** Promotes hot immediate constants to push uniforms under slot/alignment constraints.
- **Key symbols/config:** `constant_info`, priority heuristic (`uses/size`), uniform assignment with `ALIGN_POT`, `AGX_NUM_UNIFORMS` bound.
- **Dependencies/integration:** Uses `agx_instr_accepts_uniform` and writes `ctx->out->rodata` / `push_count`; skipped for preambles.
- **Risks/study notes:** Greedy knapsack heuristic may miss global optimum but is simple/stable. Must preserve per-op uniform legality.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_opt_register_cache.c`
- **Purpose:** Post-RA liveness-based annotation of register-cache hints (`cache`) and last-use discard bits (`discard`).
- **Key symbols/config:** `postra_liveness()`, `writes_reg()`, per-block reverse walk tracking `alu_reads`.
- **Dependencies/integration:** Operates on physical-register IR after RA; consumed by packer encoding of src hint bits.
- **Risks/study notes:** Skips discard hints on divergent blocks; heuristic `.cache` is local and approximate.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_optimizer.c`
- **Purpose:** Main AGX peephole optimizer with forward and backward propagation/fusion passes.
- **Key symbols/config:** copyprop/immediate inline/fmov propagation, condition fusion (`if_cmp`, `cmpsel`, ballot), bitop/not/signext folding, `agx_optimizer_forward/backward`.
- **Dependencies/integration:** Depends heavily on opcode metadata (`is_float`, operand legality) and SSA single-use tracking.
- **Risks/study notes:** Many opcode-specific legality checks; easy regression point when adding new ops/sizes or changing immediate constraints.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_pack.c`
- **Purpose:** Final instruction encoder from AGX IR to binary, including branch fixups and trap footer emission.
- **Key symbols/config:** numerous per-op pack helpers, `agx_pack_instr`, `agx_pack_alu`, `agx_fixup_branch`, `agx_pack_binary`.
- **Dependencies/integration:** Central consumer of opcode encodings/immediates; depends on RA annotations (`cache/discard`, sizes, alignment), CFG block offsets, device key (`needs_g13x_coherency`).
- **Risks/study notes:** Highest correctness risk area; many `XXX`/quirk bits and strict asserts encode reverse-engineered hardware behavior.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_performance.c`
- **Purpose:** Lightweight occupancy and ALU cycle estimation model for AGX.
- **Key symbols/config:** occupancy table (`max_registers`↔`max_threads`), op timing table (`unit/latency/tp`), `agx_estimate_cycles`.
- **Dependencies/integration:** Uses opcode IDs and stage occupancy constraints; feeds backend performance heuristics/analysis.
- **Risks/study notes:** Model is intentionally crude and partial (ALU-focused, many TODOs), so results are directional rather than exact.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_pressure_schedule.c`
- **Purpose:** Bottom-up local scheduler to reduce register pressure while preserving dependencies and side-effect ordering.
- **Key symbols/config:** DAG build with schedule classes, `calculate_pressure_delta`, greedy `choose_instr`, bail-out if schedule worsens max pressure.
- **Dependencies/integration:** Uses liveness (`agx_compute_liveness`) and opcode schedule classes from opcode metadata.
- **Risks/study notes:** Heuristics are local; handles hazards conservatively. Coverage/sample-mask hoist and `wait_pix` sink are targeted behavior choices.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_print.c`
- **Purpose:** Human-readable AGX IR printer for indices, instructions, blocks, and full shaders.
- **Key symbols/config:** `agx_print_index`, `agx_print_instr`, LUT names for bitops, prints modifiers/flags/immediates/dim/scoreboard/nesting.
- **Dependencies/integration:** Debugging aid used across optimizer/RA/pack validation workflows.
- **Risks/study notes:** Diagnostic-only but critical for developer understanding; formatting must stay aligned with evolving opcode fields.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_register_allocate.c`
- **Purpose:** SSA-based AGX register allocator with spilling/remat integration, phi-web coalescing, live-range splitting via shuffling, and pseudo-op lowering.
- **Key symbols/config:** `agx_ra()`, `agx_calc_register_demand`, union-find phi webs, per-block assignment (`agx_ra_assign_local`), spill/remat decisions, export/preload/phi lowering.
- **Dependencies/integration:** Tightly coupled to liveness, occupancy limits, spilling passes, CFG invariants (no critical edges), and downstream packer constraints.
- **Risks/study notes:** Most complex backend pass; correctness depends on many invariants (alignment, kill semantics, loop-header handling, reg bounds). Excellent candidate for focused tracing with RA validation enabled.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_reindex_ssa.c`
- **Purpose:** Compacts SSA indices to reduce memory footprint after transformations.
- **Key symbols/config:** `agx_reindex_ssa()`, two-pass remap of dests then sources, updates `ctx->alloc`.
- **Dependencies/integration:** Utility cleanup pass after SSA-repair/optimization.
- **Risks/study notes:** Assumes valid SSA numbering and full remap coverage.

## FILE: `sources/graphics/mesa/src/asahi/compiler/agx_repair_ssa.c`
- **Purpose:** Repairs broken SSA using Braun et al. algorithm; inserts/seals phis, resolves reads recursively, then removes trivial phis and reindexes SSA.
- **Key symbols/config:** `repair_ctx/repair_block`, `resolve_read`, `seal_block`, `seal_loop_headers`, `agx_opt_trivial_phi`, `agx_repair_ssa`.
- **Dependencies/integration:** Uses CFG predecessor/successor structure, hash maps for per-block defs, AGX builder for phi insertion.
- **Risks/study notes:** Loop-header sealing and phi-sideband usage (`phi->imm`) are subtle. Also strips invalid kill bits on phis, which RA correctness depends on.

