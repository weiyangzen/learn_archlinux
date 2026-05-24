# Research: sources/virtualization-containers/qemu/target/hexagon/idef-parser/parser-helpers.c

Source group: `group-036701-b997596ec672`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/README.rst`
- **Purpose:** High-level design and developer guide for `idef-parser`, a Flex/Bison-based compiler that converts Hexagon ISA semantics into QEMU TCG emitter C code (`emit_<insn>` functions).
- **Important symbols/config:** Describes pipeline inputs/outputs (`semantics_generated.pyinc` → `idef_parser_input.h.inc` → preprocessed input), grammar shape (instruction/arguments/statements), type model (`bit_width` + signedness), and constraints (no `||`, no C short-circuit behavior, restricted declaration forms).
- **Dependencies:** QEMU Hexagon semantics generation scripts, C preprocessor via `prepare`, Flex/Bison toolchain, TCG APIs, Hexagon-specific macros and register naming conventions.
- **Integration role:** Serves as the contract between semantics authoring and parser/codegen implementation; explains how generated code plugs into QEMU translation.
- **Risks:** Doc notes semantic mismatches vs C (ternary/short-circuit behavior), syntax-driven emission limitations (can’t rewrite already-emitted code), and high debugging complexity for ubiquitous instructions.
- **Study notes:** Most useful sections for onboarding are “Parser Input,” grammar excerpts, type propagation rules, and the debugging workflow (`-d in_asm,cpu`, compare with non-idef-parser build).

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/idef-parser.h`
- **Purpose:** Core shared data model for scanner/parser/codegen context.
- **Important symbols/config:** `HexValue` tagged union (`REGISTER`, `REGISTER_ARG`, `TEMP`, `IMMEDIATE`, `PREDICATE`, `VARID`), signedness enums, `Inst` per-instruction state, `Context` global parse session state, and output macros `EMIT/EMIT_SIG/EMIT_HEAD`.
- **Dependencies:** GLib (`GString`, `GArray`), stdint/stdio/stdbool, and generated parser/lexer code using these structs.
- **Integration role:** Defines semantic payloads moved from lexer → parser → helper emitters; central schema for type width/signedness decisions.
- **Risks:** Tight coupling of token semantic shape to lexer/parser actions; enum/tag misuse can silently corrupt emitted code paths.
- **Study notes:** Start by mapping `HexImm`/`HexReg`/`HexPred` into `HexValue`; then follow how `Context.inst` lifecycle is reset per instruction.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/idef-parser.lex`
- **Purpose:** Tokenizer for the preprocessed pseudo-C instruction semantics language.
- **Important symbols/config:** Flex options (`reentrant`, `bison-bridge`, locations), location tracking via `YY_USER_ACTION`, regexes for Hexagon register/immediate/predicate naming, and macro-token mapping (`fSATN`, `fMPY*`, `fGET*`, `LOAD/STORE`, etc.).
- **Dependencies:** `hex_regs.h`, parser token defs (`idef-parser.tab.h`), shared semantic types (`idef-parser.h`), GLib allocations for variable names/instruction names.
- **Integration role:** Enforces DSL surface syntax and pre-classifies token semantics (bit-width/signedness/type) before Bison reductions.
- **Risks:** Catch-all `{VAR_ID}` plus `.` fallback can hide lexing mistakes; unsupported float-related tokens map to `FAIL`, causing parse-time rejection; numeric width inference depends on host C limits/macros.
- **Study notes:** To extend language support, add token regex + semantic decoration here first, then wire grammar and helpers.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/idef-parser.y`
- **Purpose:** Bison grammar and top-level driver that parses instruction definitions and emits C/H outputs.
- **Important symbols/config:** Pure/reentrant parser setup, `%expect 1` (dangling else), grammar for arguments/statements/expressions/control flow, action hooks (`gen_*` helpers), and main program argument contract (`IDEFS`, emitter C/H, enabled list).
- **Dependencies:** `parser-helpers.*`, generated lexer API (`yylex_init`, `yy_scan_string`), GLib arrays/strings, QEMU include boilerplate emitted into output C.
- **Integration role:** Orchestrates full translation pipeline and output artifact generation; records implemented instructions list.
- **Risks:** Grammar deliberately diverges from full C (type declaration order assumptions, limited operators/constructs); many semantic checks are runtime assertions rather than compile-time grammar guarantees.
- **Study notes:** Read precedence table plus `rvalue` and `assign_statement` productions to understand most behavior; main() shows build-time integration expectations.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/macros.h.inc`
- **Purpose:** Macro expansion layer used during preprocessing to normalize/reshape Hexagon semantics into parser-friendly constructs.
- **Important symbols/config:** Copy/alias macros (`fSAT*`, `fVSAT*`), parsing-easing rewrites (`f8BITSOF`, bidirectional shift helpers), assignment helpers (`fWRITE_*`, `fEA_*`), and deliberate no-op purges (`fBRANCH_SPECULATE_STALL`).
- **Dependencies:** Upstream semantics macro vocabulary and preprocessing step (`prepare`).
- **Integration role:** Controls which semantics are expanded vs preserved as parser-recognizable primitives; strongly influences token stream complexity.
- **Risks:** Over-expansion can produce grammar-hostile expressions; under-expansion leaves unsupported constructs. Parser behavior is tightly sensitive to these definitions.
- **Study notes:** When parser failures appear on specific macros, check whether macro should stay symbolic (like `fABS`) or be normalized here.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/parser-helpers.c`
- **Purpose:** Semantic codegen engine and utility/runtime checks used by grammar actions.
- **Important symbols/config:** Emission primitives (`OUT`, `commit`), temp/immediate materialization, variable tracking (`try_find_variable`), arithmetic/compare generation (`gen_bin_op`, `gen_bin_cmp`), casts/extensions/truncation, memory ops (`gen_load/store`), predicate/control-flow handling, ternary and special Hexagon ops.
- **Dependencies:** QEMU TCG op APIs and condition enums, GLib containers, parser location/error machinery, shared types from `idef-parser.h`.
- **Integration role:** Converts parsed AST fragments into concrete TCG/C code while preserving width/signedness semantics and Hexagon-specific behavior.
- **Risks:** Large surface area with many special cases (`IMM` vs `REG`, 32/64 promotion, shift edge handling, side-effect restrictions inside ternary); assertion-based error handling can allow degraded output unless monitored.
- **Study notes:** Trace `gen_bin_op` + `rvalue_materialize` + `gen_assign` first; then study specialized helpers (`gen_extend_op`, `gen_rdeposit_op`, predicate init/write paths) for correctness-sensitive behavior.

### FILE: `sources/virtualization-containers/qemu/target/hexagon/idef-parser/parser-helpers.h`
- **Purpose:** Public interface and macro framework for parser helper code generation routines.
- **Important symbols/config:** `yyassert` debug macro, `OUT` variadic generic-print system (`_Generic` + `FOR_EACH`), function prototypes for all `gen_*` helpers, constants for comment delimiters.
- **Dependencies:** TCG condition header, generated parser/lexer headers, shared parser structs.
- **Integration role:** Defines the contract between grammar actions (`idef-parser.y`) and helper implementations (`parser-helpers.c`); centralizes emission API shape.
- **Risks:** `OUT` macro chain is powerful but brittle (type dispatch errors become runtime/assert issues); interface breadth increases coupling and makes refactors error-prone.
- **Study notes:** Understand `OUT_IMPL` dispatch and `HexValue` print behavior before modifying emission paths; mismatched pointer/value types in `OUT` calls are a common subtle failure mode.

