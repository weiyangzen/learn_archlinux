# Research: sources/graphics/mesa/src/compiler/glsl/lower_vec_index_to_cond_assign.cpp

Source group: `group-020847-0c9971e027cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/compiler/glsl/lower_packing_builtins.cpp`
- **Purpose:** Lowers GLSL pack/unpack builtins (`packSnorm*`, `unpackUnorm*`, `packHalf2x16`, etc.) into explicit IR ops when target capabilities or extension support require software lowering.
- **Important symbols/config:** `lower_packing_builtins_op` bitmask; `lower_packing_builtins_visitor`; capability flags `has_shading_language_packing`, `has_gpu_shader5`, `has_half_float_packing`; optional use of `bitfield_insert`/`bitfield_extract` via `LOWER_PACK_USE_BFI/BFE`.
- **Dependencies:** `ir_builder`, `ir_rvalue_visitor`, GLSL builtin type singletons (`glsl_type_builtin_*`), IR ops (`round_even`, `clamp`, bitcasts, shifts, swizzles).
- **Integration role:** Mid-lowering pass that canonicalizes semantic builtins into backend-friendly primitive IR before later scalar/vector optimizations and NIR conversion.
- **Risks:** Numeric edge cases around half/NaN/Inf and sign-extension correctness are subtle; pass behavior depends heavily on correct `op_mask` configuration.
- **Study notes:** Read `pack_half_1x16_nosign` / `unpack_half_1x16_nosign` first; they encode most of the tricky IEEE conversion logic.

### `sources/graphics/mesa/src/compiler/glsl/lower_precision.cpp`
- **Purpose:** Demotes eligible high-level GLSL IR expressions/variables from 32-bit to 16-bit (float/int/uint) based on precision qualifiers and hardware caps.
- **Important symbols/config:** `find_lowerable_rvalues_visitor`, `find_precision_visitor`, `lower_precision_visitor`, `lower_variables_visitor`; `can_lower_type`; `handle_call`; conversion ops (`ir_unop_f2fmp`, `ir_unop_f162f`, `i2imp`, `u2ump`, etc.); screen caps (`fp16`, `int16`, `fp16_derivatives`, `glsl_16bit_consts`, `glsl_16bit_load_dst`).
- **Dependencies:** `pipe_screen` shader caps, util hash/set, half-float conversion (`_mesa_float_to_half`), IR call inlining and builtin cloning.
- **Integration role:** Precision-lowering stage before final backend IR lowering; also rewrites builtin call signatures/body for lowered variants.
- **Risks:** Precision inference is context-sensitive (calls, image formats, special builtins); wrong inference can cause correctness regressions or type mismatch cascades.
- **Study notes:** The pass is two-phase: identify lowerable roots, then rewrite rvalues/types and patch variable/interface boundaries.

### `sources/graphics/mesa/src/compiler/glsl/lower_subroutine.cpp`
- **Purpose:** Replaces GLSL subroutine calls with an explicit if-ladder dispatch on subroutine uniform values.
- **Important symbols/config:** `lower_subroutine_visitor::visit_leave(ir_call*)`, `call_clone`, `subr_to_int`, parse-state arrays `state->subroutines`/`num_subroutines`.
- **Dependencies:** GLSL parse state (`glsl_parser_extras.h`), IR builder `if_tree`, function signature matching.
- **Integration role:** Removes high-level subroutine abstraction early so later IR passes operate on normal control flow + direct calls.
- **Risks:** Assumes matching signatures and compatibility tables are valid; if no compatible branch is built, original call is removed, so correctness depends on prior validation.
- **Study notes:** Focus on compatibility filtering (`subroutine_types`) and reverse iteration that builds nested `if/else` chain.

### `sources/graphics/mesa/src/compiler/glsl/lower_vec_index_to_cond_assign.cpp`
- **Purpose:** Rewrites `interpolateAt*` with vector extract operands into form that preserves l-value interpolant semantics before later vector-index lowering.
- **Important symbols/config:** `convert_vector_extract_to_cond_assign`; detects `ir_unop_interpolate_at_centroid`, `ir_binop_interpolate_at_offset/sample` with inner `ir_binop_vector_extract`.
- **Dependencies:** IR expression construction, visitor hooks for expressions/swizzles/assignments/calls/returns/ifs.
- **Integration role:** Correctness-preserving pre-transform for dynamic vector indexing + interpolation paths.
- **Risks:** Only handles specific expression shapes; relies on other passes for full vector index lowering.
- **Study notes:** This file is narrower than its header comment suggests; it mostly normalizes interpolate/extract ordering.

### `sources/graphics/mesa/src/compiler/glsl/lower_vector_derefs.cpp`
- **Purpose:** Lowers vector dereference arrays (`vec[idx]`) into `vector_extract`/`vector_insert`-style IR or conditional component assignments when needed.
- **Important symbols/config:** `vector_deref_visitor::visit_enter(ir_assignment*)`, `handle_rvalue`; TCS+shader-out special path emits conditional write-mask assignments to avoid load-modify-store races.
- **Dependencies:** IR builder, shader stage enum, variable modes (`shader_storage`, `shader_shared`, UBO detection).
- **Integration role:** Makes vector component accesses explicit and backend-lowerable while respecting memory model constraints.
- **Risks:** Concurrency-sensitive cases (SSBO/shared/TCS outputs) are fragile; out-of-bounds constant writes are dropped per spec undefined behavior.
- **Study notes:** Check mode-based exclusions carefully. Also, `progress` exists but is not obviously set in this file, which is worth verifying against caller expectations.

### `sources/graphics/mesa/src/compiler/glsl/main.cpp`
- **Purpose:** CLI entrypoint for standalone GLSL compiler tool.
- **Important symbols/config:** `compiler_opts` (`--dump-ast`, `--dump-hir`, `--dump-lir`, `--link`, `--just-log`, `--lower-precision`, `--version`), `standalone_compile_shader`.
- **Dependencies:** `getopt_long`, standalone scaffolding (`standalone.h`), local `gl_context`.
- **Integration role:** Developer/offline driver for invoking GLSL frontend and IR dumping.
- **Risks:** Minimal; mostly argument parsing and usage handling.
- **Study notes:** Useful for reproducing pass behavior from command line during research/debug.

### `sources/graphics/mesa/src/compiler/glsl/meson.build`
- **Purpose:** Build graph for GLSL compiler library/tooling.
- **Important symbols/config:** custom targets for parser/lexer (`bison`, `flex`), generated headers (`ir_expression_operation_*`, embedded GLSL blobs), static libs (`libglsl`, `libglsl_util`, `libglsl_standalone`), executable `glsl_compiler`.
- **Dependencies:** Meson tool variables (`prog_bison`, `prog_flex_cpp`, `prog_python`), NIR/mesa util deps.
- **Integration role:** Declares compilation units and generated artifacts that wire the full GLSL frontend pipeline.
- **Risks:** Generator command differences (bison variants) and build-option gating can cause platform-specific breakage.
- **Study notes:** `files_libglsl` list is a good index of optimization/lowering passes and frontend components.

### `sources/graphics/mesa/src/compiler/glsl/opt_algebraic.cpp`
- **Purpose:** Algebraic simplification/reassociation pass on IR expressions.
- **Important symbols/config:** `ir_algebraic_visitor`; `reassociate_constant`; saturate-pattern rewrites around min/max; interpolateAt* demotion removal.
- **Dependencies:** constant folding helpers, IR builder, type checks.
- **Integration role:** Canonicalizes expression trees to unlock later constant folding and reduce op count.
- **Risks:** Skips invariant/precise assignment trees due precision safety; incorrect reassociation could otherwise violate GLSL precision constraints.
- **Study notes:** High-value patterns are constant reassociation and min/max-to-`saturate` transforms.

### `sources/graphics/mesa/src/compiler/glsl/opt_dead_builtin_variables.cpp`
- **Purpose:** Removes unused built-in variables pre-link while preserving linker/spec constraints.
- **Important symbols/config:** `optimize_dead_builtin_variables`; mode filtering; keeps redeclared vars; preserves specific builtins (`gl_ModelViewProjectionMatrix`, `gl_Vertex`, `*Transpose*`).
- **Dependencies:** `is_gl_identifier`, variable metadata (`how_declared`, `used`, mode).
- **Integration role:** Reduces built-in clutter before link/resource accounting.
- **Risks:** Must preserve variables required by implicit builtin-function dependencies and later linker rules.
- **Study notes:** The preservation list documents non-obvious historical coupling in legacy GLSL builtins.

### `sources/graphics/mesa/src/compiler/glsl/opt_dead_code.cpp`
- **Purpose:** Dead assignment and declaration elimination based on variable reference/assignment counts.
- **Important symbols/config:** `do_dead_code`, `do_dead_code_unlinked`, `ir_variable_refcount_visitor`; protects outputs/SSBO writes and some uniform cases.
- **Dependencies:** refcount visitor hash table, variable modes, uniform block packing rules.
- **Integration role:** Core cleanup pass after inlining/simplification to reduce IR size/noise.
- **Risks:** Requires linked-context assumptions for global-side-effect correctness; unlinked variant exists to limit scope.
- **Study notes:** Pay attention to special handling for uniforms in std140/shared blocks and subroutine types.

### `sources/graphics/mesa/src/compiler/glsl/opt_flatten_nested_if_blocks.cpp`
- **Purpose:** Flattens `if (x) { if (y) { ... } }` into `if (x && y) { ... }` when structure is trivial.
- **Important symbols/config:** `nested_if_flattener::visit_leave(ir_if*)`; only applies when no else blocks and inner if is sole then-instruction.
- **Dependencies:** IR builder `logic_and`.
- **Integration role:** Control-flow simplification before further CFG/SSA optimizations.
- **Risks:** Intentionally conservative to avoid semantic changes.
- **Study notes:** Small targeted transform; easy to reason about and test.

### `sources/graphics/mesa/src/compiler/glsl/opt_function_inlining.cpp`
- **Purpose:** Inlines function calls by cloning callee body, mapping parameters, rewriting returns, and handling out/inout semantics.
- **Important symbols/config:** `ir_call::generate_inline`; `should_replace_variable`; `ir_save_lvalue_visitor`; `replace_return_with_assignment`; opaque/builtin parameter replacement.
- **Dependencies:** cloning with pointer hash table, deref/assignment visitors, function signature metadata.
- **Integration role:** Major enabler for local optimizations (algebraic, dead code, grafting) by exposing cross-call expression structure.
- **Risks:** Correct argument evaluation order and l-value capture are critical; opaque/resource variables need replacement (not copy) semantics.
- **Study notes:** Read call-time evaluation comments; they encode key spec-driven behavior for array indices and out params.

### `sources/graphics/mesa/src/compiler/glsl/opt_if_simplification.cpp`
- **Purpose:** Simplifies if-statements by removing empty branches, folding constant conditions, and inverting empty-then cases.
- **Important symbols/config:** `ir_if_simplification_visitor::visit_leave(ir_if*)`.
- **Dependencies:** constant-expression evaluation on condition nodes.
- **Integration role:** Basic control-flow cleanup, often feeding dead-code elimination.
- **Risks:** Needs reliable constant folding; otherwise safe/local transform.
- **Study notes:** Another conservative pass; easy checkpoint for IR readability improvements.

### `sources/graphics/mesa/src/compiler/glsl/opt_minmax.cpp`
- **Purpose:** Prunes redundant operands in min/max expression trees using range reasoning (alpha-beta-like).
- **Important symbols/config:** `minmax_range`, `compare_components`, `combine_range`, `range_intersection`, `prune_expression`.
- **Dependencies:** constant handling across scalar/vector and 16/32/64-bit numeric types, half-float helpers.
- **Integration role:** Reduces min/max tree depth and operation count before lowering/backend.
- **Risks:** Vector mixed-component comparisons are tricky; pass includes mixed-case fallback via component-wise combination.
- **Study notes:** The recursive base-range propagation is the key algorithmic idea.

### `sources/graphics/mesa/src/compiler/glsl/opt_rebalance_tree.cpp`
- **Purpose:** Rebalances associative reduction trees (add/mul/min/max/bit/logical) for better scheduling.
- **Important symbols/config:** DSW-style `tree_to_vine`, `compression`, `vine_to_tree`; reduction detection via `is_reduction`.
- **Dependencies:** IR expression traversal and type updates post-rotation.
- **Integration role:** Structural optimization for backend codegen quality (latency/parallelism opportunities).
- **Risks:** Disabled for many unsafe/complex cases (matrices, mixed types, multiple constants, deref-array/record subtrees).
- **Study notes:** Distinct from algebraic simplification; this pass changes shape, not mathematical content.

### `sources/graphics/mesa/src/compiler/glsl/opt_tree_grafting.cpp`
- **Purpose:** Splices RHS expression trees into single-use temp dereferences (expression-level propagation beyond plain copy-prop).
- **Important symbols/config:** `ir_tree_grafting_visitor`, `try_tree_grafting`, `check_graft`; uses refcount criteria (assigned once, referenced twice, local).
- **Dependencies:** basic block walker (`call_for_basic_blocks`), dereference scanning, variable refcounts.
- **Integration role:** Reconstructs deeper expression trees after inlining/temporary splitting so later algebraic passes can optimize better.
- **Risks:** Must avoid crossing interfering writes/control-flow boundaries; skips loops/if bodies as separate BB contexts.
- **Study notes:** Good companion to copy propagation; more aggressive but still guarded by strict safety checks.

### `sources/graphics/mesa/src/compiler/glsl/propagate_invariance.cpp`
- **Purpose:** Propagates `invariant`/`precise` qualifiers backward through assignment RHS variable dependencies.
- **Important symbols/config:** `ir_invariance_propagation_visitor`, iterative fixed-point loop in `propagate_invariance`.
- **Dependencies:** assignment/dereference visitors and variable qualifier flags.
- **Integration role:** Preserves spec-required deterministic evaluation properties by constraining later optimization freedom.
- **Risks:** Over-propagation reduces optimization opportunities; under-propagation risks invariant/precise violations.
- **Study notes:** Small but semantically important pass; interacts with many “skip precise/invariant” checks in other optimizers.

### `sources/graphics/mesa/src/compiler/glsl/serialize.cpp`
- **Purpose:** Serializes/deserializes linked GLSL program metadata/state to/from blobs for program cache.
- **Important symbols/config:** `serialize_glsl_program`, `deserialize_glsl_program`; many structured writers/readers (`write_uniforms`, `write_xfb`, `write_program_resource_list`, `read_*` mirrors).
- **Dependencies:** blob IO helpers, GLSL type encode/decode, shader/program resource structures, range remap utilities, string maps.
- **Integration role:** Persistence boundary between compile/link results and runtime cache restore.
- **Risks:** Strict write/read ordering contract without explicit schema versioning in this file; pointer rebasing/index remap correctness is critical; blob overrun guard checked at end.
- **Study notes:** Treat as a binary ABI: any field/order change needs coordinated read/write updates and cache invalidation strategy.

### `sources/graphics/mesa/src/compiler/glsl/serialize.h`
- **Purpose:** C-compatible API surface for GLSL program serialization/deserialization.
- **Important symbols/config:** `serialize_glsl_program`, `deserialize_glsl_program`, forward declarations for blob/context/program.
- **Dependencies:** Used by C and C++ code via `extern "C"` guards.
- **Integration role:** Public header bridging compiler cache logic and program/linker users.
- **Risks:** API is minimal; behavioral compatibility relies on `serialize.cpp` format stability.
- **Study notes:** Keep this header stable; most evolution pressure belongs in implementation and cache-key/version policy.

