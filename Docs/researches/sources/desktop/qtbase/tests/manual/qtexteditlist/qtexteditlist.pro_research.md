# Research: sources/desktop/qtbase/tests/manual/qtexteditlist/qtexteditlist.pro

Source group: `group-017266-38206ad3af1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtexteditlist/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable `qtexteditlist` in the QtBase test tree.
- **Important symbols/config:** `qt_internal_add_manual_test`, target name `qtexteditlist`, `ENABLE_AUTOGEN_TOOLS uic`, sources `main.cpp`, `widget.cpp/.h/.ui`.
- **Dependencies:** Links `Qt::Gui` and `Qt::Widgets`; relies on Qt’s internal CMake test macros.
- **Integration role:** CMake build-system entry for running this UI regression/manual verification tool in modern Qt builds.
- **Risks:** Dual build-system maintenance (with `.pro`) can drift if source lists/options diverge.
- **Study notes:** Compare with `qtexteditlist.pro` to spot migration/back-compat patterns between qmake and CMake.

### `sources/desktop/qtbase/tests/manual/qtexteditlist/main.cpp`
- **Purpose:** Minimal GUI app bootstrap for manual test window.
- **Important symbols/config:** `QApplication`, `Widget`, `a.exec()` event loop.
- **Dependencies:** `widget.h`, Qt Widgets application runtime.
- **Integration role:** Entry point that instantiates and shows the manual test widget.
- **Risks:** None significant; standard Qt app lifecycle.
- **Study notes:** Confirms test behavior is driven entirely by `Widget` setup logic.

### `sources/desktop/qtbase/tests/manual/qtexteditlist/qtexteditlist.pro`
- **Purpose:** Legacy qmake project file for the same manual test; explicitly notes QTBUG-5111 verification intent.
- **Important symbols/config:** `QT += core gui widgets`, `TEMPLATE = app`, `TARGET = qtexteditlist`, source/header/form lists.
- **Dependencies:** qmake toolchain; Qt Core/Gui/Widgets modules.
- **Integration role:** Backward-compatible build path for environments still using qmake.
- **Risks:** Possible desync with CMake manifest over time.
- **Study notes:** Comment ties the test to a historical bug regression target (list rendering/format behavior).

### `sources/desktop/qtbase/tests/manual/qtexteditlist/widget.cpp`
- **Purpose:** Implements manual regression surface for text list formatting, indentation, and font-size behavior in `QTextEdit`.
- **Important symbols/config:** `ui->setupUi`, signal-slot connections from two `QSpinBox` controls, `QTextCursor` on `textEdit->document()`, repeated `QTextListFormat::setStyle/setIndent`, slots `setFontPointSize`, `setIndentWidth`.
- **Dependencies:** Generated `ui_widget.h`, `QTextEdit`/`QTextDocument`/`QTextCursor`/`QTextListFormat`, Qt signal-slot system.
- **Integration role:** Core scenario generator: seeds document with multiple list styles (disc, decimal, alpha), indent levels, and RTL examples (Hebrew aleph) to visually validate behavior.
- **Risks:** Uses old string-based `SIGNAL/SLOT` syntax (less compile-time safety); manual heap allocation of `QTextCursor` is unnecessary and could be simplified; typo-like content (`"indent 2 two"` under indent 1 block) may confuse expected-output reading.
- **Study notes:** `setFontPointSize` selects all then applies point size, making this a whole-document formatting probe; `indentWidth` testing is document-level via `QTextDocument::setIndentWidth`.

### `sources/desktop/qtbase/tests/manual/qtexteditlist/widget.h`
- **Purpose:** Declares test UI controller widget and slots used by spin boxes.
- **Important symbols/config:** `class Widget : public QWidget`, `Q_OBJECT`, slots `setFontPointSize(int)`, `setIndentWidth(int)`, members `Ui::Widget *ui`, `QTextCursor *textCursor`.
- **Dependencies:** `QWidget`, `QTextCursor`, generated `Ui::Widget` namespace/class.
- **Integration role:** Interface contract between UI form and behavior implementation.
- **Risks:** Raw-pointer ownership model (`ui`, `textCursor`) increases maintenance burden vs RAII/value members.
- **Study notes:** Slot signatures match spin box `valueChanged(int)` exactly, enabling direct connection.

### `sources/desktop/qtbase/tests/manual/qtexteditlist/widget.ui`
- **Purpose:** Qt Designer form defining manual test layout and controls.
- **Important symbols/config:** Vertical layout with `QTextEdit` plus two labeled `QSpinBox` controls (`spinBoxFontPointSize` default `10`, `spinBoxIndentWidth` default `40`).
- **Dependencies:** `uic` code generation (`ui_widget.h`), Qt Widgets form runtime.
- **Integration role:** Presents adjustable inputs that drive runtime formatting changes in `widget.cpp`.
- **Risks:** No min/max ranges configured on spin boxes; extreme values may produce odd rendering states during manual testing.
- **Study notes:** UI is intentionally simple and task-focused; no predefined signal connections in `.ui`, all wiring is done programmatically.

