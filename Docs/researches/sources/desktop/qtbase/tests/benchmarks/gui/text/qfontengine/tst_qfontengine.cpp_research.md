# Research: sources/desktop/qtbase/tests/benchmarks/gui/text/qfontengine/tst_qfontengine.cpp

Source group: `group-016984-c2e380930a49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qfontengine/CMakeLists.txt`

- **Purpose**
  - Defines the `tst_bench_QFontEngine` benchmark target for Qt font engine performance tests.

- **Important symbols/configuration**
  - `qt_internal_add_benchmark(tst_bench_QFontEngine ...)`: registers a Qt benchmark executable.
  - `SOURCES` mixes:
    - shared logic from auto test: `../../../../auto/gui/text/qfontengine/tst_qfontengine.cpp`
    - benchmark-specific file: `tst_qfontengine.cpp`
  - `DEFINES QFONTENGINE_BENCHMARK`: compile-time switch likely enabling benchmark-specific paths in shared test code.
  - Links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`.

- **Dependencies**
  - Public GUI APIs (`Qt::Gui`) and private internals (`Qt::GuiPrivate`), plus Qt test/benchmark framework (`Qt::Test`).

- **Integration role**
  - Reuses existing auto-test source while layering benchmark behavior, reducing duplication and keeping coverage aligned with functional test data.

- **Risks**
  - Reliance on `Qt::GuiPrivate` ties the benchmark to private APIs that can change across Qt versions.
  - Shared-source inclusion means benchmark behavior may shift when auto-test internals change.

- **Study notes**
  - Check the shared auto test file for macro-guarded sections controlled by `QFONTENGINE_BENCHMARK`.
  - Build/runner behavior is standard Qt benchmark plumbing via `Qt::Test`.

---

### FILE: `sources/desktop/qtbase/tests/benchmarks/gui/text/qfontengine/tst_qfontengine.cpp`

- **Purpose**
  - Adds benchmark implementations for core `QFontEngine` lookup operations using the shared `tst_QFontEngine` test scaffold.

- **Important symbols/configuration**
  - `#define QFONTENGINE_COMMON` then `#include "../../../../auto/gui/text/qfontengine/tst_qfontengine.cpp"`: inlines shared test definitions into this TU, controlled by macros.
  - Benchmark slots:
    - `glyphCount()`
    - `glyphIndex()`
    - `glyphName()`
    - `findGlyph()`
  - Common pattern:
    - `QFETCH(const Candidate, candidate);`
    - `candidate.isFontAvailable()` guard with `QSKIP`
    - obtain `fontEngine = candidate.fontEngine()`
    - time operation with `QBENCHMARK { ... }`

- **Dependencies**
  - `Candidate` type and `tst_QFontEngine` class come from the included shared source.
  - Qt Test macros (`QFETCH`, `QSKIP`, `QBENCHMARK`) and private font engine methods (`glyphCount`, `glyphIndex`, `glyphName`, `findGlyph`).

- **Integration role**
  - Uses the same data-driven candidate matrix as functional tests, but measures performance of glyph-counting and glyph-mapping primitives.

- **Risks**
  - Font availability is environment-dependent; many cases may skip, reducing benchmark comparability across machines/CI.
  - Benchmarks target private engine APIs; signature/behavior drift can silently invalidate historical perf baselines.
  - Since data/setup lives in included shared code, hidden fixture changes can affect measurements.

- **Study notes**
  - To interpret results, inspect the shared auto test file for how `Candidate` chooses font, code point (`ucs4`), expected glyph index, and glyph names.
  - Setup is intentionally outside `QBENCHMARK` blocks (e.g., `glyphName` prefetch in `findGlyph`) to isolate measured call cost.

