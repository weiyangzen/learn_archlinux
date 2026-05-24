# Research: sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_samplers_as_deref.c

Source group: `group-020843-dfd6de9d13af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_packed_varyings.c`
- **Purpose:** NIR lowering pass that rewrites shader IO varyings into packed vectors (`vec/ivec`) for drivers/backends that cannot natively consume packed varyings.
- **Important symbols/configuration:** `lower_packed_varyings_state`, `lower_packed_varying_needs_lowering`, `lower_varying` (recursive core), `lower_arraylike`, `bitwise_assign_pack/unpack`, `create_or_update_packed_varying`, `gl_nir_lower_packed_varyings`.
- **Key behavior:** Handles arrays/structs/matrices, geometry input arrays, split-across-slot “double parking”, and 64-bit handling via `nir_pack_64_2x32` / `nir_unpack_64_2x32`.
- **Type/interp rules:** Flat/integer/double varyings are packed with integer base storage; conversions are bitwise (`nir_mov`/pack/unpack) rather than semantic numeric conversion.
- **Insertion points:** Output packing is injected before returns/end-of-main or before `emit_vertex` in GS; input unpacking is injected at function start.
- **Dependencies:** NIR builder/deref APIs, GLSL type helpers, linker/program metadata (`gl_nir_linker.h`, `mtypes.h`), varying slot constants and component tables.
- **Integration role:** Bridge pass between linker-assigned varying layout and backend consumption; also updates program resource exposure for SSO query API paths.
- **Risks:** High complexity around fine-location math, writemask offsets, and 64-bit split paths; correctness depends on `locations_used/components` consistency and many `assert`s.
- **Study notes:** Trace one variable through `lower_output_var`/`lower_packed_inputs` into `lower_varying`; focus on `fine_location` units (float components, not vec4 slots).

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_samplers.c`
- **Purpose:** Thin orchestration pass for sampler lowering.
- **Important symbols/configuration:** `gl_nir_lower_samplers`.
- **Key behavior:** First calls `gl_nir_lower_samplers_as_deref` (binding/deref normalization), then `nir_lower_samplers` (core NIR sampler lowering).
- **Dependencies:** `gl_nir.h`, NIR core.
- **Integration role:** Entry point ensuring Mesa-specific sampler binding setup runs before generic NIR lowering.
- **Risks:** Minimal local logic; correctness mostly depends on upstream/downstream passes.
- **Study notes:** Treat as pipeline glue; real semantics are in `gl_nir_lower_samplers_as_deref.c`.

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_samplers_as_deref.c`
- **Purpose:** Rewrites non-bindless sampler/image derefs to remove struct deref levels and normalize uniform variables/bindings.
- **Important symbols/configuration:** `lower_samplers_as_deref_state`, `remove_struct_derefs_prep`, `lower_deref`, `lower_sampler`, `lower_intrinsic`, `record_*_used`, `gl_nir_lower_samplers_as_deref`.
- **Key behavior:** Creates/looks up remapped vars named `lower@...`, skips struct links in deref chains, preserves array derefs, rewrites tex/image deref sources.
- **Binding resolution:** GLSL path maps via `shader_program->data->UniformStorage[location].opaque[stage].index`; hidden/internal/ARB-program-like paths rely on explicit binding already present.
- **Metadata updates:** Tracks `textures_used`, `samplers_used`, `images_used`, buffer/MSAA subsets in `shader_info` bitsets.
- **Post-pass cleanup:** `nir_remove_dead_derefs`; additionally assigns bindings for unused samplers to avoid backend index-0 clobbering.
- **Dependencies:** NIR deref/builder APIs, Mesa hash table utilities, shader program uniform storage metadata.
- **Integration role:** Normalizes resource access before later lowering/backends; makes bindless and non-bindless handling structurally closer.
- **Risks:** Assumes valid uniform-storage location/activity for non-hidden GLSL uniforms; aggressive assertions can fail if earlier passes mis-tag declarations.

## FILE: `sources/graphics/mesa/src/compiler/glsl/gl_nir_lower_xfb_varying.c`
- **Purpose:** Materializes a dedicated output varying for a specific transform-feedback declaration path (including struct/array subfields).
- **Important symbols/configuration:** `get_field_name`, `generate_new_name`, recursive `get_deref`, `copy_to_new_var`, `gl_nir_lower_xfb_varying`.
- **Key behavior:** Parses textual path (`a.b[2].c` style), builds deref chain, creates new shader out var (`-xfb` suffixed), and injects copy stores at output emission points.
- **Stage-specific insertion:** Same strategy as packed-varying output lowering: before returns/end-of-main, or before `emit_vertex` in geometry shaders.
- **Dependencies:** NIR builder/deref APIs, GLSL type queries, string utilities.
- **Integration role:** Supports XFB linkage/capture when direct varying path needs explicit standalone output variable.
- **Risks:** String-path parsing is assert-heavy and assumes valid indices/member names; malformed or stale names can fail hard.
- **Study notes:** Verify how caller supplies `old_var_name`/`toplevel_var`; this function trusts that mapping.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glsl_lexer.ll`
- **Purpose:** Flex lexer for GLSL/ESSL source, including preprocessor-line handling, tokenization, version/extension keyword gating, and literal parsing.
- **Important symbols/configuration:** Start states `PP`/`PRAGMA`, macros `KEYWORD*`, `TYPE*`, `DEPRECATED_*`, `literal_integer`, `classify_identifier`, lexer ctor/dtor.
- **Key behavior:** Emits parser tokens with location tracking (`YY_USER_ACTION`), handles `#version/#extension/#line/#pragma`, and enforces extension/version-based keyword/type legality.
- **Identifier classification:** Distinguishes `IDENTIFIER` vs `TYPE_IDENTIFIER` vs `NEW_IDENTIFIER` using parse-state symbol tables; handles `FIELD_SELECTION` context after `.`.
- **Numeric handling:** Integer suffix/base support (`u/l`, hex/oct/dec), overflow warnings/errors based on GLSL version, float/double/half-float tokenization with extension checks.
- **Dependencies:** Parse state (`glsl_parser_extras.h`), AST token types, extension constants, linear allocator, Mesa strtod helpers.
- **Integration role:** Front-end gatekeeper that encodes spec-version and extension policy before grammar/semantic actions.
- **Risks:** Rule-order sensitivity and many version/extension branches make regressions easy; preprocessor-path behaviors are tightly coupled to parser expectations.
- **Study notes:** When debugging language acceptance issues, inspect macro-gated keyword rules first, then `classify_identifier` symbol-table state.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glsl_parser.yy`
- **Purpose:** Bison grammar + semantic action layer producing GLSL AST and enforcing many language/version/extension constraints.
- **Important symbols/configuration:** `_mesa_glsl_lex`, `yyerror`, `match_layout_qualifier`, extensive `%token/%type` sets, and core nonterminals (`translation_unit`, `type_qualifier`, `layout_qualifier_id`, expressions/statements/declarations).
- **Key behavior:** Builds AST nodes (`ast_expression`, `ast_declaration`, `ast_function_definition`, interface blocks, etc.), manages scopes/symbol tables, and applies qualifier merge/validation logic.
- **Layout/qualifier engine:** Large semantic mapping for layout IDs (geometry/tessellation/image formats/blending/interlock/compute/local sizes/XFB/etc.) with per-stage and per-extension checks.
- **Directive handling:** Parses `#version`, `#extension`, pragma toggles, and default layout directives, with mid-shader extension restrictions.
- **Dependencies:** AST classes, parse-state feature flags and helper validators, GLSL type system, extension constants, utility format/blend enums.
- **Integration role:** Primary GLSL syntax+semantic front-end before AST-to-IR lowering; central compatibility point across desktop GLSL and GLSL ES.
- **Risks:** Very high semantic density; qualifier ordering/merge paths and extension interactions are brittle and easy to desynchronize from spec evolution.
- **Study notes:** For targeted changes, start at `type_qualifier` merge rules and `layout_qualifier_id` maps; these are the highest-impact semantic choke points.

