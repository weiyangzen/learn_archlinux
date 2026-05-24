# Research: sources/desktop/qtbase/src/tools/qlalr/examples/lambda/main.cpp

Source group: `group-014732-6977d0c9971c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/tools/qlalr/examples/lambda/COMPILE`

**Purpose**
- Minimal build/run recipe for the lambda-calculus qlalr example.
- Encodes generation-first workflow: grammar -> Qt project build system -> native build.

**Important Commands / Configuration**
- `qlalr lambda.g`: generates parser artifacts (not shown here, but expected to include parser tables / header outputs used by `main.cpp`).
- `qmake`: creates Makefiles from Qt project metadata.
- `make`: compiles the example.

**Dependencies**
- `qlalr` tool available in PATH.
- Qt/qmake toolchain.
- C++ compiler and standard build tools (`make`).

**Integration Role**
- Serves as the operational glue between grammar spec (`lambda.g`) and parser runtime (`main.cpp` + generated tables).

**Risks**
- No explicit clean/rebuild guidance; stale generated files could cause confusion.
- Assumes environment already has matching Qt/qlalr versions.

**Study Notes**
- This file is intentionally sparse; useful to confirm canonical pipeline order for qlalr examples.


## FILE: `sources/desktop/qtbase/src/tools/qlalr/examples/lambda/lambda.g`

**Purpose**
- Defines a small lambda-calculus grammar for qlalr, including precedence and rule identifiers exposed to C++.

**Important Symbols / Configuration**
- `%decl lambda.h`: requests generated declarations in `lambda.h`.
- Tokens: `LPAREN`, `RPAREN`, `ID`, `FUN`, `DOT`.
- Start symbol: `%start Expr`.
- Precedence setup:
  - `%nonassoc SHIFT_THERE`
  - `%nonassoc LPAREN RPAREN ID FUN DOT`
  - `%nonassoc REDUCE_HERE`
- Grammar rules for `Expr`:
  - `ID` -> symbol/variable form.
  - Parenthesized expression.
  - Application: `Expr Expr`.
  - Abstraction: `FUN ID DOT Expr`.
- Embedded code block builds an enum mapping rule names to `$rule_number`:
  - `Symbol`, `SubExpression`, `Appl`, `Abstr`.

**Dependencies**
- qlalr grammar processor and its embedded-action syntax (`/: ... :/`).
- Consumer code (`main.cpp`) that relies on generated constants and rule-number mapping.

**Integration Role**
- Central source of parser structure and semantic rule IDs used by `consumeRule()` in runtime code.

**Risks**
- `%nonassoc` + `%prec` strategy is compact but non-obvious; precedence mistakes can silently change parse behavior.
- Lexer/tokenization behavior is external/not shown, so grammar correctness depends on matching token stream contracts.

**Study Notes**
- Good example of decoupling grammar from semantic action implementation by exporting stable enum rule labels.


## FILE: `sources/desktop/qtbase/src/tools/qlalr/examples/lambda/main.cpp`

**Purpose**
- Demonstrates a hand-written LR parser driver consuming qlalr-generated parse tables for the lambda grammar.

**Important Symbols / Configuration**
- Includes generated/related headers: `lambda.h`, `parser_table_p.h`.
- `Parser` inherits `parser_table` (protected) to access LR tables/utilities:
  - Uses `t_action`, `nt_action`, `action_index`, `rhs`, `lhs`, `TERMINAL_COUNT`, `ACCEPT_STATE`, `EOF_SYMBOL`.
- Stack model:
  - `sym_stack` (semantic values via `union Value`).
  - `state_stack` (LR states).
  - `tos` as top-of-stack index.
- `reallocateStack()` doubles capacity (`128` initial).
- `parse()` loop performs standard shift/reduce/accept/error control flow.
- `nextToken()` is stubbed with static stream `{ ID, ID, ID, EOF_SYMBOL }`.
- `consumeRule()` maps reduced rule numbers to messages using `Symbol/SubExpression/Appl/Abstr`.

**Dependencies**
- Generated parser tables and token/rule constants (`lambda.h`, `parser_table_p.h`).
- C runtime allocation (`realloc/free`) and stdio (`printf`).

**Integration Role**
- Runtime side of the example: validates that generated grammar/tables can parse an input token stream and trigger per-rule callbacks.

**Risks**
- `realloc` results are not null-checked; OOM would corrupt state.
- `nextToken()` uses static pointer and fixed token stream; not reusable/reentrant and not a real lexer.
- `sym_stack[tos].ival = current_char` is placeholder semantics (`current_char` is never updated by lexer).
- Parser error reporting is minimal (`false` only), limiting diagnosability.

**Study Notes**
- This is a pedagogical skeleton, not production parser code.
- Useful for learning LR driver mechanics and where to insert real lexer + semantic value handling.

