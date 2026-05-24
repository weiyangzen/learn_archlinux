# Research: sources/desktop/qtbase/examples/widgets/touch/CMakeLists.txt

Source group: `group-013690-7e7a51a6d8ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/touch/CMakeLists.txt`

**Purpose**
- Declares the CMake-side entry for the `widgets/touch` examples directory.
- Adds only one example target: `knobs`, and only when Qt Widgets is available.

**Important symbols / configuration**
- `if(NOT TARGET Qt6::Widgets) return() endif()`
  - Guards the directory so configuration exits early if the Widgets module target is unavailable.
- `qt_internal_add_example(knobs)`
  - Registers/builds the `knobs` example using Qt’s internal example macro.

**Dependencies**
- Hard dependency on `Qt6::Widgets` being present as a CMake target.
- Depends on Qt’s internal CMake API (`qt_internal_add_example`), provided by qtbase’s build system.

**Integration role**
- Acts as a thin dispatcher in the example tree: this folder contributes `knobs` to the overall examples build when module prerequisites are met.

**Risks**
- Silent skip behavior: if `Qt6::Widgets` is not found, this directory contributes nothing, which can be mistaken for misconfiguration unless logs are checked.
- Uses internal Qt macro naming; portability outside Qt’s own build context is limited.

**Study notes**
- This file is intentionally minimal; it encodes module gating + single-subdir registration only.
- Useful to compare with the qmake counterpart (`touch.pro`) for build-system parity.

---

### FILE: `sources/desktop/qtbase/examples/widgets/touch/touch.pro`

**Purpose**
- qmake-side project file for the same `widgets/touch` example group.
- Declares a subdirs template and includes `knobs` as the only child project.

**Important symbols / configuration**
- `requires(qtHaveModule(widgets))`
  - qmake gate: project is only valid when the `widgets` module exists.
- `TEMPLATE = subdirs`
  - Declares this as a container project, not a direct build target.
- `SUBDIRS = knobs`
  - Includes the `knobs` subproject.

**Dependencies**
- Requires Qt Widgets module in qmake feature checks.
- Depends on the `knobs` subproject existing and being buildable.

**Integration role**
- Mirrors the CMake file’s intent in qmake form: conditional inclusion of the touch example subtree with a single child.

**Risks**
- Same silent exclusion pattern as CMake: module absence causes this project to be skipped.
- If `knobs` subproject metadata changes or is removed, this aggregator becomes stale.

**Study notes**
- Clear one-to-one conceptual mapping with CMake:
  - `requires(qtHaveModule(widgets))` ↔ `if(NOT TARGET Qt6::Widgets) return()`
  - `SUBDIRS = knobs` ↔ `qt_internal_add_example(knobs)`

