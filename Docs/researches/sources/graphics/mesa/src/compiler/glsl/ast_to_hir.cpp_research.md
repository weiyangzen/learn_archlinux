# Research: sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp/chunk-57a903c536f7-00001-of-00002_research.md` |
| 2 | 262144-379911 | `Docs/researches/chunks/sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp/chunk-57a903c536f7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-57a903c536f7-00001-of-00002`

## `sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp` (chunk `0-262144`, partial)

### Purpose
Core front-end lowering pass from GLSL AST to Mesa GLSL HIR (`ir_*`) with semantic validation. This chunk covers:
- Top-level AST->HIR driver and post-pass checks.
- Expression/type-checking and implicit conversion logic.
- Assignment/lvalue validation and side-effect-safe lowering.
- Declaration/type/layout/storage qualifier validation.
- Function prototype/definition construction and symbol-table integration.

### Important symbols and configuration
- Entry point: `_mesa_ast_to_hir(ir_exec_list*, _mesa_glsl_parse_state*)`.
- State-heavy control object: `_mesa_glsl_parse_state` (language version, stage, enabled extensions, limits, symbol table, feature gates).
- Core helpers:
- Type conversion/checking: `get_implicit_conversion_operation`, `apply_implicit_conversion`, `arithmetic_result_type`, `bit_logic_result_type`, `modulus_result_type`, `relational_result_type`, `shift_result_type`.
- Assignment pipeline: `validate_assignment`, `do_assignment`, `mark_whole_array_access`, `find_innermost_array_index`.
- Expression lowering: `ast_expression::do_hir` (large operator switch, short-circuit codegen for `&&`/`||`, ternary lowering to `ir_if` + temp).
- Qualifier/layout enforcement: `apply_type_qualifier_to_variable`, `apply_layout_qualifier_to_variable`, `apply_explicit_location`, `apply_explicit_binding`, interpolation/image/bindless/xfb/stream validators.
- Declarations/functions: `ast_declarator_list::hir`, `process_initializer`, `ast_parameter_declarator::hir`, `ast_function::hir`, `ast_function_definition::hir`.
- Safety visitor: `read_from_write_only_variable_visitor`.

### Dependencies
- Internal compiler IR/types/symbol APIs: `ir.h`, `ir_builder.h`, `glsl_symbol_table.h`, `compiler/glsl_types.h`, `ast.h`.
- Parser glue/error reporting: `glsl_parser_extras.h`, `_mesa_glsl_error/_warning`.
- Builtin/linking integration: `builtin_functions.h`, `linker_util.h`.
- GL limits/constants/extensions from context/state (`consts_exts.h`, `shaderobj.h`).

### Integration role
- This file is the semantic gate between parse tree and optimizer/linker-visible IR.
- It normalizes declarations (including ordering), tracks shader-stage usage flags, and encodes spec/extension rules into variable metadata.
- Many later phases rely on flags set here (`used`, `assigned`, interpolation mode, explicit location/binding, invariant/precise, framebuffer fetch/image memory qualifiers, per-vertex/per-primitive sizing).

### Risks and sharp edges
- Very high rule density across GLSL versions + extension combos; regressions are easy when touching qualifier/type logic.
- Significant mutation of parse state and variable metadata during lowering; ordering effects matter.
- Some diagnostics intentionally downgraded to warnings (portability behavior), which can hide cross-driver issues.
- `ignore_write_to_readonly_var` can silently omit writes (non-obvious behavior path).
- Array sizing/redeclaration and whole-array access tracking are subtle and can produce late/indirect failures.
- This is a partial chunk; function-end semantics (e.g., jump statement handling completion) are not fully visible yet.

### Study notes
- Read in this order for comprehension:
1. `_mesa_ast_to_hir` lifecycle and post-passes.
2. `apply_implicit_conversion` + `*_result_type` helpers.
3. `do_assignment`/`validate_assignment`.
4. `ast_expression::do_hir` operator-by-operator lowering.
5. Qualifier/layout application functions.
6. Declaration and function handling paths.
- Keep the GLSL spec comments close; many checks directly encode quoted spec language and extension behavior.

### Chunk 2: `chunk-57a903c536f7-00002-of-00002`

## Chunk Notes: `sources/graphics/mesa/src/compiler/glsl/ast_to_hir.cpp` (bytes 262144–379911)

### Purpose
This chunk is a major part of GLSL AST→HIR lowering focused on:
- Control-flow statements (`return`, `discard`, `demote`, `if`, `switch`, loops).
- Struct/interface-block member processing and qualifier validation.
- Stage/layout declarations (TCS/GS/mesh/compute input-output layouts).
- Post-parse semantic checks (conflicting fragment outputs, subroutine rules, unused per-vertex block cleanup).

### Important Symbols / Logic
- `ast_jump_statement::hir` path:
- Validates return type exactness vs implicit-conversion rules (`has_420pack()`).
- Enforces void-return restriction (`return;` only for void functions).
- Validates `discard`/`break`/`continue` legality by stage/nesting.
- Implements `continue` inside `switch` via `continue_inside` temp + forced `break`.

- `ast_selection_statement::hir`:
- Requires scalar boolean `if` condition.
- Pushes/pops symbol scopes for `then`/`else`.

- Switch lowering (`ast_switch_statement::*`, `ast_case_*`):
- Caches test expression in `switch_test_tmp`.
- Tracks case fallthrough with `switch_is_fallthru_tmp`.
- Tracks `default` execution with `run_default_tmp`.
- Detects duplicate case labels via hash table (`labels_ht`, `case_label`).
- Handles int/uint comparison compatibility with gated implicit conversion.
- Reorders effective default handling so later case labels can suppress default.

- Loop lowering (`ast_iteration_statement::*`):
- Inserts `if (!cond) break;` guard for while/for.
- Uses `continue_instructions` for rest-expression/do-while condition.
- Maintains `loop_nesting_ast` and switch/loop innermost disambiguation.

- Precision/type handling:
- `is_valid_default_precision_type` limits default precision statements to scalar `int/float` and opaque-like types.
- `ast_type_specifier::hir` validates precision statement legality and ES scoping behavior.

- Struct/interface processing:
- `ast_process_struct_or_iface_block_members` is central: builds `glsl_struct_field[]`, validates qualifiers/types/layout, computes locations/offsets/align/xfb metadata, propagates memory/image/precision/matrix-layout attributes.
- `ast_struct_specifier::hir` creates struct type, handles redeclaration compatibility warning path.

- Interface blocks (`ast_interface_block::hir`):
- Enforces global-scope declaration.
- Validates allowed qualifiers by block kind/stage.
- Handles built-in block redeclarations (`gl_PerVertex`, mesh EXT blocks), ordering constraints, and subset rules.
- Supports instance vs non-instance block declarations.
- Handles unsized-array legality (SSBO last-member rule, stage exceptions).
- Handles pixel local storage constraints (single input/output block, size cap).

- Layout statements:
- `ast_tcs_output_layout::hir`, `ast_ms_output_layout::hir`, `ast_gs_input_layout::hir`, `ast_cs_ms_input_layout::hir` reconcile previously declared unsized arrays with layout constants and enforce hardware/spec limits.
- Compute/task/mesh local-size path defines `gl_WorkGroupSize` constant once fixed sizes are accepted.

- Semantic passes:
- `detect_conflicting_assignments` checks forbidden simultaneous FS outputs (`gl_FragColor`/`gl_FragData`/dual-source/user outputs).
- `verify_subroutine_associated_funcs` enforces unique function definition count for subroutine-associated names.
- `remove_per_vertex_blocks` strips unused implicit `gl_PerVertex` variables.

### Configuration / Feature Gates Seen
- Language/extension gates: `has_420pack`, `has_implicit_conversions`, `has_implicit_int_to_uint_conversion`, `has_bindless`, `has_enhanced_layouts`, `has_shader_io_blocks`, `has_image_load_formatted`, `EXT_shader_image_load_formatted_warn`, `EXT_blend_func_extended_enable`.
- Shader-stage gates across fragment/geometry/tessellation/compute/task/mesh.
- ES vs desktop behavior: precision semantics, arrays-of-arrays block restriction, unsized-array strictness.

### Dependencies
- IR and AST types: `ir_*`, `ast_*`, `ir_factory`, `ir_exec_list`.
- Type/query/layout helpers: `glsl_type_*`, `glsl_get_*`, `validate_*`, `process_qualifier_constant`, `apply_implicit_conversion`.
- Symbol and parse state infrastructure: `_mesa_glsl_parse_state`, symbol table operations, stage caps/consts.
- Utility infra: Mesa hash table for case-label dedupe.

### Integration Role
This chunk is a semantic correctness core in the GLSL front-end: it converts parsed syntax into executable IR while enforcing spec and extension rules early, so later optimization/linking passes can assume normalized control flow, validated interface layouts, and stage-consistent IO contracts.

### Risks / Fragile Areas
- Switch lowering complexity (`fallthru`, `run_default`, `continue_inside`) is easy to regress in nested loop+switch scenarios.
- Layout math (`offset`, `align`, std140/std430, xfb offsets) is error-prone and highly spec-sensitive.
- Redeclaration paths for built-in interface blocks are intricate; ordering/subset bugs can silently break compatibility.
- Numerous extension/stage conditionals increase chance of behavior drift across profiles.
- Some comments mark unresolved spec clarity (`FINISHME` around image/atomic nuances).

### Study Notes
- For behavior tracing, follow state mutations on `state->switch_state`, `state->loop_nesting_ast`, and `state->symbols`.
- For layout/debug issues, start at `ast_process_struct_or_iface_block_members` and inspect computed `glsl_struct_field` values.
- For compute/task/mesh dispatch mismatches, inspect `ast_cs_ms_input_layout::hir` and where `gl_WorkGroupSize` is materialized.
- For fragment output conflicts/link errors, inspect `detect_conflicting_assignments` conditions and variable `data.assigned` provenance.
