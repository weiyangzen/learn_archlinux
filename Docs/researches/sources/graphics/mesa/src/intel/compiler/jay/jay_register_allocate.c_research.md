# Research: sources/graphics/mesa/src/intel/compiler/jay/jay_register_allocate.c

Source group: `group-021515-4d84dd357f14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_opcodes.py`
- **Purpose:** Canonical opcode schema for Jay IR; defines opcode metadata used by generators and compiler passes.
- **Important symbols/config:** `Opcode` dataclass, `Props` bitflags, `op(...)` builder, global `OPCODES`, `ENUMS` for extra enum fields.
- **Dependencies:** Python stdlib (`enum`, `dataclasses`, typing); consumed by codegen scripts (`jay_opcodes_gen.py`, other `*.py` generators).
- **Integration role:** Single source of truth for opcode arity, modifier support (`sat`, `cmod`, negate mask), side effects, commutativity, and per-op extra payload fields.
- **Risks:** Metadata drift from backend legality (if hardware constraints change but flags/types are not updated); `NO_DEST` semantics are encoded via flags and easy to misuse.
- **Study notes:** Track special ops (`send`, phi pair, packing/swizzle ops) and comments documenting semantic constraints not expressible in type fields.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_opcodes_gen.py`
- **Purpose:** Generates `jay_opcodes.h` and `jay_opcodes.c` from `OPCODES`.
- **Important symbols/config:** `HEADER_TEMPLATE`, `CODE_TEMPLATE`, CLI flags `--code`/`--header`, `jay_opcode_infos`.
- **Dependencies:** `mako`, `jay_opcodes.OPCODES`, Python argparse/sys.
- **Integration role:** Bridges Python opcode metadata to C runtime tables used by validation/optimization/lowering.
- **Risks:** Template/runtime mismatch if `Opcode` fields evolve; generator failures are runtime (`Exception`) and surfaced as mako text output.
- **Study notes:** Confirm enum ordering stability, because opcode enum ordinal is used widely across C passes.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_opt_dead_code.c`
- **Purpose:** Dead code elimination pass over Jay IR.
- **Important symbols/config:** `live_set` bitset, logic for nulling dead `dst`/`cond_flag`, special handling for `JAY_OPCODE_SEND`, phi source cleanup.
- **Dependencies:** IR traversal macros, `jay_opcode_infos` side-effect metadata, bitset utilities.
- **Integration role:** Late cleanup after transforms/propagation; removes instructions with no surviving dataflow effects.
- **Risks:** Conservative side-effect model (`send` hardcoded; atomics TODO); may leave dead code after phi removal by design.
- **Study notes:** Understand predication rewrite in-place (converting dead writes to predicated null-dst form) before removal.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_opt_predicate.c`
- **Purpose:** Converts short control-flow `if/else` structures into predicated instructions.
- **Important symbols/config:** `predicate_block`, `predicate_if`, instruction eligibility checks (flags, opcode exclusions, no-mask constraints), instruction-count `limit`.
- **Dependencies:** Builder APIs for predicate insertion, CFG/logical successor structure, opcode enums.
- **Integration role:** CFG simplification and potential performance improvement by reducing branch/control-flow instructions.
- **Risks:** ISA restrictions are encoded as local heuristics; branch-hoisting assumptions rely on block layout invariants.
- **Study notes:** Pay attention to break/while special-case optimization and `IF` negation rewrite when then-block disappears.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_opt_propagate.c`
- **Purpose:** Forward/backward propagation pass suite (copy/modifier/not/cmod/saturate fusion and local flag logic fusion).
- **Important symbols/config:** `propagate_cmod`, `propagate_modifier`, `propagate_not`, `propagate_fsat`, `local_fuse_flag_and_or`, dual passes `jay_opt_propagate_forwards/backwards`.
- **Dependencies:** Opcode capability table (`jay_opcode_infos`), bitsets, LUT utilities, SSA def/use tracking.
- **Integration role:** Core IR simplifier reducing instruction count and improving RA/scheduling opportunities.
- **Risks:** Many legality gates are pattern-specific and partial (`TODO` comments); cross-block flag/ballot constraints are subtle and easy to regress.
- **Study notes:** Follow the file-awareness and local-only restrictions; several transforms intentionally avoid global propagation for correctness.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_print.c`
- **Purpose:** Human-readable printer for Jay IR (types, defs/srcs, instructions, blocks/functions).
- **Important symbols/config:** string tables (`jay_conditional_mod_str`, file/type names), `jay_print_inst`, `jay_print_block`, SSA/collect formatting, SWSB dependency display.
- **Dependencies:** IR and opcode info, LUT helpers, BRW/TGL enum headers for pipe/sync labels.
- **Integration role:** Debugging and validation diagnostics backbone.
- **Risks:** Pretty-print assumptions must track evolving IR fields; incorrect rendering can hide real compiler issues during debugging.
- **Study notes:** Phi formatting is split into grouped `phi_dst`/`phi_src`; predication/default formatting clarifies transformed control flow.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_private.h`
- **Purpose:** Internal Jay compiler interface: debug flags, pass declarations, utility entry points.
- **Important symbols/config:** `JAY_DBG_*` bitflags, pass prototypes (`opt_*`, `lower_*`, `schedule_*`, RA/spill/validate), NIR/program-data hooks.
- **Dependencies:** `jay_ir.h`, `nir.h`, Intel prog-data types via included headers in users.
- **Integration role:** Central contract among Jay compilation units; orchestrates pipeline stages.
- **Risks:** Header-level API drift can break pass ordering assumptions silently.
- **Study notes:** `jay_validate`/`jay_validate_ra` are debug-only no-ops in release builds, so invariants rely on test/debug coverage.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_prog_data.c`
- **Purpose:** Populates stage-specific Intel prog_data from NIR/Jay requirements (especially FS/VS payload and interpolation setup).
- **Important symbols/config:** barycentric mode mapping, FS intrinsic scan (`gather_fs_info`), URB setup (`calculate_urb_setup`), depth/stencil/sample/coarse dispatch decisions.
- **Dependencies:** BRW compiler/NIR helpers, intel device info, shader info flags.
- **Integration role:** Connects IR behavior to hardware pipeline programming fields consumed later by driver/hardware state upload.
- **Risks:** Heavy device-generation and workaround conditionals; miscomputed dispatch/interp modes can cause hangs or rendering correctness bugs.
- **Study notes:** Coarse-pixel and mesh paths contain TODO/partial handling; verify assumptions around dynamic sample interpolation and per-primitive maps.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_register_allocate.c`
- **Purpose:** Main register allocator: spill-fit, local assignment with shuffles, phi-web coalescing, SSA deconstruction support.
- **Important symbols/config:** `jay_ra_state`, union-find phi web (`phi_web_*`), parallel copy resolver, stride/alignment legality helpers, partition usage, per-block local RA.
- **Dependencies:** Liveness/demand data, spill pass, IR builder, partition metadata, bitsets/sparse sets/dynarrays.
- **Integration role:** Converts SSA virtual defs into concrete file-local registers, then prepares for physical lowering and codegen.
- **Risks:** High complexity and many invariants (kill bits, tie rules, stride restrictions, phi copies); subtle regressions can surface as invalid codegen.
- **Study notes:** Read in flow: partition assumptions -> spill prepass -> local RA -> global reconciliation -> phi copy insertion -> optional spill lowering fixups.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_repair_ssa.c`
- **Purpose:** Reconstructs valid SSA after transformations that break SSA (notably spilling/reloads).
- **Important symbols/config:** Braun et al. algorithm adaptation; block-local def maps, incomplete phis, trivial-phi elimination via remap table.
- **Dependencies:** hash tables, dynarrays, linear alloc, IR builder/opcode helpers.
- **Integration role:** Restores SSA invariants required by later validation/optimization/RA logic.
- **Risks:** Loop-header sealing/backedge handling is delicate; incorrect remap/phi insertion corrupts dominance assumptions globally.
- **Study notes:** Key phases are lookup with lazy-phi creation, fixed-point trivial-phi elimination, then full source/dst/cond remap application.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_schedule.c`
- **Purpose:** Pre-RA pressure-aware bottom-up list scheduler to reduce register pressure/spilling.
- **Important symbols/config:** DAG construction per block, pressure delta model (`calculate_pressure_delta_*`), greedy `choose_inst`, apply-only-if-improves policy.
- **Dependencies:** liveness/demand data, DAG helper, sparse bitsets, dynarrays.
- **Integration role:** Reorders instructions in high-pressure blocks before RA to lower spill probability.
- **Risks:** Hazard model is intentionally simplified (serialized side effects/address); may miss ILP or over-constrain with conservative ordering.
- **Study notes:** Designed around “do no harm” heuristic; actual safety depends on mapping from logical pressure model to physical constraints.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_simd_width.c`
- **Purpose:** Computes required SIMD splitting factor per instruction.
- **Important symbols/config:** `max_simd_width` opcode-specific caps, stride-based 64-bit restrictions, `jay_simd_split`.
- **Dependencies:** IR/opcode helpers and shader stride metadata.
- **Integration role:** Guides codegen emission loops and legality under hardware regioning constraints.
- **Risks:** Missing an opcode-specific cap can produce illegal regions; over-splitting can reduce performance.
- **Study notes:** Special handling for quad/pixel helper ops and shuffle-like behavior is central.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_spill.c`
- **Purpose:** SSA-based spilling and live-range splitting (Braun/Hack style with next-use distances).
- **Important symbols/config:** `spill_ctx`, sparse next-use sets, `limit()` eviction policy, `min_algorithm`, edge coupling code for block transitions and phi consistency.
- **Dependencies:** liveness/sparse bitsets/worklist/dynarray, builder/repair_ssa/dead_code passes.
- **Integration role:** Ensures GPR demand fits target limit before RA, then repairs SSA and cleans up.
- **Risks:** Rematerialization currently mostly unimplemented (`can_remat` false); coupling/phi spill-fill correctness is complex and critical.
- **Study notes:** Two-stage nature matters: analysis over CFG boundaries, then local insertion plus post-fix (`jay_repair_ssa`, `jay_opt_dead_code`).

## `sources/graphics/mesa/src/intel/compiler/jay/jay_to_binary.c`
- **Purpose:** Lowers post-RA Jay IR to Intel EU binary using BRW codegen.
- **Important symbols/config:** type/register mapping (`to_brw_reg_type`, `to_brw_reg`), per-op emitter switch, SIMD split emission, predicate/cmod/saturate/SWSB handling.
- **Dependencies:** BRW EU APIs, partition mapping, simd split logic, opcode metadata/accessors.
- **Integration role:** Final backend stage producing executable kernel and reloc/const-data metadata.
- **Risks:** Large opcode switch is a correctness hotspot; mapping mistakes in regioning/offset/type/flag handling can yield invalid hardware instructions or hangs.
- **Study notes:** Read alongside opcode definitions and post-RA invariants; many paths assume upstream legality checks already enforced.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_validate.c`
- **Purpose:** Debug-only IR validator for SSA/form/type/control-flow/predication/opcode invariants.
- **Important symbols/config:** `validate_inst`, block state machine (`STATE_PHI_DST/NORMAL/LATE`), critical-edge checks, source-word expectations.
- **Dependencies:** opcode info table, IR traversal, printing for diagnostics.
- **Integration role:** Safety net across pass pipeline; catches invariant violations early in debug/test builds.
- **Risks:** Release builds skip validation; unchecked regressions can slip through without strong test coverage.
- **Study notes:** Invariants here document implicit compiler contracts; it is a good map of required pre/post conditions around each pass stage.

## `sources/graphics/mesa/src/intel/compiler/jay/jay_validate_ra.c`
- **Purpose:** Debug-only validator that register assignment preserves SSA value flow across blocks.
- **Important symbols/config:** per-block `regfile` snapshots, source verification against expected SSA channels, predecessor-state intersection at block entry.
- **Dependencies:** partition helpers, IR iteration, linear alloc/ralloc.
- **Integration role:** Verifies RA correctness before and across phi/lowered-copy behavior.
- **Risks:** Loop-header special handling is conservative; complex CFG corner cases can still be subtle.
- **Study notes:** Especially useful when modifying RA shuffling, phi copy insertion, or stride partition logic.

## `sources/graphics/mesa/src/intel/compiler/jay/meson.build`
- **Purpose:** Build integration for Jay library, generated headers/sources, and tests.
- **Important symbols/config:** custom targets for opcode/header generators, `libintel_compiler_jay_files`, `static_library(...)`, test target `jay_tests`.
- **Dependencies:** Python generator scripts, NIR/intel dev deps, gtest for optional tests.
- **Integration role:** Wires codegen artifacts into compilation and exports dependency objects for other Mesa components.
- **Risks:** Generated-file dependency mismatches can produce stale builds; missing script deps can hide metadata changes.
- **Study notes:** `jay_opcodes.py` is a central dependency for multiple generated artifacts (`jay_opcodes`, `jay_extra_info`, `jay_builder_opcodes`).

## `sources/graphics/mesa/src/intel/compiler/jay/register-file.md`
- **Purpose:** Design/terminology doc for Jay logical-vs-physical register model and partitioning motivation.
- **Important symbols/config:** definitions of lane/subgroup/uniform/GPR/UGPR/GRF/scalar/vector; constraints for EOT sends and payload mapping.
- **Dependencies:** Conceptual doc; informs RA/partition/codegen code.
- **Integration role:** Explains why Jay uses separate logical files and static split before post-RA physical mapping.
- **Risks:** If implementation evolves faster than this doc, terminology/design assumptions may become stale.
- **Study notes:** Good prerequisite before reading `jay_partition_grf`, `to_def_grf_16`, and spill/RA interactions.

