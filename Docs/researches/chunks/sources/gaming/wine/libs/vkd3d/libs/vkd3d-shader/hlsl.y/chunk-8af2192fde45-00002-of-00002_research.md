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
