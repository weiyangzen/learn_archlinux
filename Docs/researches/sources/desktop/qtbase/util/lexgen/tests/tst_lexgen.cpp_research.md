# Research: sources/desktop/qtbase/util/lexgen/tests/tst_lexgen.cpp

Source group: `group-017473-3b9426ee2d8b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/util/lexgen/tests/tests.pro`

**Purpose**
Defines the Qt Test target for lexgen unit/integration tests.

**Important symbols/config**
- `SOURCES += tst_lexgen.cpp`: single test translation unit.
- `TARGET = tst_lexgen`: output test binary name.
- `include(../lexgen.pri)`: pulls shared lexgen build settings.
- `QT = core testlib`: links Qt Core + Qt Test.
- `DEFINES += SRCDIR=\\\"$$PWD\\\"`: injects source dir path used by tests to find `testdata`.

**Dependencies**
- Qt qmake project system.
- `../lexgen.pri` for shared include/lib/compiler settings.
- Qt modules: `core`, `testlib`.

**Integration role**
- Build glue that connects the lexgen implementation test (`tst_lexgen.cpp`) into Qt’s autotest pipeline.

**Risks**
- `SRCDIR` path macro correctness is critical for file-based test discovery.
- Hidden coupling to `lexgen.pri`; changes there can silently alter test behavior.

**Study notes**
- If testdata lookup fails at runtime, inspect `SRCDIR` expansion first.
- This is qmake-era config; migration to CMake would need equivalent source-dir define behavior.

---

## FILE: `sources/desktop/qtbase/util/lexgen/tests/tst_lexgen.cpp`

**Purpose**
Comprehensive test suite for lexgen automata construction/conversion and end-to-end tokenization from rule files.

**Important symbols/configuration**
- `#define AUTOTEST` + `#include "../main.cpp"`: compiles production lexgen code directly into test TU (white-box style).
- `class tst_LexGen : public QObject` with Qt private slots for test cases.
- `Q_DECLARE_METATYPE(NFA); Q_DECLARE_METATYPE(DFA);`: enables Qt data-driven test transport of custom types.
- `QTEST_MAIN(tst_LexGen)`: standard Qt test entrypoint.
- Uses `SRCDIR` define to enumerate `testdata/*` directories dynamically.

**Key covered behavior**
- NFA primitives/combinators:
  - `createSingleInputNFA`, `createAlternatingNFA`, `createConcatenatingNFA`, `createOptionalNFA`.
  - Verifies state counts, initial/final indices, epsilon and symbol transition wiring.
- NFA->DFA conversion:
  - Data-driven cases (`simple concat`, `simple alternate`) in `nfa_toDFA_data`.
  - Structural transition equality checked in `nfa_toDFA`, with debug dumps on mismatch.
- End-to-end lexgen:
  - `loadConfig(ruleFile)`, `generateMachine(conf)`, `tokenize(dfa, input, &conf, &ok)`.
  - Compares produced `Symbol{token, lexem}` against expected `output` file lines (`token|lexem`).

**Dependencies**
- Qt Test APIs (`QTest`, `QFETCH`, `QCOMPARE`, `QVERIFY`), Qt I/O (`QFile`, `QDir`), Qt containers/strings.
- lexgen implementation symbols from `../main.cpp`: `NFA`, `DFA`, `Config`, `Symbol`, `loadConfig`, `generateMachine`, `tokenize`, `Epsilon`.
- External test assets under `testdata/<case>/{rules.lexgen,input,output}`.

**Integration role**
- Acts as both unit-level verification of automata internals and integration-level validation of lexer generation/tokenization behavior.
- Serves as regression safety net when changing regex/NFA/DFA/tokenization logic.

**Risks**
- Including `main.cpp` directly can create tight coupling and brittle compile/link behavior when implementation layout changes.
- DFA comparison checks transitions but not explicit accept-state metadata (if represented elsewhere).
- `nfa_toDFA_data` declares `NFA c` but does not use it (minor dead setup signal).
- Dynamic testdata directory enumeration may unintentionally pick up stray dirs.

**Study notes**
- Debug path in `nfa_toDFA()` (`nfa.debug()/dfa.debug()`) is useful for understanding state construction failures.
- `nfa_optional()` expectations encode epsilon-loop semantics worth confirming against intended regex optional behavior.
- End-to-end test format is simple and extensible: add a new folder under `testdata` to add a scenario.

