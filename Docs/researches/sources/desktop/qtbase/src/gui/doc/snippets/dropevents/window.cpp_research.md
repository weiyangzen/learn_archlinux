# Research: sources/desktop/qtbase/src/gui/doc/snippets/dropevents/window.cpp

Source group: `group-014304-e996b005f6ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/gui/doc/snippets/dropevents/window.cpp`

**Purpose**
- Qt documentation snippet demonstrating basic drag-and-drop handling on a custom `QWidget`.
- Shows how to accept dropped plain text and inspect MIME formats from `QMimeData`.

**Important symbols / configuration**
- `dropevents::Window : public QWidget`
  - `dragEnterEvent(QDragEnterEvent *event)`:
    - Accepts drag only if MIME includes `"text/plain"`.
  - `dropEvent(QDropEvent *event)`:
    - Writes dropped text into `QTextBrowser`.
    - Populates `QComboBox` with all MIME formats in the drop payload.
    - Accepts proposed drop action.
- Constructor setup:
  - UI elements: `QLabel`, `QTextBrowser`, `QComboBox`, `QVBoxLayout`.
  - `setAcceptDrops(true)` is required to receive drag/drop events.
  - Window title: `"Drop Events"`.
- Unused members:
  - `oldText`, `oldMimeTypes` are declared but not used in this snippet.

**Dependencies**
- Qt Widgets and GUI event classes:
  - `QWidget`, `QLabel`, `QTextBrowser`, `QComboBox`, `QVBoxLayout`
  - `QDragEnterEvent`, `QDropEvent`, `QMimeData`
- Relies on Qt event system override points (`dragEnterEvent`, `dropEvent`).

**Integration role**
- Acts as a self-contained teaching/demo unit inside Qt docs (`doc/snippets`).
- Illustrates the minimum integration pattern for drop support in widget-based apps:
  1. Enable drops.
  2. Filter acceptable MIME on drag enter.
  3. Consume payload on drop.

**Risks / limitations**
- Strict MIME gate (`text/plain`) may reject useful drags that still provide readable text under other formats.
- Uses `mimeData()->text()` directly; no size/content validation (fine for docs, less safe for production).
- No fallback/error UI when dropped data is empty or malformed.
- Not using `oldText`/`oldMimeTypes` may confuse readers about intended state tracking.

**Study notes**
- Core takeaway: without `setAcceptDrops(true)`, event overrides won’t be triggered for drops.
- `acceptProposedAction()` is key in both drag-enter and drop phases to complete default drop workflow.
- Good starter reference for extending to richer MIME handling (`urls`, `html`, custom types).

