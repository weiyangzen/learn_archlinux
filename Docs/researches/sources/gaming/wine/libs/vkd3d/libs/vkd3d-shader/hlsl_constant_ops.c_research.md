# Research: sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_constant_ops.c

Source group: `group-020268-ea577d221044`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work item `group-020268-ea577d221044`

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl.l`
- Purpose: Flex lexer for HLSL source, producing parser tokens for keywords/operators/literals/identifiers, plus minimal handling of `#line` and `#pragma pack_matrix(...)`.
- Important symbols/configuration: `%option reentrant`, `bison-bridge`, `bison-locations`; lexer states `pp`, `pp_line`, `pp_pragma`, `pp_ignore`; `YY_USER_ACTION` calls `update_location()`; identifier classification returns `VAR_IDENTIFIER` / `TYPE_IDENTIFIER` / `NEW_IDENTIFIER`; HLSL 5.1 special case for `ConstantBuffer`.
- Dependencies: `hlsl.h`, `hlsl.tab.h`, parser token enums, symbol-table lookups (`hlsl_get_var`, `hlsl_get_function`, `hlsl_get_type`), numeric parsing helpers (`vkd3d_parse_float`, `vkd3d_parse_integer`).
- Integration role: Front-end tokenization stage before grammar parse (`hlsl_yyparse`), with context-aware name resolution and line/column tracking feeding diagnostics.
- Risks: Preprocessor support is intentionally narrow (many directives become `FIXME`); reserved-keyword and keyword matching are strict/case-sensitive except explicit patterns; escape handling is byte-oriented and may not cover broader encoding edge cases.
- Study notes: `apply_escape_sequences()` and identifier resolution are the key semantic parts; everything else is mostly token mapping and state-machine plumbing.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/hlsl_constant_ops.c`
- Purpose: Constant folding and algebraic simplification for HLSL IR expressions (unary/binary/ternary), plus swizzle folding.
- Important symbols/configuration: Main entry points are `hlsl_fold_constant_exprs()`, `hlsl_fold_constant_identities()`, `hlsl_fold_binary_exprs()`, `hlsl_fold_constant_swizzles()`; many `fold_*` helpers implement per-op semantics and type rules.
- Dependencies: `hlsl.h` IR/type system (`hlsl_ir_*`, `hlsl_type`, `hlsl_block_add_*`), math libc (`fabsf`, `sqrtf`, `fma`, etc.), bit helpers (`vkd3d_log2i`, `vkd3d_popcount`, `vkd3d_ctz`), shader-profile diagnostics via `hlsl_warning()`/`hlsl_error()`.
- Integration role: Mid-end optimizer pass that replaces expression nodes with constants or simpler equivalent trees, reducing runtime instruction cost and canonicalizing IR.
- Risks: Some folds are partial (`FIXME` paths return false); behavior intentionally differs from hardware in places (documented `round()` tie handling); profile-gated NaN/Inf diagnostics mean semantic output can vary by shader model.
- Study notes: The rewrite legality gates (`is_op_associative`, `is_op_commutative`, `is_op_left_distributive`) are critical to avoid invalid transformations; division/modulo and float-domain checks are correctness hotspots.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/msl.c`
- Purpose: VSIR-to-MSL code generator backend, emitting full Metal shader source (types, resources, function body, entrypoint wrapper).
- Important symbols/configuration: Core state in `struct msl_generator`; descriptor/resource mapping via `msl_get_binding*()` and `msl_get_resource_type_info()`; instruction dispatcher `msl_handle_instruction()`; top-level pipeline `msl_compile()` -> transform/allocate temps -> generate.
- Dependencies: Internal shader infrastructure (`vkd3d_shader_private.h`, VSIR opcodes/instructions/signatures), descriptor/interface metadata (`vkd3d_shader_interface_info`), string buffer cache utilities, diagnostic reporting.
- Integration role: Target backend after VSIR normalization (`VSIR_NORMALISED_SM6` asserted), producing final shader text for Metal environments.
- Risks: File explicitly marks backend as unsupported/experimental; many unsupported constructs error out (descriptor indexing, some resource types/ops, denormal controls, various modifiers); hardcoded limits and assumptions (`MAX_IO_REG_COUNT`, descriptor argument buffer at `[[buffer(0)]]`).
- Study notes: Resource/sampler/UAV path (`msl_ld`, `msl_sample`, `msl_store_uav_typed`) and signature-to-MSL attribute translation are the highest-value areas for extending coverage.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/preproc.h`
- Purpose: Shared data model and API declarations for the HLSL preprocessor subsystem.
- Important symbols/configuration: Context/state structs (`preproc_ctx`, `preproc_file`, `preproc_expansion`, `preproc_macro`, `preproc_if_state`, `preproc_func_state`), macro tree (`rb_tree macros`), include/expansion stacks, directive and lookahead flags.
- Dependencies: `vkd3d_shader_private.h`, Wine `rbtree`, lexer/parser-generated code expectations (`scanner`, location tracking, YYSTYPE plumbing via `.l/.y`).
- Integration role: Contract layer connecting preprocessor lexer (`preproc.l`) and parser (`preproc.y`) with shared mutable state.
- Risks: Complexity concentrated in stacked states (files + expansions + nested macro parsing), so lifecycle consistency is crucial.
- Study notes: `text_func` vs `directive_func` dual parsing paths explain how macro-invocation parsing works simultaneously in normal text and directive expressions.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/preproc.l`
- Purpose: Flex lexer plus custom `yylex()` orchestration for preprocessor tokenization, macro expansion, include/expansion stack switching, and output text reconstruction.
- Important symbols/configuration: Lexer states (`INITIAL`, `C_COMMENT`, `CXX_COMMENT`, `ERROR`, `INCLUDE`, `LINE`); token classes for directives/operators/text; expansion helpers (`preproc_push_expansion`, `find_arg_expansion`, `preproc_stringify`); function-macro state machine (`STATE_NONE/IDENTIFIER/ARGS`).
- Dependencies: `preproc.tab.h` tokens, `preproc_ctx` APIs from `preproc.h`, scanner buffer APIs (`yy_scan_bytes`, `yy_switch_to_buffer`, `yy_delete_buffer`), macro table calls (`preproc_find_macro`).
- Integration role: Performs most practical preprocessor behavior (expansion, stringify/concat handling, `__FILE__`/`__LINE__`, include file stack transitions), while parser handles directive grammar/evaluation.
- Risks: Behavior is intentionally pragmatic rather than full C-preprocessor fidelity; heavy state coupling can make edge-case bugs subtle (unterminated invocations, nested expansions, directive-context differences).
- Study notes: `yylex()` wrapper is the central control loop; reading it with `current_directive`, `lookahead_token`, and func-state transitions in mind is key.

### FILE: `sources/gaming/wine/libs/vkd3d/libs/vkd3d-shader/preproc.y`
- Purpose: Bison grammar for preprocessor directives, macro definitions, include/error/line directives, conditional stack updates, and `#if` expression evaluation.
- Important symbols/configuration: Directive rules (`#define`, function-like macros, `#if/#elif/#else/#endif`, `#include`, `#undef`); expression grammar from unary to ternary with `defined`; macro storage functions (`preproc_add_macro`, `preproc_find_macro`, `preproc_free_macro`).
- Dependencies: `preproc.h` context/types, shader utility helpers (`vkd3d_parse_integer`, message reporting), RB-tree macro storage, include callbacks (`pfn_open_include` / `pfn_close_include`).
- Integration role: Semantic layer that updates preprocessor state based on lexer tokens; drives diagnostics and file include management; used by `preproc_lexer_parse()`.
- Risks: Some directives are stubbed (`#line` only `FIXME`); expression evaluation is integer-based and may differ from full C corner cases; include open/close callback correctness is externally dependent.
- Study notes: Conditional execution relies on `preproc_push_if()` + `preproc_was_writing()` to gate output; macro redefinition path deliberately warns then replaces existing entries.

