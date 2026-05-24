# Research: sources/desktop/qtbase/tests/manual/qtextcursorinsert/CMakeLists.txt

Source group: `group-017265-993c35aaf54c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtextcursorinsert/CMakeLists.txt`
- **Purpose:** Declares a Qt manual test target `qtextcursorinsert` for interactive testing of text insertion behavior.
- **Important symbols/config:** `qt_internal_add_manual_test`, `GUI`, sources (`main.cpp`, `widget.cpp/.h/.ui`), `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies:** Links `Qt::Gui` and `Qt::Widgets`; relies on Qt internal CMake macros used in `qtbase` tests.
- **Integration role:** Build-system entry point that turns this folder into an executable manual test in the Qt test suite.
- **Risks:** Manual test only, so behavior regressions may not be CI-detected unless someone runs it.
- **Study notes:** `uic` autogen indicates UI wiring is largely via `widget.ui` + auto-connected slots.

### `sources/desktop/qtbase/tests/manual/qtextcursorinsert/main.cpp`
- **Purpose:** Minimal GUI app bootstrap for the manual test.
- **Important symbols/config:** `QApplication`, `Widget w`, `w.show()`, `a.exec()`.
- **Dependencies:** `widget.h`, Qt Widgets application runtime.
- **Integration role:** Starts the event loop and hosts the interactive test widget.
- **Risks:** None significant; standard Qt entrypoint.
- **Study notes:** No CLI parsing or test harness logic here; all behavior lives in `Widget`.

### `sources/desktop/qtbase/tests/manual/qtextcursorinsert/widget.cpp`
- **Purpose:** Implements the manual test logic for inserting Markdown/HTML/plain text into `QTextEdit`, inspecting list/block state, and saving output in multiple formats.
- **Important symbols/config:**
  - Seed dataset `m_texts` with list-focused samples (HTML ordered lists, Markdown lists, checkboxes, edge variants like `start="0"` and mixed markers).
  - Slot handlers: `on_insertMarkdownButton_clicked`, `on_insertHtmlButton_clicked`, `on_insertPlainButton_clicked`.
  - Cursor/block controls: `newBlockBeforeCB`, `moveToBeginningRB`, `moveToEndRB`, `defaultBlockFormatCB`.
  - Live introspection: `on_textEdit_cursorPositionChanged` uses `QTextBlock`, `QTextList`, `QTextListFormat` (`style`, `start`, `itemNumber`).
  - Save pipeline: `QFileDialog` MIME filters for Markdown/HTML/plain/ODF, ODF written via `QTextDocumentWriter` + `QBuffer`.
  - Shortcuts: `QKeySequence::Save` and `QKeySequence::Quit`.
- **Dependencies:** `ui_widget.h` (uic output), `QTextEdit` document model APIs, `QFileDialog`, `QShortcut`, `QTextDocumentWriter`, `QBuffer`.
- **Integration role:** Core behavioral lab for reproducing and observing text cursor insertion/list-format interactions in Qt rich text engine.
- **Risks:**
  - `newBlockAfterCB` exists in UI but is not read; post-insert block insertion is keyed off `newBlockBeforeCB` in all three insert handlers (possible bug or stale UI control).
  - Combo-box index-to-`QMap` iteration assumes stable ordering by key; this is deterministic but sorted, not insertion-order.
  - Save path does no error reporting on open/write failures.
- **Study notes:** Useful for verifying subtle list numbering/marker behavior across input formats and serialization targets.

### `sources/desktop/qtbase/tests/manual/qtextcursorinsert/widget.h`
- **Purpose:** Declares `Widget` class and Qt slots used by auto-connect naming conventions from `.ui`.
- **Important symbols/config:** `Q_OBJECT`, slot signatures matching UI object names/events, members `Ui::Widget *ui`, `QMap<QString, QString> m_texts`, `QFileDialog m_fileDialog`.
- **Dependencies:** `QWidget`, `QFileDialog`, `QMap`, generated `Ui::Widget`.
- **Integration role:** Contract between UI definitions and implementation in `widget.cpp`.
- **Risks:** Raw `ui` pointer requires proper lifecycle handling (handled in destructor).
- **Study notes:** Slot naming (`on_<object>_<signal>`) indicates reliance on Qt auto-connection from `setupUi`.

### `sources/desktop/qtbase/tests/manual/qtextcursorinsert/widget.ui`
- **Purpose:** Defines the interactive two-pane UI for editing rich text (left) and source text input (right), plus insertion mode controls and diagnostics labels.
- **Important symbols/config:**
  - `textEdit` initialized with HTML ordered-list sample.
  - `plainTextEdit` initialized with `0)`/`1)` Markdown-like list sample.
  - Controls: `richTextCB`, `plainTextCB`, insert buttons, pre-insert radio/check options, save button, diagnostics labels `blockDesc` and `listDesc`.
  - Contains `newBlockAfterCB` in “After” group.
- **Dependencies:** Qt Designer XML consumed by `uic`; names are coupled to C++ slot methods/member accesses.
- **Integration role:** Source of widget structure and state controls used by manual test logic.
- **Risks:** UI drift risk: `newBlockAfterCB` is present but currently unused by implementation, which can mislead testers.
- **Study notes:** Initial HTML includes checkbox marker CSS (`li.unchecked/checked::marker`), aligned with Markdown checkbox scenarios in code.

