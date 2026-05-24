# Research: sources/graphics/mesa/src/compiler/nir/nir_opt_vectorize_io_vars.c

Source group: `group-020874-51df6a0d9f37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/nir/nir_opt_vectorize_io.c`
- **Purpose:** Basic-block-local IO vectorization pass for lowered IO intrinsics (`load_input`/`store_output` family), including 16-bit low/high merge to 32-bit when legal, plus local dead-store elimination for overwritten output channels.
- **Important symbols/configuration:**
  - `compare_is_not_vectorizable`, `compare_intr`: grouping/sorting rules for compatible scalar IO ops.
  - `vectorize_load`, `vectorize_store`, `vectorize_slot`, `vectorize_batch`: core merge pipeline.
  - `nir_opt_vectorize_io(shader, modes, allow_holes)`: public entry.
  - Options/flags: `nir_io_vectorizer_ignores_types`, `nir_io_prefer_scalar_fs_inputs`, `nir_io_radv_intrinsic_component_workaround`.
  - Semantic constraints handled: `high_16bits`, `gs_streams`, XFB metadata, `no_signed_zero`, `no_varying`, `no_sysval_output`.
- **Dependencies:** NIR IR/intrinsics/semantics, `nir_builder`, `util_dynarray`, bitset helpers, instruction indexing metadata.
- **Integration role:** Runs after IO lowering to scalar intrinsics; improves backend IO efficiency and reduces redundant scalar traffic; preserves ordering boundaries around TCS barriers/GS emits/output load-store hazards.
- **Risks:**
  - Wrong grouping by semantics/type/component could miscompile IO layout.
  - XFB and GS stream handling is subtle; incorrect merge logic can corrupt transform feedback/stream routing.
  - `allow_holes` can widen loads intentionally; beneficial on some hardware but may increase unused fetches on others.
- **Study notes:** Follow 3-step merge flow (`low/high16->32`, `high16`, `rest`) and batch break conditions; these are the safety core.

---

### `sources/graphics/mesa/src/compiler/nir/nir_opt_vectorize_io_vars.c`
- **Purpose:** Merges compatible shader IO variables at variable/deref level (same slot components), enabling later lowering passes to emit vectorized IO operations.
- **Important symbols/configuration:**
  - `variables_can_merge`: legality gate (type/base/interp/index/per-view/XFB restrictions, 32-bit only).
  - `create_new_io_vars`: creates merged replacement vars and tracks old vars to demote.
  - `build_array_deref_of_new_var*`, `build_array_index`: reconstruct deref chains for rewritten loads/stores.
  - `nir_opt_vectorize_io_vars_impl`, `nir_opt_vectorize_io_vars`: pass entry.
  - Extra helper: `nir_lower_tess_level_array_vars_to_vec`.
- **Dependencies:** GLSL type system helpers, NIR deref builder/rewrites, dynarray bookkeeping, metadata (dominance/control-flow).
- **Integration role:** Earlier structural optimization before intrinsic-level IO vectorization; prepares cleaner variable topology for `nir_lower_io_vars_to_temporaries` and combine/CSE opportunities.
- **Risks:**
  - Dref/index reconstruction in flat mode is intricate; off-by-one in slot math can redirect IO.
  - Explicitly avoids several unsafe cases (compact, per_view, explicit XFB, VS overlapping inputs); removing guards would be risky.
  - Store rewrite inserts undef-filled lanes for partial writes; correctness depends on follow-up lowering.
- **Study notes:** Understand two merge modes: contiguous component merge and optional “flat vec4 per slot” merge; then track load/store rewrite path.

---

### `sources/graphics/mesa/src/compiler/nir/nir_passthrough_gs.c`
- **Purpose:** Builds synthetic passthrough geometry shader for pipelines/drivers needing GS mediation (topology conversion, edge flag emulation, primitive ID passthrough).
- **Important symbols/configuration:**
  - Topology helpers: `gs_in_prim_for_topology`, `gs_out_prim_for_topology`, `vertices_for_prim`.
  - `copy_vars`: recursive deref copy utility.
  - `nir_create_passthrough_gs(...)`: main constructor (sets `nir->info.gs.*`, clones IO vars, emits vertices/primitives).
  - Handles options: `emulate_edgeflags`, `force_line_strip_out`, `passthrough_prim_id`.
- **Dependencies:** NIR builder, shader info metadata, transform feedback (`nir_xfb_info`), Mesa primitive enums/helpers.
- **Integration role:** Runtime shader synthesis path used by drivers for fixed-function compatibility or internal lowering without user-authored GS.
- **Risks:**
  - Primitive/topology mapping errors can alter emitted geometry.
  - Flat interpolation/provoking-vertex selection logic (`load_flat_mask`, `load_provoking_last`) is easy to get wrong.
  - Edgeflag emulation adds control flow and `end_primitive` behavior that may affect strip continuity.
- **Study notes:** Validate vertex loop bounds for adjacency primitives and `needs_closing` path; those branches define output correctness.

---

### `sources/graphics/mesa/src/compiler/nir/nir_passthrough_tcs.c`
- **Purpose:** Builds synthetic passthrough TCS for hardware/drivers that require TCS when TES is present.
- **Important symbols/configuration:**
  - `nir_create_passthrough_tcs_impl`: emits tess level outputs from system defaults and forwards selected varyings per invocation.
  - `nir_create_passthrough_tcs`: gathers VS output locations and calls impl.
  - Sets `shader->info.tess.tcs_vertices_out = patch_vertices`.
- **Dependencies:** NIR builder, system values (`SYSTEM_VALUE_TESS_LEVEL_*_DEFAULT`), tess varying slots.
- **Integration role:** Internal pipeline glue to preserve tessellation behavior when application omits TCS.
- **Risks:**
  - Relies on backend support for tess-level default load intrinsics.
  - Filters illegal TCS semantics explicitly; missing a forbidden semantic would be invalid IR/pipeline state.
  - Uses `vec4[]`-typed passthrough for locations; assumptions depend on previous-stage output layout conventions.
- **Study notes:** Check semantic skip list and per-invocation copy (`load/store_array_var` with `invocation_id`) when debugging tess passthrough issues.

---

### `sources/graphics/mesa/src/compiler/nir/nir_phi_builder.c`
- **Purpose:** Utility to place/build SSA phi nodes lazily from known def blocks, using dominance frontiers.
- **Important symbols/configuration:**
  - `nir_phi_builder`, `nir_phi_builder_value` internal state.
  - `NEEDS_PHI` sentinel and hash table keyed by block index (`INDEX_TO_KEY`).
  - API flow: `nir_phi_builder_create` -> `nir_phi_builder_add_value` -> per-block set/get defs -> `nir_phi_builder_finish`.
  - On-demand phi creation in `nir_phi_builder_value_get_block_def`.
- **Dependencies:** Dominance metadata, block indices, hash/set/exec list utilities, NIR phi/undef constructors.
- **Integration role:** Shared infrastructure for passes repairing/building SSA without full conversion pipeline.
- **Risks:**
  - Requires accurate metadata (`block_index`, `dominance`); stale metadata breaks placement.
  - Correctness depends on client registering block defs in dominance-respecting order.
  - End-block special-case avoids illegal phi insertion there; misuse by callers can still create logical gaps.
- **Study notes:** The deferred-source fill in `finish` is key for loop backedges; this design avoids premature invalid SSA assumptions.

---

### `sources/graphics/mesa/src/compiler/nir/nir_phi_builder.h`
- **Purpose:** Public contract for the phi builder helper.
- **Important symbols/configuration:** Declares opaque structs and four core APIs (`create`, `add_value`, `set_block_def`, `get_block_def`, `finish`), with usage pattern and ordering caveats documented.
- **Dependencies:** `nir_defines.h`, bitset types for def-block sets.
- **Integration role:** Lightweight API consumed by NIR transformations needing targeted phi insertion.
- **Risks:** Misordering `set_block_def` calls can select wrong reaching definition; forgetting `finish` leaves phis unmaterialized.
- **Study notes:** Header comments are operationally important; they effectively define required traversal discipline.

---

### `sources/graphics/mesa/src/compiler/nir/nir_precompiled.h`
- **Purpose:** Header-only helper suite for Mesa internal OpenCL-kernel precompile workflows: argument layout derivation, variant indexing, codegen of enums/structs/macros/maps, and per-variant NIR construction.
- **Important symbols/configuration:**
  - Layout/types: `nir_precomp_opts`, `nir_precomp_layout`, `NIR_PRECOMP_MAX_ARGS`.
  - Variant parsing/indexing: `nir_precomp_parse_variant_param`, `nir_precomp_nr_variants`, `nir_precomp_decode_variant_index`, `nir_precomp_index`.
  - Code generation printers: `nir_precomp_print_program_enum`, `...layout_struct`, `...dispatch_macros`, `...binary_map`, target maps/header/blob helpers.
  - Runtime builder: `nir_precompiled_build_variant(...)`.
- **Dependencies:** NIR function/shader model, serialization (`nir_serialize`), blob helpers, C stdio/string/ctype/inttypes, Mesa macros.
- **Integration role:** Connects build-time shader compilation/reflection to runtime dispatch ABI for driver-internal compute kernels.
- **Risks:**
  - ABI/layout mismatches are critical; padding/alignment logic must match target upload path.
  - Variant suffix convention (`__N`) is string-based and brittle to naming mistakes.
  - Macro-generated dispatch relies on driver-provided `MESA_DISPATCH_PRECOMP` correctness.
- **Study notes:** Focus on the contract between `nir_precomp_derive_layout` and generated `struct *_args`/dispatch macros; this is the central correctness boundary.

---

### `sources/graphics/mesa/src/compiler/nir/nir_print.c`
- **Purpose:** Comprehensive NIR textual printer/debug dumper for shaders, functions, CFG, instructions, metadata, constants, types, and annotations.
- **Important symbols/configuration:**
  - Core state: `print_state` (name maps, annotation table, inferred type bitsets, divergence/debug info).
  - Instruction printers: `print_*_instr` for ALU/intrinsic/tex/deref/phi/etc.
  - CFG printers: `print_block`, `print_if`, `print_loop`, `print_function_impl`.
  - Public APIs: `nir_print_shader`, `nir_shader_as_str`, `nir_print_instr`, `nir_print_deref`, annotation/log helpers, debug-info gather.
  - Controlled by `NIR_DEBUG(...)` flags (inline consts, pass flags, struct decls, etc.).
- **Dependencies:** Broad NIR core APIs, GLSL type helpers, shader info enums, hashing/sets, memstream, logging/blake3 helpers, util formatting.
- **Integration role:** Primary diagnostics/inspection surface for compiler developers and pass debugging; also used for logging and debug-line remapping.
- **Risks:**
  - Large switch-heavy formatter can lag behind new opcodes/intrinsics if not updated.
  - Debug-info line accounting (`nir_gather_debug_info`) depends on synchronized print output behavior.
  - Must avoid mutating IR except explicit indexing/inference helpers used for printing.
- **Study notes:** For pass debugging, `print_intrinsic_instr` and `print_shader_info` are high-value; they expose IO semantics, access flags, and stage-specific metadata.

---

### `sources/graphics/mesa/src/compiler/nir/nir_propagate_invariant.c`
- **Purpose:** Backward fixed-point propagation of invariance through SSA defs, control flow, deref variables, and some memory/image operations; marks math as exact where required.
- **Important symbols/configuration:**
  - Flag model: `var_all_invariant`, `var_all_alias_invariant`, `var_any_invariant`.
  - Core helpers: `add_src`, `add_cf_node`, `add_var`, `var_is_invariant`, `is_image`.
  - Engine: `propagate_invariant_instr`, `propagate_invariant_impl`.
  - Public entry: `nir_propagate_invariant(shader, invariant_prim)`; optional prim-affecting output seeding.
- **Dependencies:** NIR SSA/instruction traversal, variable modes/access qualifiers (`ACCESS_RESTRICT`, alias/shared flags), fp-math controls.
- **Integration role:** Enforces determinism-sensitive behavior by expanding invariant set and tightening FP transformation permissions (`nir_fp_exact`) where needed.
- **Risks:**
  - Alias reasoning is conservative but subtle (SSBO/global/image/shared); mistakes can over/under-propagate invariance.
  - Propagation through control dependencies (if/phi predecessor chains) is easy to miss in custom edits.
  - Must run after inlining (explicitly unreachable on call instrs).
- **Study notes:** The pass combines value-level and memory-object-level invariance; study `var_is_invariant` + image read/write handling together for full picture.

