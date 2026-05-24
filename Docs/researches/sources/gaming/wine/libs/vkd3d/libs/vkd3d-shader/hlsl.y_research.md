# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y/chunk-8af2192fde45-00001-of-00002_research.md` |
| 2 | 262144-345607 | `Docs/researches/chunks/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y/chunk-8af2192fde45-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8af2192fde45-00001-of-00002`

## CHUNK Notes: [`sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y`](/home/sansha/Github/learn_archlinux/sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y)

### Purpose
This chunk is the semantic-heavy front half of a Bison HLSL parser: it defines parser-side data structures, type/compatibility checks, IR-construction helpers, intrinsic/method lowering, and parser interface metadata (`%code`, `%union`, `%token`, `%type`).  
It is not yet the grammar production rules (those likely appear in chunk 2).

### Important symbols / configuration
- Parser scaffolding:
  - `HLSL_YYLTYPE = vkd3d_shader_location`
  - `yyerror()`, `yylex(...)` interface
  - Bison config: `%locations`, `%define parse.error verbose`, `%define api.pure full`, `%expect 1`, `%lex-param`, `%parse-param`.
- Parse-time aggregate structs:
  - `parse_initializer`, `parse_variable_def`, `parse_function`, `parse_parameter`, `parse_attribute_list`, etc.
- Core semantic/type helpers:
  - `implicit_compatible_data_types()`, `explicit_compatible_data_types()`
  - `add_implicit_conversion()`, `add_cast()`, `add_explicit_conversion()`
  - numeric shape/base resolution: `expr_common_shape()`, `expr_common_base_type()`.
- LHS/assignment machinery:
  - `resolve_assignment_lhs()`, swizzle inversion (`invert_swizzle*()`), `add_assignment()`.
- Function call resolution:
  - overload matching via `find_function_call()`, `function_compare()`, conversion masks.
- Intrinsic lowering:
  - large `intrinsic_functions[]` table + handlers (`intrinsic_mul`, `intrinsic_tex*`, `intrinsic_interlocked`, etc.).
  - many intrinsics are lowered either directly to IR ops or via generated internal HLSL helper functions (`hlsl_compile_internal_function()`).
- Object methods:
  - texture/UAV/SO method dispatch (`texture_methods[]`, `uav_methods[]`, `so_methods[]`) with method-specific builders (`Load`, `Sample*`, `Gather*`, `GetDimensions`, `Store`, etc.).
- Token/type declarations:
  - very broad HLSL keyword/operator/token coverage (`KW_*`, `OP_*`, literal/token unions).

### Dependencies
- Internal compiler infrastructure from `hlsl.h`:
  - IR node/block APIs (`hlsl_block_add_*`, `hlsl_new_*`, `hlsl_ir_*` accessors),
  - type system (`hlsl_type_*`, `hlsl_get_*_type`),
  - diagnostics (`hlsl_error`, `hlsl_warning`, `hlsl_note`, `hlsl_fixme`),
  - containers/utilities (`list`, RB tree lookup for functions, string buffers).
- Bison/Flex integration (`yylex`, parser `%union`/`%token` machinery).

### Integration role
This code is the bridge between syntax and IR semantics:
- consumes lexer tokens and parse accumulators,
- validates HLSL rules/profile constraints,
- emits typed IR for expressions/statements/calls/resources,
- normalizes many built-ins and object methods into core IR operations,
- prepares data used by later lowering/optimization/codegen passes.

### Risks / notable gaps
- Numerous `hlsl_fixme()` paths indicate partial feature support (e.g., some attributes, tiled resource status outputs, structured buffer methods, some SM5.1 resource-array behavior).
- Intrinsics implemented through generated helper-source strings are harder to maintain and can diverge from native compiler edge behavior.
- Conversion/compatibility logic is complex and profile-sensitive; regression risk is high around matrix/vector/scalar corner cases and lvalue swizzle/index writes.
- Method-call argument handling is dense and error-prone; some branches rely on strict positional assumptions.
- This chunk ends before grammar productions, so parse-rule precedence/conflict behavior cannot be assessed yet.

### Study notes
1. Read in layers: parser structs → conversion rules → assignment/lvalue resolution → intrinsic dispatch → object method dispatch.
2. Track `hlsl_ctx` fields used here (`profile`, `compatibility_flags`, `cur_scope`, `cur_buffer`) to understand profile/scope-specific behavior.
3. Cross-check `intrinsic_functions[]`/`texture_methods[]` alphabetic dispatch assumptions with any additions to avoid silent lookup failures.
4. When reviewing bugs, start with `add_implicit_conversion()`, `resolve_assignment_lhs()`, and `find_function_call()`; most semantic mismatches funnel through these paths.

### Chunk 2: `chunk-8af2192fde45-00002-of-00002`

## `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.y` (chunk `8af2192fde45-00002-of-00002`)

### Purpose
- This chunk defines a large middle/later portion of the HLSL grammar (Bison/Yacc style) and semantic actions.
- It parses high-level HLSL constructs (techniques/passes/effect groups, buffers, structs, functions, declarations, statements, expressions) and lowers them into internal IR blocks/nodes while performing validation and diagnostics.

### Important symbols and configuration
- Grammar nonterminals and typed values: `%type <...>` for blocks, types, parameters, attributes, semantics, state blocks, etc.
- Lifetime management hooks:
  - `%destructor` entries (`destroy_block`, `cleanup_parse_initializer`, `cleanup_parse_attribute_list`, etc.) are critical for parse-error cleanup.
- Top-level orchestration:
  - `hlsl_prog`, `func_declaration`, `buffer_declaration`, `global_technique`, `effect_group`.
- Scope/control flags:
  - `scope_start`, `loop_scope_start`, `switch_scope_start`, `annotations_scope_start`.
  - `ctx->in_state_block`, `ctx->cur_scope`, `ctx->cur_function`, `ctx->cur_buffer`.
- Semantic metadata parsing:
  - `colon_attributes` merges `semantic`, `register_reservation`, `packoffset_reservation`.
- Rich type grammar:
  - `type_no_void` covers vectors/matrices, textures/UAV/ROV, stream output, patch types, resource/view/state object types, typedef references, `ConstantBuffer<T>`.
- Statement/expression lowering:
  - `selection_statement`, `loop_statement`, `switch_statement`, `jump_statement`.
  - Full operator-precedence chain through `assignment_expr` and `expr`.

### Dependencies (visible from actions)
- IR/build helpers: `hlsl_block_add_*`, `hlsl_new_*`, `make_empty_block`, `make_block`, `node_from_block`, `add_assignment`, `add_call`, `add_method_call`, `add_switch`, `create_loop`, `add_return`.
- Type/symbol helpers: `hlsl_get_type`, `hlsl_new_struct_type`, `hlsl_new_array_type`, `hlsl_type_clone`, `hlsl_types_are_equal`, `declare_var`, `add_typedef`.
- Diagnostics: `hlsl_error`, `hlsl_warning`, `hlsl_note`, `hlsl_fixme`.
- Memory/list infra: `hlsl_alloc`, `hlsl_realloc`, `vkd3d_free`, `vkd3d_array_reserve`, list operations.
- Static evaluation utilities: `evaluate_static_expression_as_uint`, reservation/packoffset parsers.

### Integration role
- This parser chunk is the bridge between tokenized HLSL syntax and internal shader IR:
  - Ensures semantic/legal checks (profile/version gates, modifier legality, scope legality, duplicate detection).
  - Produces normalized IR for later compilation/lowering stages.
  - Handles effect-framework constructs (`technique*`, `pass`, `state_block`) alongside shader-language constructs.

### Risks / edge cases
- Manual memory ownership is dense; many paths depend on correct cleanup on `YYABORT`.
- Scope juggling is complex (notably repeated function declarations with parameter renaming/shuffling); easy place for subtle symbol-resolution bugs.
- Several intentionally incomplete paths (`FIXME`) indicate partial feature coverage (e.g., reservation shader target handling, some reinterpretation/min-precision behavior).
- Static-expression requirements (array sizes, switch cases, register indices) can fail late in actions and must preserve parser state correctly.
- Attribute interactions (`branch` vs `flatten`) and profile gating are correctness-sensitive.

### Study notes
- Focus first on these high-impact productions: `func_prototype_no_attrs`, `type_no_void`, `state_block`, `selection_statement`, `loop_statement`, `assignment_expr`.
- Map each action helper to its implementation to understand IR invariants (especially block/value ownership and casting rules).
- Track all `ctx` field mutations (`cur_scope`, `cur_function`, `cur_buffer`, `in_state_block`) to verify push/pop symmetry and error-path safety.
- Use this chunk together with earlier grammar/token declarations for full operator and declaration context.
