# Research: sources/desktop/qtbase/src/gui/doc/snippets/droprectangle/window.cpp

Source group: `group-014305-42e016ca694f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/doc/snippets/droprectangle/window.cpp`

**Purpose**
- Minimal Qt documentation snippet showing how to accept a drag move only when:
  - dragged data includes `text/plain`, and
  - the drag’s `answerRect()` intersects a target frame (`dropFrame`).

**Important symbols / configuration**
- `droprectangle::Window : QWidget`
  - Overrides `dragMoveEvent(QDragMoveEvent *event)`.
  - Holds `QFrame *dropFrame`.
- `event->mimeData()->hasFormat("text/plain")`
  - MIME gate for acceptable payloads.
- `event->answerRect().intersects(dropFrame->geometry())`
  - Spatial gate for where acceptance is allowed.
- `event->acceptProposedAction()`
  - Signals acceptance of the proposed drag action when both conditions pass.

**Dependencies**
- Qt GUI/widgets/event classes:
  - `QWidget`, `QFrame`, `QDragMoveEvent`, `QMimeData`.
- Relies on Qt drag-and-drop event flow (widget must participate in DnD handling).

**Integration role**
- This is a doc snippet (`//! [0]`) intended for Qt docs/examples, not a full app module.
- Demonstrates conditional drag acceptance logic likely embedded into a larger widget setup where `dropFrame` is created/configured elsewhere.

**Risks / caveats**
- `dropFrame` null risk: dereferenced without check.
- Coordinates/rect semantics can be subtle (`answerRect()` vs frame geometry space), so misuse in real code can cause false accept/reject behavior.
- Only accepts `text/plain`; other useful text MIME variants are excluded.

**Study notes**
- Review Qt docs for:
  - `QWidget::dragMoveEvent`
  - `QDragMoveEvent::answerRect()`
  - coordinate systems in widget geometry/intersection checks
- In production code, add null safety for `dropFrame` and explicitly validate coordinate space assumptions.

