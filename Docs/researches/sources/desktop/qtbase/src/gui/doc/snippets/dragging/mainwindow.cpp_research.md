# Research: sources/desktop/qtbase/src/gui/doc/snippets/dragging/mainwindow.cpp

Source group: `group-014301-d1489b6061ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/dragging/images.qrc`

**Purpose**
- Qt Resource Collection (`.qrc`) for the dragging snippet demo.
- Embeds `images/file.png` into the binary under the resource system.

**Important symbols/configuration**
- `<RCC version="1.0">` and `<qresource>` define resource bundle metadata.
- `<file>images/file.png</file>` becomes accessible via `:/images/file.png`.

**Dependencies**
- Consumed by Qt’s resource compiler (`rcc`) during build.
- Runtime lookup depends on Qt resource system being linked/initialized.

**Integration role**
- Supplies the icon used by `MainWindow` (`iconPixmap.load(":/images/file.png")`).

**Risks**
- If this `.qrc` is not included in build inputs, runtime image load fails silently unless checked.
- Path mismatch between `.qrc` and code (`:/images/file.png`) breaks icon display.

**Study notes**
- This is minimal and intentionally snippet-sized; no prefixes/aliases are defined.

---

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/dragging/main.cpp`

**Purpose**
- Entry point for the snippet app; boots Qt event loop and shows `MainWindow`.

**Important symbols/configuration**
- `QApplication app(argc, argv);`
- Heap-allocated `MainWindow *window = new MainWindow;`
- `return app.exec();` starts GUI loop.

**Dependencies**
- `#include <QtGui>` and local `mainwindow.h`.
- Requires Qt Widgets stack at link/runtime due to `MainWindow`/`QApplication` usage.

**Integration role**
- Wires application lifecycle to the dragging demo window.

**Risks**
- Uses heap allocation without explicit delete; acceptable here because app lifetime owns window, but stylistically could be stack-allocated.

**Study notes**
- Typical Qt snippet structure; optimized for clarity over ownership modernity.

---

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/dragging/mainwindow.cpp`

**Purpose**
- Implements UI and drag initiation behavior for a drag-and-drop example.

**Important symbols/configuration**
- Constructor builds:
  - `QTextEdit *commentEdit` for user text payload.
  - `QLabel *iconLabel` with pixmap loaded from `:/images/file.png`.
  - `QGridLayout` with labels/editor/icon.
- Drag logic in `mousePressEvent(QMouseEvent *event)`:
  - Guard: left-click and click inside `iconLabel->geometry()`.
  - Creates `QDrag` + `QMimeData`.
  - `mimeData->setText(commentEdit->toPlainText())`.
  - `drag->setPixmap(iconPixmap)`.
  - Executes drag via `drag->exec()` and reports resulting `Qt::DropAction` in status bar.
- `//! [0]`, `//! [1]`, `//! [2]` markers are doc-snippet extraction anchors.

**Dependencies**
- Qt GUI/Widgets classes: `QMainWindow`, `QLabel`, `QTextEdit`, `QGridLayout`, `QDrag`, `QMimeData`, `QStatusBar`, `QMouseEvent`, `QPixmap`.
- Resource file must provide `:/images/file.png`.

**Integration role**
- Core behavior example showing how to package text into MIME data and start a drag with a custom pixmap.

**Risks**
- Drag hit-test uses `iconLabel->geometry().contains(event->pos())`; relies on coordinate space alignment between main window mouse event and child geometry.
- No check on `iconPixmap.load(...)` success; missing resource yields empty drag pixmap.
- MIME payload only sets plain text; external drop targets expecting URLs/files won’t receive them.

**Study notes**
- Demonstrates action-result handling (`Copy/Move/Link/Ignore`) as UX feedback pattern.
- Good canonical reference for minimal `QDrag` setup.

---

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/dragging/mainwindow.h`

**Purpose**
- Declares `MainWindow` API/state for the dragging example.

**Important symbols/configuration**
- `class MainWindow : public QMainWindow`
- `Q_OBJECT` enabled.
- Overrides `void mousePressEvent(QMouseEvent *event)`.
- Private members:
  - `QLabel *iconLabel`
  - `QLineEdit *nameEdit`
  - `QPixmap iconPixmap`
  - `QPoint dragStartPosition`
  - `QTextEdit *commentEdit`

**Dependencies**
- Includes `QMainWindow`, `QPixmap`, `QPoint`.
- Forward declarations for `QLabel`, `QLineEdit`, `QMouseEvent`, `QTextEdit`.

**Integration role**
- Defines the state consumed by constructor and drag handler implementation.

**Risks**
- `nameEdit` and `dragStartPosition` are declared but not used in provided `.cpp`; can mislead readers or indicate stale snippet evolution.
- Pointer members rely on Qt parent ownership patterns; safe in this design but implicit.

**Study notes**
- Header appears shared/trimmed from a broader tutorial variant; unused fields suggest historical artifact.

