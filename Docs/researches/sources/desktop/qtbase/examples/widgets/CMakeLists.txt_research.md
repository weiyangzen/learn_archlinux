# Research: sources/desktop/qtbase/examples/widgets/CMakeLists.txt

Source group: `group-013591-4f29803dade3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/CMakeLists.txt`

**Purpose**
- Top-level CMake dispatcher for Qt Widgets examples in `qtbase/examples/widgets`.
- Includes example subdirectories conditionally based on available module/features.

**Important symbols/configuration**
- `if(NOT TARGET Qt6::Widgets) return()`: hard gate; nothing builds if Widgets target is unavailable.
- Feature gates:
  - `if(QT_FEATURE_animation) add_subdirectory(animation)`
  - `if(QT_FEATURE_draganddrop) add_subdirectory(draganddrop)`
  - `if(QT_FEATURE_cursor) add_subdirectory(mainwindows)`
- Unconditional inclusion of most categories (`desktop`, `dialogs`, `graphicsview`, etc.).
- `qt_internal_add_example(gallery)`: uses Qt’s internal helper macro instead of plain `add_subdirectory`.

**Dependencies**
- Requires Qt 6 CMake package/targets, especially `Qt6::Widgets`.
- Relies on Qt feature variables (`QT_FEATURE_*`) being defined by Qt build configuration.

**Integration role**
- Acts as the CMake-side canonical index for Widgets example groups.
- Mirrors legacy qmake subdir layout while adapting to CMake idioms and feature checks.

**Risks**
- Divergence risk vs `widgets.pro` if subdir lists/feature conditions drift.
- Mixed inclusion style (`qt_internal_add_example(gallery)` vs `add_subdirectory`) may hide special handling differences for `gallery`.

**Study notes**
- Compare with `widgets.pro` to verify parity of conditional logic and subdir coverage.
- Track why `gallery` is handled by internal macro (likely special example registration behavior).

---

## `sources/desktop/qtbase/examples/widgets/widgets.pro`

**Purpose**
- Legacy qmake `subdirs` project file for building Widgets examples as a grouped project.

**Important symbols/configuration**
- `requires(qtHaveModule(widgets))`: build gate equivalent to CMake’s Widgets target check.
- `TEMPLATE = subdirs`: declares aggregator project.
- `CONFIG += no_docs_target`: excludes docs target generation for this project.
- `SUBDIRS = ...`: explicit list of example categories.
- Conditional removals:
  - `contains(DEFINES, QT_NO_CURSOR): SUBDIRS -= mainwindows`
  - `!qtConfig(draganddrop): SUBDIRS -= draganddrop`
  - `!qtConfig(animation): SUBDIRS -= animation`

**Dependencies**
- qmake environment with Qt module/config introspection (`qtHaveModule`, `qtConfig`).
- Compile-time defines (`DEFINES`) affect included subprojects.

**Integration role**
- qmake-era counterpart to CMake example orchestration.
- Provides compatibility for environments still using qmake project traversal.

**Risks**
- Conditional semantics differ slightly from CMake representation (`QT_NO_CURSOR` define vs `QT_FEATURE_cursor`), potential mismatch edge cases.
- Maintaining both qmake and CMake lists increases synchronization overhead.

**Study notes**
- Useful parity check target when auditing migration from qmake to CMake in Qt examples.
- Confirm whether any subdir behavior differs due to qmake define-based gating versus CMake feature-variable gating.

