# Research: sources/graphics/mesa/src/compiler/glsl/CrossPlatformSettings_piece_all.glsl

Source group: `group-020838-caffb3b0d318`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/compiler/glsl/CrossPlatformSettings_piece_all.glsl`
- **Purpose:** GLSL macro shim that maps HLSL/Metal-style naming and OGRE shader helper conventions to GLSL types/functions.
- **Important symbols/config:** `float2/3/4`, `int2/3/4`, `ushort*`, `rshort` vs `wshort*`, `mul`, `saturate`, `lerp`, `OGRE_Sample*`, `OGRE_Load*`, `OGRE_Gather*`, `NO_INTERPOLATION_PREFIX flat`.
- **Dependencies:** GLSL built-ins (`texture*`, `texelFetch`, `dFdx/dFdy`, `bitfieldReverse`, `clamp`, `mix`).
- **Integration role:** Included as a compatibility prelude so one shader code style can target multiple backends.
- **Risks:** Macro namespace collisions; semantic drift across APIs (notably short/int behavior and sampler argument handling macros that become no-ops in GLSL).
- **Study notes:** Track all `OGRE_*` wrappers and verify they preserve coordinate/layout expectations for 2D/array/cube/MS paths.

### FILE: `sources/graphics/mesa/src/compiler/glsl/README`
- **Purpose:** Architecture overview of Mesa GLSL compiler pipeline and design rationale.
- **Important symbols/config:** Stages: preprocessor (`glcpp`) → parser/AST → AST-to-HIR → optimization passes (`ir_*`) → linking (`linker.cpp`) → codegen (`ir_to_mesa.cpp`).
- **Dependencies:** Parser/lexer sources, IR classes, optimizer passes, linker/backend components.
- **Integration role:** Primary onboarding doc explaining where correctness checks and lowering belong.
- **Risks:** Some content reflects historical backend assumptions; treat as conceptual map, not strict current behavior contract.
- **Study notes:** FAQ sections on HIR/LIR, SSA tradeoffs, and talloc lifecycle are key for understanding pass interactions and memory ownership.

### FILE: `sources/graphics/mesa/src/compiler/glsl/TODO`
- **Purpose:** Captures unresolved compiler front-end/IR quality issues.
- **Important items:** Missing return-path detection in non-void functions; constant initializer codegen elimination gaps; source-location tracking loss yielding `0:0` errors.
- **Dependencies:** Control-flow analysis, constant handling in AST/HIR lowering, location propagation across IR/linking.
- **Integration role:** Lightweight technical-debt ledger for semantic diagnostics and compile quality.
- **Risks:** Current known gaps can reduce error quality and may allow undefined behavior paths to pass late.
- **Study notes:** These TODOs align directly with parser→HIR validation and linker diagnostics workstreams.

### FILE: `sources/graphics/mesa/src/compiler/glsl/ast.h`
- **Purpose:** Core AST type system and parser-facing class declarations for GLSL front-end.
- **Important symbols/config:** `ast_node` base (location tracking + `hir()`); `ast_operators`; `ast_expression` hierarchy; `ast_type_qualifier` bitfield (96-bit mask); numerous statement/type/function/interface AST nodes; exported helpers like `_mesa_ast_array_index_to_hir`.
- **Dependencies:** `ir_list.h`, `glsl_parser_extras.h`, `glsl_types`, parse state, IR node types.
- **Integration role:** Contract between parser output and AST-to-HIR implementation files.
- **Risks:** Very high qualifier/state complexity; many extension/stage-specific flags increase merge/validation fragility.
- **Study notes:** Understand `set_location*` and `set_is_lhs()` semantics early; they drive diagnostics quality and uninitialized/lvalue checks later.

### FILE: `sources/graphics/mesa/src/compiler/glsl/ast_array_index.cpp`
- **Purpose:** Implements AST array/matrix/vector indexing validation and HIR dereference generation.
- **Important symbols/config:** `update_max_array_access`, `get_implicit_array_size`, `_mesa_ast_array_index_to_hir`.
- **Dependencies:** IR dereference classes, parse state feature/version flags, built-in array size checks.
- **Integration role:** Enforces GLSL/ESSL indexing rules before creating `ir_dereference_array`.
- **Risks:** Dense stage- and extension-gated branches (TCS/TES/MESH/SSBO/sampler/image cases) are regression-prone.
- **Study notes:** Key behavior split is constant index vs non-constant index; also tracks `max_array_access` for later sizing/link decisions.

### FILE: `sources/graphics/mesa/src/compiler/glsl/ast_expr.cpp`
- **Purpose:** Minimal expression utilities: operator-string mapping and binary-expression printing.
- **Important symbols/config:** `ast_expression::operator_string`, `ast_expression_bin` ctor/asserts, `ast_expression_bin::print`.
- **Dependencies:** `ast.h`, `assert`.
- **Integration role:** Debug/printing support and enum-to-token consistency for expression nodes.
- **Risks:** Operator table must stay aligned with `ast_operators` enum ordering; desync silently misreports/prints wrong operators.
- **Study notes:** Small file but foundational for readable diagnostics and AST dumps.

### FILE: `sources/graphics/mesa/src/compiler/glsl/ast_function.cpp`
- **Purpose:** Main function-call/constructor/method lowering engine from AST to HIR.
- **Important symbols/config:** `process_parameters`, `verify_parameter_modes`, `generate_call`, overload resolution (`match_function_by_name`, `match_subroutine_by_name`), conversion helpers (`convert_component`, `implicitly_convert_component`), constructor paths (`process_*_constructor`, inline emitters), method handling (`array.length()`).
- **Dependencies:** symbol table, IR classes, builtin function registry, parse-state version/extension toggles, shader-stage constraints.
- **Integration role:** Central semantic gate for call correctness, implicit conversions, built-in restrictions, and emitted call IR.
- **Risks:** Very large rule surface from multiple GLSL specs/extensions; subtle bugs can affect overload choice, lvalue rules, or emitted temporaries.
- **Study notes:** Read in phases: parameter collection → signature match → mode verification → conversion/fixups → call emission; constructor logic is effectively a separate subsystem.

### FILE: `sources/graphics/mesa/src/compiler/glsl/ast_type.cpp`
- **Purpose:** Type-qualifier printing, validation, merging, and global qualifier propagation.
- **Important symbols/config:** `has_*` qualifier predicates, `merge_qualifier`, `validate_in_qualifier`, `validate_out_qualifier`, `merge_into_*_qualifier`, `push_to_global`, `validate_flags`, `process_qualifier_constant`.
- **Dependencies:** parse state stage/extension capabilities, `util/string_buffer`, AST layout-expression evaluation.
- **Integration role:** Enforces stage-legal qualifiers/layouts and transfers validated defaults into parser global state.
- **Risks:** Bitmask-based logic plus many extension exceptions can create hard-to-debug conflicts; merge order matters.
- **Study notes:** This file explains most qualifier-related compiler errors; follow the masks and stage switch blocks first.

### FILE: `sources/graphics/mesa/src/compiler/glsl/astc_decoder.glsl`
- **Purpose:** Compute-shader ASTC block decoder (LDR/HDR paths) with Vulkan and non-Vulkan resource/binding variants.
- **Important symbols/config:** `BlockMode`, `decode_block_mode`, `decode_weights`, endpoint decode family (`decode_endpoint_*`), `decode_fp16`, `decode_error`/`CHECK_DECODE_ERROR`, `DECODE_8BIT`, `MODE_*`.
- **Dependencies:** GLSL ES 3.20 compute features, image/texture buffer lookups, multiple LUT resources, Vulkan push constants/spec constants/extensions.
- **Integration role:** GPU-side ASTC decompression pipeline: fetch payload → parse mode/partitions/weights/endpoints → interpolate → store decoded texels.
- **Risks:** Bit-level format decoding is complex and branch-heavy; easy to introduce off-by-bit errors or invalid-mode handling bugs. Portability depends on extension availability and binding layout correctness.
- **Study notes:** Best reading path is `main()` control flow, then helpers in decode order: bit extractors → block mode → weights → CEM/endpoint decode → final encoding/store.

