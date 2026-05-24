## `sources/desktop/gtk/gtk/gtktextview.c` (CHUNK `chunk-7ea52ccf287c-00001-of-00002`, bytes `0-262144`)

### Purpose
Implements core `GtkTextView` behavior: widget lifecycle, text buffer binding, rendering/snapshot flow, scrolling/validation pipeline, keyboard/mouse/touch editing interactions, IME integration, selection handles, and public API/property/signal surface for multiline text editing.

### Important symbols and configuration
- `GtkTextViewPrivate`: central state for layout (`GtkTextLayout`), buffer, adjustments, offsets, margins, selection/DnD marks, IM context, cursor blink, validation idles, popovers/handles, gutters, and action flags.
- Validation/scroll invariants (top comment): onscreen lines must be validated before paint; two entry paths (`value_changed` scroll path vs. layout `invalidated` idle path).
- Properties (`PROP_*`): editable, wrap, justification, margins, tabs, cursor visibility, overwrite, accepts-tab, IM module, input purpose/hints, monospace, extra menu, scrollable overrides.
- Signals (`MOVE_CURSOR`, `DELETE_FROM_CURSOR`, `EXTEND_SELECTION`, etc.) and actions (`clipboard.*`, `selection.*`, `text.undo/redo/clear`, `menu.popup`, `misc.insert-emoji`) are wired in `gtk_text_view_class_init`.
- Keybinding map is extensive and platform-conditional (`__APPLE__` branches for modifier semantics).
- Scrolling internals:
  - `_gtk_text_view_scroll_to_iter`, `gtk_text_view_scroll_to_mark`, pending-scroll queue/flush (`GtkTextPendingScroll`).
  - `UPPER_OFFSET_ANCHOR`/`LOWER_OFFSET_ANCHOR` autoscroll thresholds for DnD.
- Validation idles:
  - `first_validate_idle` (high priority, onscreen correctness before expose).
  - `incremental_validate_idle` (background full validation).
- Cursor blink engine via tick callback (`blink_cb`, `blink_alpha`, settings-driven timing).

### Dependencies
- GTK core/widget stack (`GtkWidget`, `GtkScrollable`, controllers/gestures, CSS nodes, snapshot API).
- Text subsystem internals (`gtktextlayout`, `gtktextbuffer`, `gtktextiter`, `gtktexthandle`, `gtktextviewchild` private APIs).
- Input/IME (`GtkIMContext`, `GtkIMMulticontext`, OSK activation, preedit/commit handlers).
- Accessibility (`GtkAccessibleText` content-change updates + role/properties).
- Pango contexts/layout invalidation; GDK adjustments, clipboard, drag/drop, frame clock tick.

### Integration role
`GtkTextView` is the UI-facing editor widget that orchestrates:
- model (`GtkTextBuffer`) ↔ layout (`GtkTextLayout`) ↔ rendering (`snapshot`)  
- user input controllers/gestures ↔ cursor/selection semantics  
- scrolling adjustments ↔ validated visible region  
- accessibility and clipboard/DnD/IME side channels.

### Risks and edge cases seen in this chunk
- High complexity around async idles/timeouts (`first_validate_idle`, `scroll_timeout`, `im_spot_idle`, blink tick) can cause ordering bugs if invariants break.
- Coordinate-space conversions are subtle (widget/text surface/buffer + gutters + margins); easy source of off-by-one and misplacement.
- Frequent internal struct access (layout default style fields) increases coupling to `GtkTextLayout` internals.
- Buffer replacement does heavy signal/mark lifecycle management; leaks or stale marks are possible if future edits miss a disconnect path.
- Chunk ends mid-function (`gtk_text_view_drag_gesture_update`), so drag-selection completion logic is incomplete in this view.

### Study notes (for next chunk pass)
- Follow remaining drag/selection/DnD handlers to confirm gesture state transitions and timeout cleanup.
- Trace `gtk_text_view_value_changed` and adjustment setters to fully map scroll quantization and animation.
- Inspect IME preedit rendering path and CSS preedit node usage.
- Verify undo/redo action enablement updates across all mutation paths.
