# Research: sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/CMakeLists.txt

Source group: `group-017012-7dc563aa6358`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/benchmarks/widgets/graphicsview/CMakeLists.txt`

### Purpose
Top-level CMake entry for the `graphicsview` benchmark suite in Qt Widgets. It does not define targets directly; it composes benchmark coverage by delegating to subdirectories.

### Important Symbols / Configuration
- `add_subdirectory(functional)`
- `add_subdirectory(qgraphicsanchorlayout)`
- `add_subdirectory(qgraphicsitem)`
- `add_subdirectory(qgraphicslayout)`
- `add_subdirectory(qgraphicslinearlayout)`
- `add_subdirectory(qgraphicsscene)`
- `add_subdirectory(qgraphicsview)`
- `add_subdirectory(qgraphicswidget)`

These are the only active build directives in this file.

### Dependencies
- Build-time dependency on each listed subdirectory containing valid CMake logic.
- Implicit dependency on Qt’s benchmark/test infrastructure configured in parent scopes (not shown here).

### Integration Role
Acts as an aggregator node in the benchmark tree: when this directory is included by parent test CMake files, all listed Graphics View benchmark modules are pulled into the build graph.

### Risks
- Missing/renamed subdirectory will break configuration at CMake generation time.
- Benchmark coverage is tightly coupled to manual directory listing; new benchmark folders are excluded unless explicitly added.
- No local guards/conditions here, so platform- or feature-specific gating must happen in child `CMakeLists.txt` files.

### Study Notes
- This file is intentionally minimal and declarative.
- To trace actual benchmark targets, inspect each child directory’s `CMakeLists.txt`.
- Good first checkpoint when mapping benchmark scope for Qt Graphics View performance tests.

