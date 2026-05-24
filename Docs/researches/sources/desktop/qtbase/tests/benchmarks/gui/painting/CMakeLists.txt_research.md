# Research: sources/desktop/qtbase/tests/benchmarks/gui/painting/CMakeLists.txt

Source group: `group-016974-69dda38fc2b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/benchmarks/gui/painting/CMakeLists.txt`

### Purpose
Top-level CMake aggregator for Qt GUI painting benchmark tests. It selects which benchmark subdirectories are built as part of the `painting` benchmark suite.

### Important symbols / configuration
- `add_subdirectory(...)`:
  - Always included: `drawtexture`, `qcolor`, `qregion`, `qtransform`, `lancebench`
  - Conditionally included: `qpainter`, `qtbench`
- `if(TARGET Qt::Widgets)` gate:
  - Only enables widget-dependent benchmark folders when the `Qt::Widgets` target exists in the current build configuration.

### Dependencies
- Build-system dependency on CMake and an already-configured Qt build tree.
- Optional module dependency on `Qt::Widgets` for widget-based benchmark targets.
- Implicit dependency on each listed child directory containing valid CMake benchmark definitions.

### Integration role
- Acts as the routing/selection node for painting benchmarks in `qtbase/tests/benchmarks/gui`.
- Prevents invalid benchmark builds in non-Widgets configurations by gating `qpainter` and `qtbench`.

### Risks
- If subdirectory names drift from filesystem layout, configure-time failures occur.
- `Qt::Widgets` gate can hide benchmarks silently in minimal/headless builds, reducing coverage unless explicitly tracked.
- No explicit comments on why `lancebench` is unconditional; future maintainers may misclassify its module requirements.

### Study notes
- To understand benchmark coverage, inspect each child `CMakeLists.txt` and test sources.
- Verify where `Qt::Widgets` is declared to understand which CI/build profiles include `qpainter`/`qtbench`.
- Useful as an entry point for mapping benchmark matrix by Qt module availability.

