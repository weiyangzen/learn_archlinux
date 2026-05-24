# Research: sources/graphics/mesa/src/compiler/glsl/hir_field_selection.cpp

Source group: `group-020844-ebe369ef37b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/compiler/glsl/glsl_parser_extras.cpp`

- **Purpose:** Core GLSL front-end orchestration for Mesa: parse-state initialization, `#version`/`#extension` handling, diagnostics, AST utilities, shader-stage layout finalization, full GLSL compile pipeline, and a lightweight GLSL-IR optimization loop.
- **Important symbols/configuration:** `_mesa_glsl_parse_state` ctor, `process_version_directive`, `set_valid_gl_and_glsl_versions`, `_mesa_glsl_process_extension`, `_mesa_glsl_compile_shader`, `set_shader_inout_layout`, `do_common_optimization`; large extension capability table (`_mesa_glsl_supported_extensions`), known GLSL/GL version tables, many per-stage parse flags.
- **Dependencies:** GL context/constants/extensions (`main/*`), preprocessor (`glcpp_preprocess`), lexer/parser (`_mesa_glsl_lexer_*`, `_mesa_glsl_parse`), AST→HIR (`_mesa_ast_to_hir`), HIR passes (`ir_optimization.h`), GLSL→NIR (`glsl_to_nir`), disk cache + BLAKE3 (`util/disk_cache.h`, `mesa-blake3.h`).
- **Integration role:** Central compile entrypoint used by shader objects; bridges source text to HIR and then NIR, while enforcing stage/version/extension legality and attaching final shader metadata (layout, interlocks, subgroup flags, cache keys).
- **Risks:** Very high complexity and stage-conditional behavior; extension alias parsing uses destructive tokenization and prefix matching (`strncmp`) that can surprise if alias strings are malformed; many correctness checks rely on `assert` (debug-only); cache-skip path + include fallback source handling can be subtle.
- **Study notes:** Track call flow `_mesa_glsl_compile_shader -> preprocess -> parse -> ast_to_hir -> opt_shader -> glsl_to_nir`; map which parse-state flags are set in AST-to-HIR vs parser; review extension table + implicit enabling rules (AEP, subgroup basic).

## `sources/graphics/mesa/src/compiler/glsl/glsl_parser_extras.h`

- **Purpose:** Declares parser-side state and APIs for GLSL compilation and preprocessing.
- **Important symbols/configuration:** `YYLTYPE`, `_mesa_glsl_parse_state` (massive state carrier), helper feature checks (`has_*`, `check_*`), extension enable/warn bitfields, compile/preprocess entrypoints (`_mesa_glsl_compile_shader`, `glcpp_preprocess`).
- **Dependencies:** `glsl_symbol_table.h`, Mesa config/enums, NIR-facing compile declarations via included headers.
- **Integration role:** Contract between parser, AST/HIR conversion, and compile driver logic; encodes most feature gating and implementation limits copied from `gl_context`.
- **Risks:** Header is broad and tightly coupled to many subsystems; adding new extension/stage features requires coordinated changes in constructor/init, extension tables, and check helpers.
- **Study notes:** Treat this as the authoritative map of parse-state fields and feature predicates; cross-read with `.cpp` constructor to see actual defaulting and context-driven values.

## `sources/graphics/mesa/src/compiler/glsl/glsl_symbol_table.cpp`

- **Purpose:** C++ facade around `_mesa_symbol_table` with GLSL-specific symbol semantics.
- **Important symbols/configuration:** `symbol_table_entry`, `glsl_symbol_table::{add_variable, add_type, add_function, add_interface, add_default_precision_qualifier}`, `separate_function_namespace` behavior for GLSL 1.10.
- **Dependencies:** `program/symbol_table` backend, AST types for default precision pseudo-symbols, linear/ralloc allocation.
- **Integration role:** Parser/HIR semantic layer for declarations, scopes, and lookups; supports interface block tracking by variable mode and precision defaults.
- **Risks:** Name-collision behavior differs by language version (separate function namespace path is easy to regress); `disable_variable` nulls variable only (entry persists), which is intentional but non-obvious.
- **Study notes:** Verify where `separate_function_namespace` is toggled; inspect uses of `add_interface` and `disable_variable` in interface block and built-in redeclaration handling.

## `sources/graphics/mesa/src/compiler/glsl/glsl_symbol_table.h`

- **Purpose:** Public interface for GLSL symbol table wrapper.
- **Important symbols/configuration:** `glsl_symbol_table` API, scope operations, add/get methods, `disable_variable`, private raw table + alloc contexts.
- **Dependencies:** `program/symbol_table.h`, `ir.h`.
- **Integration role:** Encapsulates symbol storage policy used throughout parsing and AST-to-HIR conversion.
- **Risks:** API surface is small but semantics are version-sensitive; misuse of add/get calls can silently break shadowing/namespace assumptions.
- **Study notes:** Read together with `.cpp` to understand invariants not visible in declarations (especially 1.10 namespace handling).

## `sources/graphics/mesa/src/compiler/glsl/glsl_to_nir.cpp`

- **Purpose:** Lowers Mesa GLSL IR (HIR) to NIR via visitor-based translation.
- **Important symbols/configuration:** `glsl_to_nir`, `nir_visitor`, `nir_function_visitor`, `visit(ir_call)` intrinsic/function-call lowering, `visit(ir_variable)` mode/metadata mapping, `visit(ir_texture)` texture op lowering, `visit(ir_assignment)` copy/store lowering with access qualifiers, `glsl_float64_funcs_to_nir`.
- **Dependencies:** NIR builder/control-flow/deref APIs, GLSL IR classes (`ir_*`), shader metadata from core Mesa types, performance tracing (`MESA_TRACE_FUNC`).
- **Integration role:** Backend handoff from GLSL front-end to NIR optimization/backend pipeline; preserves semantics (memory scopes, precision/invariance, stage-specific barriers, sparse texture handling).
- **Risks:** Large switch-heavy lowering logic is brittle; correctness depends on exact mapping of intrinsics/qualifiers/scopes; many `UNREACHABLE`/assertions assume prior validation; sparse-load struct-to-vector adjustment is subtle.
- **Study notes:** Follow conversion in layers: variable mapping, control flow, rvalue lowering, intrinsic lowering; pay special attention to memory barrier scope/mode mapping and function parameter ABI conventions.

## `sources/graphics/mesa/src/compiler/glsl/glsl_to_nir.h`

- **Purpose:** C interface for GLSL→NIR conversion and fp64 helper library conversion.
- **Important symbols/configuration:** `glsl_to_nir(...)`, `glsl_float64_funcs_to_nir(...)`.
- **Dependencies:** NIR compiler options/types and Mesa shader/context forward declarations.
- **Integration role:** Minimal external API used by compile pipeline after successful GLSL IR generation.
- **Risks:** Small surface, but ABI expectations (stage/options/source hash) must remain aligned with `.cpp`.
- **Study notes:** Entry points are thin; real behavior is in `glsl_to_nir.cpp`.

## `sources/graphics/mesa/src/compiler/glsl/hir_field_selection.cpp`

- **Purpose:** Converts AST field-selection expressions into HIR (struct/interface deref vs vector swizzle).
- **Important symbols/configuration:** `_mesa_ast_field_selection_to_hir`, branch on operand type (`struct/interface`, `vector` or scalar with 420pack), emits `ir_dereference_record` or `ir_swizzle`.
- **Dependencies:** AST expression helpers, GLSL type predicates, parser state error reporting.
- **Integration role:** Semantic conversion point during AST→HIR for `.` operator; validates swizzle masks and field accessibility.
- **Risks:** Error quality depends on this function; scalar swizzle is gated by `has_420pack()` and can surprise if extension/version state is wrong upstream.
- **Study notes:** Cross-check with parser grammar for field expressions and with type system (`glsl_type_is_*`) to understand all accepted forms.

