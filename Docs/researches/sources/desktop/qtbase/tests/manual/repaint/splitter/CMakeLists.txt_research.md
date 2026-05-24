# Research: sources/desktop/qtbase/tests/manual/repaint/splitter/CMakeLists.txt

Source group: `group-017274-eb7f72f59722`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/repaint/splitter/CMakeLists.txt`

**Purpose**
- Defines a Qt manual repaint test binary named `splitter` for CMake-based builds.

**Important symbols / configuration**
- `qt_internal_add_manual_test(splitter ...)`: Qt internal test macro for manual (non-automated) test targets.
- `GUI`: marks this as a GUI test target.
- `SOURCES`: `main.cpp` plus shared helper header `../shared/shared.h`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::Widgets`.

**Dependencies**
- Qt internal CMake infrastructure (the `qt_internal_add_manual_test` macro).
- Qt Widgets stack (`Qt::Gui`, `Qt::Widgets`).
- Shared local test helper from `tests/manual/repaint/shared/shared.h`.

**Integration role**
- Registers this test in the QtBase manual repaint test suite when using CMake/Ninja workflows.
- Mirrors the qmake `.pro` configuration for dual build-system compatibility.

**Risks**
- Uses an internal macro (`qt_internal_*`), so external/non-Qt-internal consumers cannot reuse this verbatim.
- Relative include path to shared header can be fragile if directory layout changes.

**Study notes**
- Compare with sibling manual repaint tests to understand standard Qt test-target conventions.
- Check `../shared/shared.h` for behavior of `StaticWidget`, since repaint behavior depends on it.

---

### FILE: `sources/desktop/qtbase/tests/manual/repaint/splitter/main.cpp`

**Purpose**
- Minimal manual GUI app to observe repaint behavior with a `QSplitter` containing two static widgets.

**Important symbols / configuration**
- `QApplication app(argc, argv);`: required event loop/application object for widgets.
- `QSplitter splitter;`: main container under test.
- `splitter.addWidget(new StaticWidget());` twice: two panes with shared test widget type.
- `splitter.resize(600, 400); splitter.show();`: fixed startup size and visibility.
- `return app.exec();`: enters GUI event loop for interactive/manual testing.

**Dependencies**
- Local helper: `../shared/shared.h` (defines `StaticWidget`).
- Qt headers: `QApplication`, `QSplitter` (and `QMainWindow` is included but unused).

**Integration role**
- Runtime entrypoint for the `splitter` manual test target.
- Exercises splitter painting/layout interactions in a simple, reproducible setup.

**Risks**
- Memory ownership relies on Qt parent-child ownership via `addWidget`; correct in Qt, but implicit.
- Unused include (`QMainWindow`) may indicate stale scaffold code.
- No assertions/logging: entirely manual verification, so regression detection is human-dependent.

**Study notes**
- Review `StaticWidget` paint/update implementation to know what repaint artifact this test is meant to expose.
- Manual test scenarios likely involve dragging splitter handle and watching redraw behavior.

---

### FILE: `sources/desktop/qtbase/tests/manual/repaint/splitter/splitter.pro`

**Purpose**
- qmake build recipe for the same manual `splitter` repaint test.

**Important symbols / configuration**
- `QT += widgets`: enables Widgets module (implicitly covers GUI usage in qmake context).
- `HEADERS += ../shared/shared.h`
- `SOURCES += main.cpp`

**Dependencies**
- qmake toolchain and Qt Widgets module.
- Same shared helper header as CMake target.

**Integration role**
- Legacy/parallel build-system definition; keeps this manual test buildable in qmake-based workflows.

**Risks**
- Potential drift versus CMake file if one is updated without the other.
- Relative path dependency to shared header has same layout-coupling risk.

**Study notes**
- Validate parity with CMake target during maintenance (sources/modules should stay aligned).
- In Qt migration contexts, this file may be transitional but still important for compatibility.

