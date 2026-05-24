# Research: sources/desktop/qtbase/src/tools/qlalr/cppgenerator.cpp

Source group: `group-014728-0c905023e391`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/tools/qlalr/CMakeLists.txt`
- **Purpose:** Declares the `qlalr` Qt host tool target and its source set.
- **Important symbols/config:** `qt_internal_add_tool`, `TARGET_DESCRIPTION`, `INSTALL_DIR`, `TOOLS_TARGET Core`, Qt hardening defines (`QT_NO_FOREACH`, `QT_NO_QPAIR`, etc.), links to `Qt::Core` and `Qt::CorePrivate`.
- **Dependencies:** Qt internal CMake APIs plus all listed local `.cpp/.h` files.
- **Integration role:** Build-system entrypoint for compiling/installing the parser generator executable.
- **Risks:** Reliance on internal Qt APIs (`qt_internal_*`, `CorePrivate`) can be sensitive to Qt build-system refactors.
- **Study notes:** Start here when tracking build flags or adding/removing tool sources.

### `sources/desktop/qtbase/src/tools/qlalr/compress.cpp`
- **Purpose:** Implements sparse table compression used for parser action/goto arrays.
- **Important symbols/config:** `Compress::operator()`, `UncompressedRow`, `_Fit`, `_PerfectMatch`, `index/info/check` outputs, `QLALR_NO_CHECK_SORTED_TABLE`.
- **Dependencies:** Qt containers (`QList`), STL algorithms (`sort`, `search`, `count`, `distance`).
- **Integration role:** Called by `CppGenerator` to reduce table footprint before code emission.
- **Risks:** Complex overlap/conflict logic is correctness-critical; sentinel initialization (`-999999`) and index math can hide boundary bugs.
- **Study notes:** Validate invariants by enabling disabled debug/assert blocks when modifying compression behavior.

### `sources/desktop/qtbase/src/tools/qlalr/compress.h`
- **Purpose:** Defines compression interface and result buffers.
- **Important symbols/config:** `Compress` class, `operator()(int *table, int row_count, int column_count)`, public `QList<int> index/info/check`.
- **Dependencies:** `QtCore/qlist.h`.
- **Integration role:** Shared utility object embedded in `CppGenerator`.
- **Risks:** Public mutable members expose internal state directly; misuse can occur if reused across phases incorrectly.
- **Study notes:** Treat as write-once-per-run artifact holder.

### `sources/desktop/qtbase/src/tools/qlalr/cppgenerator.cpp`
- **Purpose:** Builds LALR action/goto tables, resolves conflicts, compresses tables, writes generated parser C++ files.
- **Important symbols/config:** `CppGenerator::operator()`, conflict counters, precedence/associativity resolution (`Grammar::TokenInfo`), `warnings_are_errors`, include-guard helpers, `generateDecl/generateImpl`.
- **Dependencies:** `lalr.h`, `recognizer.h`, Qt I/O/types (`QFile`, `QTextStream`, `QBitArray`, `QMap`), `Compress`.
- **Integration role:** Main codegen backend between automaton construction and emitted parser sources.
- **Risks:** Conflict resolution semantics are central; wrong precedence handling changes parser behavior. Uses `exit(2)` paths (hard process termination). Output format stability matters for downstream header tests.
- **Study notes:** If parser behavior changes, inspect conflict branches first, then default-reduce pruning and goto-default optimization.

### `sources/desktop/qtbase/src/tools/qlalr/cppgenerator.h`
- **Purpose:** Declares parser code generator state/options.
- **Important symbols/config:** flags `debug_info`, `use_pragma_once`, `copyright`, `warnings_are_errors`; members `compressed_action`, `compressed_goto`, `defgoto`.
- **Dependencies:** `lalr.h`, `compress.h`, forward refs to `Recognizer/Grammar/Automaton`.
- **Integration role:** Configuration/control surface used by `main.cpp`.
- **Risks:** State-heavy instance; must be initialized and invoked in correct order.
- **Study notes:** Good map of tunables exposed via CLI.

### `sources/desktop/qtbase/src/tools/qlalr/dotgraph.cpp`
- **Purpose:** Emits Graphviz DOT for includes graph and LR automaton transitions.
- **Important symbols/config:** `DotGraph::operator()`, color encoding (terminals blue, non-terminals red).
- **Dependencies:** `lalr.h`, `QTextStream`.
- **Integration role:** Debug/inspection output path for `--dot`.
- **Risks:** Mostly diagnostic; large grammars can produce very large graphs.
- **Study notes:** Useful for understanding follow/includes propagation structure visually.

### `sources/desktop/qtbase/src/tools/qlalr/dotgraph.h`
- **Purpose:** DOT generator declaration.
- **Important symbols/config:** `DotGraph(QTextStream&)`, `operator()(Automaton*)`.
- **Dependencies:** Qt forward-declare `QTextStream`, `Automaton` forward declaration.
- **Integration role:** Lightweight interface used only from CLI flow.
- **Risks:** None beyond output scaling.
- **Study notes:** Minimal wrapper; logic is fully in `.cpp`.

### `sources/desktop/qtbase/src/tools/qlalr/generate.sh`
- **Purpose:** Regenerates qlalr-generated sources (notably recognizer/grammar tables) in Qt tree.
- **Important symbols/config:** hardcoded `cd src/tools/qlalr`, invokes `qlalr --qt --no-debug --no-lines --use-pragma-once lalr.g`.
- **Dependencies:** Bash, `qlalr` executable in `PATH`, expected qtbase source layout.
- **Integration role:** Maintenance script for reproducible regeneration.
- **Risks:** Environment-sensitive (`PATH`, working directory assumptions).
- **Study notes:** Use this instead of manual regeneration to keep generated files consistent.

### `sources/desktop/qtbase/src/tools/qlalr/grammar.cpp`
- **Purpose:** Generated parser table implementation for parsing `.g` grammar specs.
- **Important symbols/config:** static arrays `spell/lhs/rhs/action_* /goto_default`.
- **Dependencies:** `grammar_p.h`, Qt namespace macros.
- **Integration role:** Runtime table backend for `Recognizer`.
- **Risks:** Generated artifact; manual edits are lost and can desync from `lalr.g`.
- **Study notes:** Diagnose runtime parse behavior by inspecting table constants, but fix source in `lalr.g` + regenerate.

### `sources/desktop/qtbase/src/tools/qlalr/grammar_p.h`
- **Purpose:** Generated parser table declaration/API for recognizer engine.
- **Important symbols/config:** token enum values, parser constants (`ACCEPT_STATE`, counts, offsets), inline `nt_action`/`t_action`.
- **Dependencies:** Qt global header/macros.
- **Integration role:** Base class contract consumed by `Recognizer`.
- **Risks:** Tight coupling to generated `grammar.cpp` array layout and offsets.
- **Study notes:** First place to confirm token IDs/offset calculations when debugging scanner-parser mismatch.

### `sources/desktop/qtbase/src/tools/qlalr/lalr.cpp`
- **Purpose:** Core LALR(1) construction logic: grammar utilities, closure/state interning, nullables, reads/includes digraphs, lookbacks/lookaheads, default reductions.
- **Important symbols/config:** `Grammar`, `Automaton`, Tarjan-like DFS in `visitReadNode/visitIncludeNode`, debug-disable macros (`QLALR_NO_DEBUG_*`), stream helpers `qerr/qout`.
- **Dependencies:** `lalr.h`, Qt containers (`QMap`, `QStack`), STL algorithms/lists/sets.
- **Integration role:** Semantic engine that turns parsed grammar into automaton consumed by code generation and reports.
- **Risks:** Algorithmic correctness and graph fixed-point propagation are delicate; static node repositories in templates can retain global state if reused unexpectedly.
- **Study notes:** For parser generation bugs, trace pipeline order in `Automaton::build()` and inspect each phase’s invariants.

### `sources/desktop/qtbase/src/tools/qlalr/lalr.g`
- **Purpose:** Source grammar/spec driving generation of `recognizer.*` and parser tables for qlalr input files.
- **Important symbols/config:** `%token` declarations, `%start Specification`, embedded declaration/implementation code blocks, semantic actions updating `Grammar`.
- **Dependencies:** qlalr meta-syntax and runtime symbols (`Grammar`, `Rule`, scanner helpers).
- **Integration role:** Single source of truth for recognizer parser structure and reduction actions.
- **Risks:** Edits require regeneration; embedded C++ action code is tightly coupled to runtime classes.
- **Study notes:** Modify behavior here (not generated outputs), then run `generate.sh`.

### `sources/desktop/qtbase/src/tools/qlalr/lalr.h`
- **Purpose:** Main type/model declarations for grammar, items, states, digraph nodes, and automaton APIs.
- **Important symbols/config:** typedef graph (`Name`, `RulePointer`, `StatePointer`), `Node<_Tp>` template repository, `Grammar` fields, `Automaton` phase methods.
- **Dependencies:** Qt containers/types plus STL containers.
- **Integration role:** Shared contract across parser construction, reporting, and code generation modules.
- **Risks:** Iterator-based identity model (`std::list` iterators used as keys) requires careful lifetime stability assumptions.
- **Study notes:** Essential reference for understanding data ownership and pointer/iterator semantics.

### `sources/desktop/qtbase/src/tools/qlalr/main.cpp`
- **Purpose:** CLI entrypoint orchestrating parse -> automaton build -> code generation/report/dot output.
- **Important symbols/config:** options (`--dot`, `--no-debug`, `--no-lines`, `--use-pragma-once`, `--qt`, `--exit-on-warn`), `help_me()`, `Recognizer::expand`.
- **Dependencies:** all major components (`lalr`, `recognizer`, `cppgenerator`, `parsetable`, `dotgraph`) and Qt app/args APIs.
- **Integration role:** Top-level control flow and option plumbing.
- **Risks:** Uses `exit()` in several paths; behavior differences depend on option combinations.
- **Study notes:** Best map of end-to-end execution order.

### `sources/desktop/qtbase/src/tools/qlalr/parsetable.cpp`
- **Purpose:** Emits human-readable parser state/action report.
- **Important symbols/config:** lists rules, kernel items, shift/reduce/goto actions, `$default` reductions.
- **Dependencies:** `lalr.h`, `QTextStream`.
- **Integration role:** `--verbose` diagnostics for grammar debugging.
- **Risks:** Diagnostic-only; correctness depends on underlying automaton/lookahead maps.
- **Study notes:** Use alongside `--dot` for complementary structural vs textual debugging.

### `sources/desktop/qtbase/src/tools/qlalr/parsetable.h`
- **Purpose:** Parse table report generator declaration.
- **Important symbols/config:** `ParseTable(QTextStream&)`, `operator()(Automaton*)`.
- **Dependencies:** Qt forward declarations.
- **Integration role:** Simple interface used by `main.cpp`.
- **Risks:** Minimal.
- **Study notes:** No hidden behavior beyond `.cpp`.

### `sources/desktop/qtbase/src/tools/qlalr/recognizer.cpp`
- **Purpose:** Generated recognizer/scanner/parser for qlalr grammar definition files.
- **Important symbols/config:** scanner `nextToken()`, parser loop using `t_action/nt_action`, reduction `switch` actions populating `Grammar`.
- **Dependencies:** `recognizer.h`, generated `grammar_p.h` tables, Qt I/O/strings.
- **Integration role:** Front-end parser that converts `.g` files into in-memory `Grammar` model consumed by LALR builder.
- **Risks:** Generated and table-coupled; manual edits can be overwritten. Notable divergence from template (`text += ""_L1` in `/. ... ./` scanning fallback) is suspicious and worth verifying.
- **Study notes:** When parse errors appear, inspect tokenization branches first, then reduction cases mapping.

### `sources/desktop/qtbase/src/tools/qlalr/recognizer.h`
- **Purpose:** Recognizer class declaration and scanner/parser state layout.
- **Important symbols/config:** inherits protected `grammar` table class, stack management (`sym_stack`, `state_stack`), `expand()` template substitution hooks.
- **Dependencies:** `grammar_p.h`, `lalr.h`, Qt string/file/stream APIs.
- **Integration role:** Interface used by `main.cpp` and backing parser for `.g` ingestion.
- **Risks:** Manual memory management for `state_stack` (`malloc/realloc/free`) must stay consistent.
- **Study notes:** Useful for understanding runtime state machine fields and substitution variables (`$start`, `$table`, `$rule_number`).

