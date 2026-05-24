# Research: sources/desktop/qtbase/tests/manual/dropfromzip/CMakeLists.txt

Source group: `group-017089-2f49bd81b6b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/dropfromzip/CMakeLists.txt`
- **Purpose**: Declares a Qt **manual test app** named `dropfromzip` for interactive drag-and-drop behavior validation.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(dropfromzip ...)`: registers this target under Qt’s manual test infrastructure.
  - `GUI`: marks it as a GUI/manual executable.
  - `SOURCES main.cpp`: single-source test.
  - `LIBRARIES Qt::Gui Qt::Widgets`: links only GUI/widget stack required by the reproducer.
- **Dependencies**: CMake + Qt internal test macros, `Qt::Gui`, `Qt::Widgets`.
- **Integration role**: Lightweight build entry that plugs this reproducer into `qtbase/tests/manual`; not part of automated CI-style unit tests.
- **Risks/limitations**:
  - Manual-only coverage; no automatic regression guard.
  - Scope is narrow to one scenario and one executable.
- **Study notes**:
  - This file confirms intent: a focused, intentionally minimal GUI repro harness rather than a general test suite.

### `sources/desktop/qtbase/tests/manual/dropfromzip/main.cpp`
- **Purpose**: Provides a manual reproducer for `QTBUG-126980` by inspecting MIME payload sizes when dragging files from an opened `.zip` in Windows Explorer.
- **Important symbols/config**:
  - `class DropArea : public QWidget`: central drop target widget.
  - `setAcceptDrops(true)`: enables drag/drop reception.
  - `dragEnterEvent(...) { e->acceptProposedAction(); }`: accepts incoming drags unconditionally.
  - `dropEvent(...)`:
    - Reads `QMimeData::formats()` and logs each format + byte size via `md->data(f)`.
    - Explicitly probes Windows MIME key  
      `application/x-qt-windows-mime;value="FileContents";index=0`
      and logs `FileContents index=0 : N bytes`.
  - `QPlainTextEdit *m_log`: on-screen log buffer.
  - `main(...)`: wraps widget in `QMainWindow`, titles it as QTBUG reproducer.
- **Dependencies**:
  - Qt Widgets app stack: `QApplication`, `QMainWindow`, `QWidget`, `QVBoxLayout`, `QLabel`, `QPlainTextEdit`.
  - DnD/event classes: `QDragEnterEvent`, `QDropEvent`, `QMimeData`.
- **Integration role**:
  - Manual diagnostics endpoint for Windows drag/drop MIME plumbing.
  - Verifies whether `FileContents index=0` is empty (bug present) vs non-empty (fix effective), matching in-code comment about `TYMED_HGLOBAL`/`IStream` behavior.
- **Risks/limitations**:
  - Platform-specific behavior (Windows Explorer ZIP virtual folder); limited value on other OSes.
  - Manual interaction required; no deterministic automated assertion.
  - Potentially heavy memory/logging if very large MIME payloads are dropped.
  - Accepts all drags without filtering, so unrelated drops can add noise.
- **Study notes**:
  - Best read as a debugging probe, not a production UX sample.
  - Key signal line for triage is the explicit `FileContents index=0` byte count.

