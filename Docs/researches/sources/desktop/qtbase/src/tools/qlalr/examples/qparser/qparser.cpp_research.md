# Research: sources/desktop/qtbase/src/tools/qlalr/examples/qparser/qparser.cpp

Source group: `group-014733-cb0af7bbaee8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/tools/qlalr/examples/qparser/COMPILE`

- **Purpose**: Minimal build/run recipe for the qlalr calculator parser example.
- **Important commands/config**:
  - `qlalr calc.g` generates parser table/code artifacts from grammar.
  - `qmake` generates Makefiles for the Qt project.
  - `make` builds the executable.
- **Dependencies**:
  - `qlalr` tool (Qt LALR parser generator).
  - Qt build tooling (`qmake`, compiler toolchain).
- **Integration role**: Establishes required generation-before-build order; `calc.g` output is needed by C++ sources.
- **Risks**:
  - Build fails if `qlalr` output files are stale/missing.
  - Toolchain mismatch (Qt version / qmake availability).
- **Study notes**:
  - This file implies a classic generated-source workflow rather than checked-in parser tables.

## `sources/desktop/qtbase/src/tools/qlalr/examples/qparser/calc.g`

- **Purpose**: Defines grammar, parser class skeleton, semantic actions, and `main()` for a tiny expression evaluator.
- **Important symbols/configuration**:
  - `%parser calc_grammar`, `%decl calc_parser.h`, `%impl calc_parser.cpp`.
  - `%token_prefix Token_`; terminals: `number`, `lparen`, `rparen`, `plus`, `minus`.
  - `%start Goal`.
  - Grammar:
    - `Goal: Expression`
    - `PrimaryExpression: number | lparen Expression rparen`
    - `Expression: PrimaryExpression | Expression plus PrimaryExpression | Expression minus PrimaryExpression`
  - Semantic hooks via `consumeRule(int ruleno)` and `sym(index)` stack values.
- **Dependencies**:
  - `qparser.h` template parser engine.
  - Generated table header `calc_grammar_p.h`.
  - Qt debug (`qDebug`) and C stdlib/stdio.
- **Integration role**:
  - Central definition tying lexer tokens (`calc.l`) to parser actions.
  - Generates parser class declaration/implementation consumed by build.
- **Risks**:
  - Left-recursive arithmetic has no precedence tiers beyond `+/-`; only simple expression level supported.
  - No explicit error reporting/recovery in semantic layer.
  - Semantic value type assumed `int` (overflow/limited numeric domain).
- **Study notes**:
  - Good reference for qlalr inline code sections (`/: ... :/`, `/. ... ./`) and `$rule_number` action mapping.

## `sources/desktop/qtbase/src/tools/qlalr/examples/qparser/calc.l`

- **Purpose**: Flex lexer that implements `CalcParser::nextToken()` and feeds tokens/values to parser.
- **Important symbols/configuration**:
  - `#define YY_DECL int CalcParser::nextToken()`.
  - Tokenization rules:
    - whitespace ignored
    - `[0-9]+` => `sym(1)=atoi(yytext)`, `Token_number`
    - `"("`, `")"`, `"+"`, `"-"` mapped to token enums.
- **Dependencies**:
  - Generated parser header `calc_parser.h`.
  - Flex scanner runtime/macros.
  - `atoi`, `unistd.h` (noted flex workaround).
- **Integration role**:
  - Supplies terminal stream and semantic numeric values expected by `calc.g` actions.
- **Risks**:
  - No invalid-token rule; unrecognized input behavior depends on flex default handling.
  - `atoi` lacks range/error checking.
- **Study notes**:
  - Demonstrates direct coupling between lexer semantic assignment (`sym(1)`) and parser stack model.

## `sources/desktop/qtbase/src/tools/qlalr/examples/qparser/qparser.cpp`

- **Purpose**: Translation unit including `qparser.h`; likely present for build/project structure consistency.
- **Important symbols/configuration**: No additional logic.
- **Dependencies**: `qparser.h`.
- **Integration role**: Ensures template header is part of project compilation context.
- **Risks**: None significant; effectively empty.
- **Study notes**:
  - Real implementation is header-only template code in `qparser.h`.

## `sources/desktop/qtbase/src/tools/qlalr/examples/qparser/qparser.h`

- **Purpose**: Generic CRTP-based LALR parser engine used by generated parser classes.
- **Important symbols/configuration**:
  - `template <typename _Parser, typename _Table, typename _Value = int> class QParser`.
  - Delegation hooks:
    - `nextToken()` -> `_Parser::nextToken()`
    - `consumeRule(rule)` -> `_Parser::consumeRule(rule)`
  - Shared parse state in `Data` (`stateStack`, `parseStack`, `tos`, dynamic `reallocateStack()`).
  - Core parse loop:
    - shift/reduce via `_Table::t_action`, `_Table::nt_action`, `_Table::rhs/lhs`, `ACCEPT_STATE`, `TERMINAL_COUNT`.
- **Dependencies**:
  - QtCore containers/shared-data (`QSharedDataPointer`, `QVarLengthArray`).
  - Generated parse table type `_Table` contract (constants and action methods).
- **Integration role**:
  - Runtime engine that executes generated grammar tables and semantic callbacks.
  - `sym(int)` is semantic value access bridge used in grammar actions/lexer.
- **Risks**:
  - Error handling is binary (`true/false`) with no diagnostics.
  - Stack growth doubles capacity; malformed input can still drive large allocations.
  - `sym()` indexing assumes correct grammar action usage; misuse can corrupt semantics.
- **Study notes**:
  - Useful compact example of table-driven LR parsing with CRTP and generated-table abstraction.

