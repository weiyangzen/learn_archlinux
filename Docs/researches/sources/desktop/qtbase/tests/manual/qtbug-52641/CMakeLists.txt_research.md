# Research: sources/desktop/qtbase/tests/manual/qtbug-52641/CMakeLists.txt

Source group: `group-017263-8f2fce61f5cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/qtbug-52641/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test executable `qtbug-52641` in the CMake build system.

**Important symbols/configuration**
- `qt_internal_add_manual_test(qtbug-52641 ...)`: marks this as a manual (non-automated) test target.
- `GUI`: indicates GUI test category/requirements.
- `SOURCES`: `main.cpp`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::Widgets`.

**Dependencies**
- Build-time Qt CMake internals/macros.
- Runtime dependencies implied by linked modules: GUI stack and widget dialogs.

**Integration role**
- Integrates this repro/check program into `qtbase/tests/manual`, so developers can build/run it when investigating QTBUG-52641 behavior.

**Risks**
- Manual test registration means no CI-style automatic pass/fail coverage unless separately scripted.

**Study notes**
- Compare with `.pro` file to understand dual build-system support (CMake + qmake legacy).

---

## FILE: `sources/desktop/qtbase/tests/manual/qtbug-52641/main.cpp`

**Purpose**
- Minimal GUI repro app that writes a 2-page PDF to test miter-limit handling in PDF output/viewers (context: QTBUG-52641).

**Important symbols/configuration**
- `QFileDialog::getSaveFileName(...)`: interactive output path selection.
- `QPdfWriter writer(filepath)`: PDF generator backend.
- `writer.setPageSize(QPageSize::A4)` and `writer.setResolution(300)`: output format controls.
- `QPainterPath path`: nontrivial polyline shape with sharp joins.
- `QPen` settings:
  - `setWidth(30)`
  - `setJoinStyle(Qt::MiterJoin)`
  - first page `setMiterLimit(6.0)` (expected always visible black path)
  - second page `setMiterLimit(0.6)` + red color (tests low miter-limit encoding/viewer behavior)
- `writer.newPage()`: separates control/test cases across pages.
- Inline comments explicitly document expected viewer outcomes and known broken-viewer failure mode.

**Dependencies**
- Qt classes: `QApplication`, `QFileDialog`, `QPdfWriter`, `QPainter`, `QPainterPath`, `QPen`, `QPageSize`.
- Requires GUI environment and user interaction.

**Integration role**
- Serves as the executable payload for the manual test target.
- Lets developers validate whether Qt emits robust PDF content for edge-case pen miter limits and whether third-party viewers misrender.

**Risks**
- Not deterministic for automation (file dialog, human inspection).
- Outcome depends on external PDF viewer correctness; false alarms possible from viewer bugs.
- Uses fixed geometry and settings; may not cover broader PDF stroke edge cases.

**Study notes**
- Core hypothesis to verify: whether sub-1.0 miter limit values in emitted PDF trigger rendering dropouts in some viewers.
- Useful to inspect generated PDF operators if tracing root-cause beyond visual validation.

---

## FILE: `sources/desktop/qtbase/tests/manual/qtbug-52641/qtbug-52641.pro`

**Purpose**
- qmake project definition for the same manual test app.

**Important symbols/configuration**
- `TARGET = qtbug-52641`
- `TEMPLATE = app`
- `QT = core gui widgets`
- `SOURCES = main.cpp`

**Dependencies**
- qmake toolchain and Qt modules `core`, `gui`, `widgets`.

**Integration role**
- Legacy/alternate build-system entrypoint paralleling `CMakeLists.txt`, supporting environments still using qmake in Qt test workflows.

**Risks**
- Potential drift between qmake and CMake configs over time (module/link mismatches if only one file is updated).

**Study notes**
- Keep parity checks between `.pro` and CMake file as part of maintenance for dual-build support.

