# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/CMakeLists.txt

Source group: `group-017014-44b25cb987d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/CMakeLists.txt`

**Purpose**
- Defines the `tst_GraphicsViewBenchmark` benchmark target and packages all runtime assets (themes, avatars, contact name data) into Qt resources.

**Important symbols / configuration**
- `qt_internal_add_benchmark(tst_GraphicsViewBenchmark ...)`:
  - Registers benchmark binary with `main.cpp` plus a large widget stack (`SimpleList`, `ItemRecyclingList`, `MainView`, theme/model/scroll components).
  - Includes `widgets/` headers directly.
- Linked libs:
  - Required: `Qt::Gui`, `Qt::Svg`, `Qt::Test`.
  - Conditional: `Qt::OpenGL`, `Qt::OpenGLWidgets` when `TARGET Qt::OpenGL` exists.
- Resource bundles:
  - `GraphicsViewBenchmark` under prefix `/themes/blue`.
  - `GraphicsViewBenchmark1` under prefix `/themes/lime`.
  - `GraphicsViewBenchmark2` under prefix `/avatars`.
  - `GraphicsViewBenchmark3` under prefix `/contact`.
- Extensive `QT_RESOURCE_ALIAS` mapping normalizes theme-specific filenames to stable logical names (`background.svg`, `topbar.svg`, etc.).

**Dependencies**
- Build-time dependency on Qt internal CMake helpers (`qt_internal_add_benchmark`, `qt_internal_add_resource`, `qt_internal_extend_target`).
- Runtime dependency on embedded SVG/PNG/TXT resources via Qt resource system paths.

**Integration role**
- Acts as the build and asset manifest for the benchmark suite used by `main.cpp`.
- Enables theme switching and dummy data generation without filesystem I/O by embedding all assets in the executable.

**Risks / caveats**
- Alias-heavy resource setup is fragile: wrong alias or missing file silently breaks theme asset lookup semantics.
- Duplicate alias setup for some blue status icons appears intentional for later resource group composition, but increases maintenance error risk.
- Filename spelling `horisontal` is preserved in paths; accidental “horizontal” renames would break resource inclusion.

**Study notes**
- To trace rendering/theme behavior, map runtime resource lookups in `theme.*` and related widget code against these prefixes.
- OpenGL behavior is compile-time optional; benchmark comparability may differ by build configuration.

---

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/functional/GraphicsViewBenchmark/main.cpp`

**Purpose**
- Implements a QtTest benchmark harness for Graphics View list UI performance across creation, mutation, deletion, theme switch, repaint/update, and scrolling scenarios.

**Important symbols / configuration**
- `class tst_GraphicsViewBenchmark`:
  - Core benchmark object with state caching (`currentListSize`, `currentListType`) to avoid unnecessary reconstruction between rows.
- Enums:
  - `ListType { Simple, Recycling, None }`.
  - `ScrollStep { Slow=2, Normal=8, Fast=64 }`.
- Key helpers:
  - `newSimpleListItem`, `newRecyclingListItem`: build fully themed list items.
  - `fillList(...)`: polymorphic population for `SimpleList` or `ItemRecyclingList`.
  - `ensure*` methods: enforce preconditions (theme, rotation, cache, render mode) with stabilization waits.
- Benchmarks:
  - `createAndFillList`, `add100ItemsToBeginningOfList`, `remove100ItemsFromBeginningOfList`, `deleteList`, `themeChange`, `update`, `scroll`.
  - Data-driven permutations generated via `QTest::newRow` and nested loops.
- Modes:
  - Benchmark mode: `QTest::qExec`.
  - Manual mode (`Settings::ManualTest`): launches interactive view with command-line-driven options.

**Dependencies**
- Qt modules: QtTest framework, Graphics/View stack, event loop/timers, pixmap cache.
- Internal project classes: `MainView`, `Theme`, `Settings/commandline`, list and item widgets, `DummyDataGenerator`.
- Resource dependency is indirect: theme/list items rely on resources embedded by CMake.

**Integration role**
- Entry point for the benchmark binary configured in CMake.
- Bridges command-line settings to either automated microbench runs or manual exploratory rendering.
- Exercises list implementations under controlled visual/state permutations for regression and performance tracking.

**Risks / caveats**
- Benchmark stability relies on fixed `qWait` delays and event-loop timeouts (4s); timing noise can still occur across environments.
- Large test matrix (`update`/`scroll`) can significantly increase runtime.
- `qFatal` on internal invariant mismatch makes failures abrupt but helps catch hidden state drift.
- Uses old SIGNAL/SLOT macro style; functional but less type-safe than newer connect syntax.
- Duplicate include of `"simplelist.h"` is harmless but untidy.

**Study notes**
- For performance interpretation, separate setup-time costs (`ensure*`) from measured QBENCHMARK blocks.
- Compare `SimpleList` vs `ItemRecyclingList` rows to understand recycling strategy gains/tradeoffs.
- `ensureSubtreeCache` + `QPixmapCache::clear()` indicates cache-effect isolation attempts; inspect related widget cache code when investigating anomalies.

