# Research: sources/desktop/qtbase/examples/corelib/time/CMakeLists.txt

Source group: `group-013487-8ed4a191c7b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/corelib/time/CMakeLists.txt`

- **Purpose**
  - Defines build inclusion for the `corelib/time` example subtree in CMake-based Qt builds.
  - Conditionally enables the `calendarbackendplugin` example only when Widgets support is available.

- **Important symbols / configuration**
  - `QT_FEATURE_widgets`: feature gate checked via `if(...)`.
  - `qt_internal_add_example(calendarbackendplugin)`: Qt internal macro to register/build the example target.

- **Dependencies**
  - Build-system dependency on Qt’s internal CMake API (`qt_internal_add_example`).
  - Feature dependency on Widgets (`QT_FEATURE_widgets`), even though path is under `corelib/time`.

- **Integration role**
  - Acts as a thin dispatcher: it does not define targets directly beyond conditionally adding the sub-example.
  - Mirrors qmake-era conditional inclusion logic in modern CMake form.

- **Risks / gotchas**
  - If `QT_FEATURE_widgets` is off, this directory appears “empty” from build output perspective.
  - Uses internal Qt macro; portability outside Qt’s own build environment is limited.

- **Study notes**
  - Compare with neighboring example CMake files to see standard pattern for feature-gated examples.
  - Trace `qt_internal_add_example` definition in Qt build internals to understand generated targets/install behavior.

---

## FILE: `sources/desktop/qtbase/examples/corelib/time/time.pro`

- **Purpose**
  - qmake project file for the same example group, organizing child example directories.

- **Important symbols / configuration**
  - `TEMPLATE = subdirs`: this `.pro` is an aggregator, not a direct build target.
  - `CONFIG += no_docs_target`: excludes docs target generation for this project.
  - `qtHaveModule(widgets): SUBDIRS = calendarbackendplugin`: conditionally adds subproject when Widgets module exists.

- **Dependencies**
  - Depends on qmake function `qtHaveModule(...)`.
  - Depends on Qt Widgets module for including `calendarbackendplugin`.

- **Integration role**
  - Legacy/build-compat counterpart to the CMake file; keeps qmake-based builds aligned with CMake gating behavior.
  - Ensures identical conditional inclusion semantics across both build systems.

- **Risks / gotchas**
  - Divergence risk if CMake and qmake conditions are edited independently in future.
  - `no_docs_target` may hide missing docs integration issues if docs are expected elsewhere.

- **Study notes**
  - Useful migration reference: direct mapping is `qtHaveModule(widgets)` ↔ `QT_FEATURE_widgets`.
  - Check whether qmake support is still first-class in the repository branch to assess long-term relevance.

