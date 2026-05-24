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
