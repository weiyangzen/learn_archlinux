# Research: sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl-lex.l

Source group: `group-014731-29d7f80cae3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [sources/desktop/qtbase/src/tools/qlalr/examples/glsl/build.sh](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/tools/qlalr/examples/glsl/build.sh)
- **Purpose:** Minimal build pipeline for the GLSL parser example: generate lexer, generate parser, then build with Qt tooling.
- **Important symbols/configuration:** Uses env-overridable tools `${FLEX-flex}` and `${QLALR-qlalr}`; outputs `glsl-lex.incl`; runs `qlalr glsl.g`; then `qmake && make`.
- **Dependencies:** `flex`, `qlalr`, `qmake`, `make`, and a Qt build environment.
- **Integration role:** Entry script to turn grammar sources into a runnable example binary/script pair.
- **Risks:** No `set -e`; failures in early steps may be less explicit. Assumes toolchain is installed and discoverable.
- **Study notes:** Check generated artifacts (`glsl-lex.incl`, merged parser output) when debugging grammar/lexer behavior.

### FILE: [sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl)
- **Purpose:** Runtime wrapper that preprocesses input then feeds it to parser executable.
- **Important symbols/configuration:** `me=$(dirname $0)` for local binary path; `${CPP-cpp} -nostdinc $* | $me/glsl.bin`.
- **Dependencies:** C preprocessor (`cpp` or `CPP` override) and built parser binary `glsl.bin`.
- **Integration role:** Normal execution path for users; lexer/parser expect preprocessed input (not raw GLSL source alone).
- **Risks:** Uses `$*` and unquoted paths, so argument/path whitespace handling is fragile.
- **Study notes:** `-nostdinc` avoids system include dirs; behavior depends on preprocessing conventions (`#line` handling is consumed in lexer).

### FILE: [sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl-lex.l](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl-lex.l)
- **Purpose:** Flex lexer for GLSL tokens plus source-location tracking from preprocessor directives.
- **Important symbols/configuration:** `YY_DECL int GLSLParser::nextToken()` binds scanner to parser method; regex macros for integer/float forms (`icst`, `fract`, `hexfract`, `binexp`); sets `yylval` fields (`i/u/ul/l/f/s`); `isTypename()` check maps identifiers to `TYPE_NAME`.
- **Dependencies:** Generated parser token enum/symbols, parser members (`context`, `yylval`, `intern`, `isTypename`), C/C++ conversion functions (`strtol`, `strtof`), Qt `QString`.
- **Integration role:** Feeds `GLSLParser::parse()` token stream and semantic values; updates `context.line`/`context.fileName` from `#` line markers.
- **Risks:** Comment tokens are not lexed explicitly; correctness relies on preprocessing stage removing/normalizing comments. Numeric conversions have no explicit overflow checks. Invalid chars only emit generic error token.
- **Study notes:** Token coverage is broad for legacy GLSL-style grammar; confirm token alignment with grammar (`glsl.g`) when adding operators/keywords.

### FILE: [sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl.g](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/src/tools/qlalr/examples/glsl/glsl.g)
- **Purpose:** qlalr grammar plus embedded C++ parser runtime for GLSL subset parsing.
- **Important symbols/configuration:** `%parser GLSLParserTable`, `%merged_output glsl.cpp`, `%start translation_unit`; large `%token` set; embedded `GLSLParser` with manual stacks (`sym_stack`, `state_stack`), interned string/type sets, `context` for diagnostics.
- **Dependencies:** qlalr-generated parse tables (`$table`, `t_action`, `nt_action`, `rule_*` arrays), QtCore (`QString`, `QSet`, `qDebug`), lexer include (`#include "glsl-lex.incl"`).
- **Integration role:** Core syntax engine: drives shift/reduce loop, executes grammar actions (track function names, register struct type names), and reports parse success/failure (`OK`/`KO`).
- **Risks:** Error recovery is marked TODO and effectively absent. `realloc` results are unchecked. Debug reduction printing is always active (no verbosity gate). Potential token mismatch: grammar uses `CARET` in one production while lexer returns `XOR_OP` for `^`.
- **Study notes:** Grammar intentionally marks several features as reserved/unsupported (e.g., switch/goto/pointers). Useful as a didactic parser example, not a full modern GLSL front-end.

