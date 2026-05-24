# Research: sources/desktop/qtbase/examples/widgets/rhi/CMakeLists.txt

Source group: `group-013668-03813ba9b6c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/CMakeLists.txt`

### Purpose
Build-system entry point (CMake) for Qt Widgets RHI examples. It conditionally exposes two example subprojects only when `Qt6::Widgets` is available.

### Important Symbols / Configuration
- `if(NOT TARGET Qt6::Widgets) return()`: hard gate; avoids configuring these examples when Widgets module is absent.
- `qt_internal_add_example(simplerhiwidget)`
- `qt_internal_add_example(cuberhiwidget)`
  - Qt-internal macro calls that register/build each example target.

### Dependencies
- Requires Qt build context where `Qt6::Widgets` target exists.
- Depends on Qt’s internal CMake API (`qt_internal_add_example`), so this file is intended for Qt’s own superbuild/layout, not generic standalone CMake consumption.

### Integration Role
- Acts as the CMake-side aggregator for the `examples/widgets/rhi` folder.
- Mirrors the qmake subdir structure (`simplerhiwidget`, `cuberhiwidget`) for modern Qt6 CMake workflows.

### Risks / Caveats
- Silent skip behavior: if Widgets is missing, examples disappear without explicit warning.
- Internal macro usage may be unstable outside Qt’s internal build system conventions.

### Study Notes
- Compare with each subexample’s own `CMakeLists.txt` to see actual target properties and RHI usage.
- If porting externally, replace `qt_internal_add_example` with public CMake APIs (`add_executable`, `qt_add_executable`, `target_link_libraries`).

---

## FILE: `sources/desktop/qtbase/examples/widgets/rhi/rhi.pro`

### Purpose
Legacy qmake project aggregator for the same RHI widget examples, defining them as subdirectories.

### Important Symbols / Configuration
- `requires(qtHaveModule(widgets))`: qmake-time feature gate requiring Qt Widgets module.
- `TEMPLATE = subdirs`: declares this as a parent project that builds child projects.
- `SUBDIRS = simplerhiwidget \ cuberhiwidget`: ordered child example projects.

### Dependencies
- qmake toolchain and Qt feature test function `qtHaveModule`.
- Widgets module availability in the Qt build/install used by qmake.

### Integration Role
- qmake equivalent of the CMake aggregator; keeps dual build-system support for examples.
- Ensures both RHI widget demos are grouped and built together in qmake flows.

### Risks / Caveats
- Dual build metadata (CMake + qmake) can drift over time if one list changes and the other does not.
- As qmake is legacy in Qt6-era workflows, maintenance attention may be lower.

### Study Notes
- Cross-check subdir names against CMake file for parity (currently aligned).
- For migration analysis, treat this file as compatibility scaffolding; primary direction in Qt6 is CMake.

