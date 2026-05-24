# Research: sources/graphics/mesa/src/compiler/nir/nir_blend_equation_advanced_helper.h

Source group: `group-020857-9fa5eb666dff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/nir/nir_algebraic.py`
- **Purpose:** Build-time generator for NIR algebraic optimization passes and pattern tests from Python tuple DSL transforms.
- **Important symbols/config:** `TestStatus`, `ForceFpCtrl`, `conv_opcode_types`, `VarSet`, `Value`/`Constant`/`Variable`/`Expression`, `BitSizeValidator` (union-find style bit-size inference), `SearchAndReplace`, `TreeAutomaton`, `AlgebraicPass`, global `condition_list`, `nir_search_max_comm_ops`.
- **Dependencies:** `nir_opcodes` metadata (`opcodes`, `type_sizes`), `mako` templates, regex parsing, Python AST literal parsing.
- **Integration role:** Emits C tables/functions consumed by `nir_search`/`nir_opt_algebraic`; also emits unit-test code for pattern validation.
- **Risks:** Heavy `assert` use means malformed transforms fail generation hard; template/schema must stay in sync with C structs/opcode metadata; commutative-expression explosion guard can reject transforms; global mutable state (`condition_list`) can create ordering sensitivity.
- **Study notes:** Follow pipeline `transform tuple -> Value tree -> bit-size validation -> automaton -> rendered C`; bit-size specialization rules are central and non-trivial.

## `sources/graphics/mesa/src/compiler/nir/nir_blend_equation_advanced_helper.h`
- **Purpose:** Inline NIR-builder implementations for advanced blend equations (multiply/screen/overlay/etc.).
- **Important symbols/config:** `imm3()` and `blend_*` functions; branch logic uses `nir_bcsel` and threshold constants (`0.5`, `0.25`, `1.0`).
- **Dependencies:** `nir.h`, `nir_builder.h`.
- **Integration role:** Shared helper used by blend-lowering code paths to generate shader IR for advanced blend modes.
- **Risks:** Assumes vector-float semantics (`vec3` style usage); divide-heavy modes (`colordodge`, `colorburn`) rely on conditional guards for edge cases.
- **Study notes:** Compare each function body to the equation comment; useful reference for correctness audits.

## `sources/graphics/mesa/src/compiler/nir/nir_builder.c`
- **Purpose:** Core implementation of NIR builder runtime helpers (ALU emit, texture emit, control-flow insertion, conversions, utility generators).
- **Important symbols/config:** `nir_builder_init_simple_shader`, `nir_builder_alu_instr_finish_and_insert`, `nir_build_tex_struct`, `nir_builder_instr_insert`, `nir_push_if/loop`, `nir_type_convert`, `nir_gen_rect_vertices`, `nir_call_serialized`, `nir_build_frag_coord`.
- **Dependencies:** NIR core, GLSL type helpers, serialization support, compiler options flags.
- **Integration role:** Backbone used by most NIR passes and helper headers; turns helper calls into validated IR instructions.
- **Risks:** Cursor misuse can misplace instructions; many invariants enforced by asserts; defaulting unsized ALU bit-size to 32 can mask caller intent.
- **Study notes:** Start with ALU finish path and texture builder path; they encode most inference/validation behavior.

## `sources/graphics/mesa/src/compiler/nir/nir_builder.h`
- **Purpose:** Main public builder API (inline convenience wrappers + declarations for C implementations).
- **Important symbols/config:** `nir_builder` struct, pass iteration helpers, immediate constructors, vector/bit helpers, deref/load/store helpers, control-flow helpers, texture macros, conversion and arithmetic convenience APIs.
- **Dependencies:** `nir_control_flow.h`, util headers, generated `nir_builder_opcodes.h`.
- **Integration role:** Primary ergonomic layer for constructing/modifying NIR across frontends and optimization/lowering passes.
- **Risks:** Large inline surface means subtle option-dependent behavior (`no_integers`, `lower_bitops`, etc.); many helpers rely on strict component/bit-size assumptions.
- **Study notes:** Group APIs by domain (ALU, vectors, derefs, CF, texture) before deep reading.

## `sources/graphics/mesa/src/compiler/nir/nir_builder_opcodes_h.py`
- **Purpose:** Code generator for `nir_builder_opcodes.h` wrappers/macros over ALU ops and intrinsics.
- **Important symbols/config:** Mako `template`, helper template funcs (`intrinsic_decl_list`, `get_intrinsic_bitsize`), `build_prefixed_intrinsics`.
- **Dependencies:** `nir_opcodes`, `nir_intrinsics`, `mako`.
- **Integration role:** Keeps builder wrapper layer synchronized with opcode/intrinsic metadata automatically.
- **Risks:** Generator assumptions about intrinsic metadata fields must match upstream definitions; macro behavior differs for C vs C++ initializer syntax.
- **Study notes:** Regenerate header and inspect emitted special cases (`indices`, defaults, build-prefixed aliases).

## `sources/graphics/mesa/src/compiler/nir/nir_builtin_builder.c`
- **Purpose:** Higher-level builtin math/vector/texture-query implementations using low-level builder ops.
- **Important symbols/config:** `nir_cross3/4`, `nir_nextafter`, `nir_normalize`, `nir_smoothstep`, trigonometric approximations (`build_asin`, `nir_atan`, `nir_atan2`), `nir_build_texture_query`, `nir_get_texture_size/lod`.
- **Dependencies:** `math.h`, `nir_builder.h`, `nir_builtin_builder.h`.
- **Integration role:** Provides reusable IR implementations where hardware/native ops may be absent or need standardized behavior.
- **Risks:** Approximation accuracy/precision tradeoffs (notably fp16 path and polynomial approximations); nuanced NaN/Inf/denorm handling paths are easy to regress.
- **Study notes:** Comments are mathematically rich; validate against spec corner cases before modifying.

## `sources/graphics/mesa/src/compiler/nir/nir_builtin_builder.h`
- **Purpose:** Declarations plus inline builtin helpers layered on `nir_builder`.
- **Important symbols/config:** declarations matching `.c`, plus inline helpers such as `nir_fisnan`, `nir_nan_check2`, `nir_copysign`, `nir_select`, `nir_clz_u`, `nir_ctz_u`, etc.
- **Dependencies:** `util/u_math.h`, `nir_builder.h`.
- **Integration role:** Lightweight utility toolkit used throughout lowering and optimization code.
- **Risks:** Backend-option branches can change semantics (e.g., integerless `nir_copysign` not signed-zero exact).
- **Study notes:** Good entry point for idiomatic NIR math helper patterns.

## `sources/graphics/mesa/src/compiler/nir/nir_clip_cull_distance_io_utils.c`
- **Purpose:** Clip/cull distance IO transformations: merge vars, lower float arrays to packed `vec4` arrays, gather declared sizes.
- **Important symbols/config:** `lower_distance_state`, `replace_var_declaration`, `lower_distance_deref`, `replace_with_derefs_to_vec4`, `nir_lower_clip_cull_distance_to_vec4s`, `nir_merge_clip_cull_distance_vars`, `nir_gather_clip_cull_distance_sizes_from_vars`.
- **Dependencies:** NIR variable/deref APIs, builder helpers, shader stage/location semantics.
- **Integration role:** Stage-specific IO canonicalization before/around backend lowering.
- **Risks:** Complex stage/mode conditionals; indirect index lowering introduces control flow; relies on assumptions about prior lowering order (e.g., copy deref lowered).
- **Study notes:** Track transformation in two phases: declaration rewrite, then deref rewrite with offset/swizzle math.

## `sources/graphics/mesa/src/compiler/nir/nir_clone.c`
- **Purpose:** Deep/shallow cloning machinery for shaders, functions, impls, CF trees, and instructions with pointer remapping.
- **Important symbols/config:** `clone_state`, remap helpers, `clone_*` per IR node type, phi deferred fixup list (`phi_srcs`), `nir_shader_clone`, `nir_shader_replace`, `nir_function_impl_clone_remap_globals`.
- **Dependencies:** hash tables, list utils, NIR CFG/IR types, transform feedback/printf metadata cloning.
- **Integration role:** Enables duplication for optimization flows (e.g., unrolling-style partial clones), testing, and serialization workflows.
- **Risks:** Incorrect remap-table setup can alias original objects; phi fixup is order-sensitive; some jump types are intentionally unsupported in generic jump clone path.
- **Study notes:** Understand remap policy (`global_clone`, `allow_remap_fallback`) before reusing clone helpers in new passes.

## `sources/graphics/mesa/src/compiler/nir/nir_constant_expressions.h`
- **Purpose:** Public interface for constant opcode evaluation.
- **Important symbols/config:** `nir_eval_const_opcode(...)` and optional `poison` mask for UB-tainted channels.
- **Dependencies:** `nir_defines.h`, `nir_opcodes.h`.
- **Integration role:** Shared primitive for constant folding/compile-time evaluation logic.
- **Risks:** Callers must pass correct `num_components`, `bit_size`, and float-control mode; `poison` handling is easy to ignore incorrectly.
- **Study notes:** Pair with implementation file to understand exact UB and float-control semantics.

