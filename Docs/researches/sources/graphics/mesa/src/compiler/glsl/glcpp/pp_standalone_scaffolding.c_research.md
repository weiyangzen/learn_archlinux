# Research: sources/graphics/mesa/src/compiler/glsl/glcpp/pp_standalone_scaffolding.c

Source group: `group-020849-16d8f85740cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/README`
- **Purpose:** Defines `glcpp` as a GLSL-focused preprocessor implementing GLSL 1.30 preprocessing behavior with C-preprocessor-like semantics where GLSL spec is vague.
- **Important symbols/configuration:** Output may intentionally retain `#line`, `#pragma`, and `#extension`; other directives/macros are expected to be consumed.
- **Dependencies:** Behavioral references to GLSL 1.30 spec and C99 draft semantics.
- **Integration role:** Sets contract for downstream GLSL compiler stages: they must accept preserved directives.
- **Risks:** Documented lexer/parser limitation: file ending with a function-like macro name can misparse instead of pass-through.
- **Study notes:** This README is the semantic boundary for what `glcpp` does vs what later compiler stages must still handle.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/glcpp-lex.l`
- **Purpose:** Flex lexer for GLSL preprocessing tokens, directive detection, comment handling, and skip-aware token emission.
- **Important symbols/configuration:** Start states (`INITIAL`, `HASH`, `DEFINE`, `COMMENT`, `NEWLINE_CATCHUP`), token-return macros (`RETURN_TOKEN*`), and `glcpp_lex_update_state_per_token` (tracks line/space/hash-context and implicit version trigger).
- **Dependencies:** `glcpp.h`, generated parser header `glcpp-parse.h`, Flex reentrant/bison-bridge mode, parser state fields (`skip_stack`, `lexing_directive`, `space_tokens`, etc.).
- **Integration role:** Produces tokens for Bison grammar while enforcing preprocessor lexical rules (e.g., directive only when `#` is first non-space token).
- **Risks:** Complex stateful skipping and directive modes are fragile; newline catch-up after multiline comments and conditional skipping are easy regression points; explicit catch-all “internal compiler error” indicates strict pattern completeness assumptions.
- **Study notes:** Key behavior pivots are: always emit directive-condition tokens even in skipped regions, normalize comments to spaces/newline accounting, and special handling for `#version/#pragma/#extension/#include`.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/glcpp-parse.y`
- **Purpose:** Bison grammar + implementation for preprocessing directives, macro definition/expansion, conditional evaluation, and output emission.
- **Important symbols/configuration:** Core parser API (`glcpp_parser_create/destroy`, `glcpp_parser_lex`), macro structures (`macro_t`, token/string/argument lists), expansion modes (`EXPANSION_MODE_IGNORE_DEFINED` vs `...EVALUATE_DEFINED`), skip stack (`SKIP_NO_SKIP`, `SKIP_TO_ELSE`, `SKIP_TO_ENDIF`), built-ins/version handling.
- **Dependencies:** Mesa hash table/string buffer/ralloc utilities, `main/mtypes.h`, include lookup hooks (`_mesa_lookup_shader_include`, include cursor APIs), lexer tokens from `glcpp-lex.l`.
- **Integration role:** Central semantic engine: parses control lines, manages macro table, evaluates `#if/#elif`, processes `#include`, emits preprocessed shader text + diagnostics.
- **Risks:** Macro expansion is intricate (active-list recursion prevention, argument substitution, token pasting validity, whitespace-sensitive equality); include flow mutates/copies defines across temporary parser instances; directive-order/version rules and GLES-specific diagnostics are sensitive.
- **Study notes:** Most critical routines to understand first are `_glcpp_parser_expand_token_list`, `_glcpp_parser_expand_node/_expand_function`, skip-stack transitions, and `_glcpp_parser_handle_version_declaration`.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/glcpp.c`
- **Purpose:** Standalone `glcpp` CLI driver for reading input, initializing minimal GL context, invoking preprocess, and printing output/logs.
- **Important symbols/configuration:** CLI flags `--disable-line-continuations` and `-d` (parser debug), `init_fake_gl_context`, file/stdin loading helpers.
- **Dependencies:** `glcpp_preprocess`, Mesa context types (`main/mtypes.h`, `main/shaderobj.h`), `getopt_long`, ralloc.
- **Integration role:** Test/tooling entrypoint outside full driver pipeline; wraps library preprocessing behavior for direct invocation.
- **Risks:** Fake context initializes only minimal fields used by preprocessor; behavior differs from full runtime if callers expect richer context-backed features.
- **Study notes:** Good file to trace end-to-end invocation path and CLI-exposed toggles before diving into lexer/parser internals.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/glcpp.h`
- **Purpose:** Shared interface/types for lexer, parser, macro/token data structures, parser state, and public preprocessing APIs.
- **Important symbols/configuration:** `glcpp_parser_t` state fields (skipping, directive/version flags, line/source remap, GLES mode), `YYSTYPE/YYLTYPE`, macro/token/skip/active-list structs, API prototypes (`glcpp_preprocess`, diagnostics, lex/parse entrypoints).
- **Dependencies:** Mesa enums/context-facing types, ralloc, hash table, string buffer.
- **Integration role:** Contract layer between generated Flex/Bison code and manual implementation (`pp.c`, parser logic, standalone scaffolding).
- **Risks:** State-heavy struct is tightly coupled to lexer/parser behavior; accidental field misuse can break lexical context or expansion correctness.
- **Study notes:** Use this header as the canonical map of parser mutable state and cross-file function boundaries.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/meson.build`
- **Purpose:** Build rules for generating lexer/parser sources and producing static libraries + standalone executable + optional tests.
- **Important symbols/configuration:** Bison command differs by implementation (`--defines` vs `-H`), `custom_target` for `glcpp-parse.[ch]` and `glcpp-lex.c`, libs `libglcpp` and `libglcpp_standalone`, executable `glcpp`, cross-build-aware test gating.
- **Dependencies:** Flex/Bison tools, Mesa utility deps, Python test harness (`tests/glcpp_test.py`).
- **Integration role:** Encodes how generated sources and scaffolding are composed for in-tree use and standalone testing.
- **Risks:** Toolchain differences (non-bison yacc behavior, flex output) and host-run constraints can affect reproducibility/test coverage.
- **Study notes:** This file clarifies compile-time composition: parser/lexer core in `libglcpp`, standalone missing-symbol stubs in `libglcpp_standalone`.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/pp.c`
- **Purpose:** Runtime preprocessing entrypoint and shared helpers for diagnostics and line-continuation normalization.
- **Important symbols/configuration:** `glcpp_error/glcpp_warning` formatting, `remove_line_continuations`, `glcpp_preprocess`, implicit version resolution fallback.
- **Dependencies:** `glcpp_parser_*` APIs, Mesa string buffer + ralloc, GL context constant `DisableGLSLLineContinuations`.
- **Integration role:** Orchestrates preprocessing lifecycle: parser create, optional source rewrite, parse, unterminated `#if` check, output/log handoff.
- **Risks:** Line-continuation collapsing preserves line numbers by reinserting separators later; mixed newline style handling is careful but subtle and easy to break.
- **Study notes:** `glcpp_preprocess` is the top-level function to inspect when integrating glcpp into other compiler flows.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/pp_standalone_scaffolding.c`
- **Purpose:** Stub implementations for include-related symbols expected by parser when running standalone.
- **Important symbols/configuration:** `_mesa_lookup_shader_include` returns `NULL`; include cursor getters/setters are no-ops.
- **Dependencies:** `pp_standalone_scaffolding.h`, Mesa context/shared-state types.
- **Integration role:** Allows linking/testing standalone preprocessor binary without full Mesa shader include subsystem.
- **Risks:** Standalone mode cannot actually resolve `#include`; behavior differs from full integration by design.
- **Study notes:** Confirms include support is feature-gated by runtime environment, not parser grammar alone.

## FILE: `sources/graphics/mesa/src/compiler/glsl/glcpp/pp_standalone_scaffolding.h`
- **Purpose:** Declarations for standalone stubbed include APIs used to satisfy linker/contracts.
- **Important symbols/configuration:** Prototypes for include lookup and include cursor management helpers.
- **Dependencies:** `main/mtypes.h`, `stddef.h`.
- **Integration role:** Header boundary that keeps standalone build aligned with parser’s expected external functions.
- **Risks:** Signature drift vs real Mesa implementations would break standalone/full parity at compile time.
- **Study notes:** Useful quick check when tracing unresolved symbols in standalone glcpp builds.

