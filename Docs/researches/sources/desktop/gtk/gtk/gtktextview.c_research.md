# Research: sources/desktop/gtk/gtk/gtktextview.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/gtk/gtk/gtktextview.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/gtk/gtk/gtktextview.c/chunk-7ea52ccf287c-00001-of-00002_research.md` |
| 2 | 262144-362463 | `Docs/researches/chunks/sources/desktop/gtk/gtk/gtktextview.c/chunk-7ea52ccf287c-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7ea52ccf287c-00001-of-00002`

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

### Chunk 2: `chunk-7ea52ccf287c-00002-of-00002`

## `sources/desktop/gtk/gtk/gtktextview.c` (chunk `262144-362463`)

### Purpose in this chunk
This segment implements most of `GtkTextView`’s interaction/runtime layer beyond raw rendering:
- drag-selection lifecycle (including touch/magnifier behavior),
- DnD of selected text (move/copy semantics),
- scrolling/adjustment synchronization with layout state,
- IME/preedit/commit/surrounding-text hooks,
- context menu + touch selection bubble + emoji insertion,
- overlay/anchored child plumbing,
- display-line/visual-cursor iterator APIs,
- accessibility (`GtkAccessibleText`) content/selection/attributes/extents mapping.

### Important symbols and configuration
- Selection drag:
  - `gtk_text_view_start_selection_drag`, `gtk_text_view_end_selection_drag`, `gtk_text_view_drag_gesture_end`
  - Uses `SelectionData` via `quark_text_selection_data` on `drag_gesture`.
- Layout/style propagation:
  - `gtk_text_view_ensure_layout`, `gtk_text_view_destroy_layout`
  - `gtk_text_view_set_attributes_from_style` maps CSS (`color`, `background`, text-decoration, letter/line spacing, OpenType features, transform) into `GtkTextAttributes`.
- Scroll/viewport state:
  - `gtk_text_view_set_hadjustment_values`, `gtk_text_view_set_vadjustment_values`, `gtk_text_view_value_changed`
  - Tracks `xoffset/yoffset`, `first_para_mark`, `first_para_pixels`, and quantizes via `quantize_value()`.
- IME path:
  - `gtk_text_view_im_context_filter_keypress`, `gtk_text_view_commit_handler`, `gtk_text_view_commit_text`
  - `preedit_*`, `retrieve_surrounding`, `delete_surrounding`, `reset_im_context`.
- Actions/menu:
  - `gtk_text_view_update_clipboard_actions`, `gtk_text_view_get_menu_model`, `gtk_text_view_do_popup`
  - Action names: `clipboard.cut/copy/paste`, `selection.delete/select-all`, `misc.insert-emoji`, `text.undo/redo/clear`.
- Accessibility interface:
  - `gtk_text_view_accessible_text_*` methods + `gtk_text_view_add_default_attributes`
  - Bridges buffer offsets/runs to AT-facing text APIs.

### Dependencies visible here
- GTK core: `GtkTextBuffer`, `GtkTextIter`, `GtkTextLayout`, `GtkIMContext`, `GtkPopover`, `GMenuModel`, `GtkAdjustment`, `GtkAccessibleText`.
- GDK input/DnD: `GdkEvent`, `GdkDrag`, `GdkSeat`, `GdkDevice`, `GdkClipboard`, `GdkSurface`.
- Pango/text shaping: `PangoContext`, `PangoAttrList`, underline/overline/text-transform/font-feature handling.
- CSS internals: `GtkCssStyle`, text-decoration and font/line-height CSS value extraction.
- Cairo/graphene for geometry/extents.

### Integration role
- Connects user input and platform text services to buffer mutations while preserving undo grouping and caret visibility.
- Keeps multiple coordinate spaces consistent (`widget`/`text window`/`buffer`) for hit-testing, popup anchoring, DnD insertion, and a11y extents.
- Centralizes action enablement logic so UI state reflects editability, selection, clipboard formats, and input hints.
- Exposes stable public APIs (`set_input_hints`, display-line traversal, extra-menu, monospace, LTR/RTL contexts) backed by private state.

### Risks and edge cases
- Coordinate-conversion complexity (`buffer_to_window`, `_text_window_to_widget_coords`, offsets/margins) is a common source of off-by-one/placement bugs.
- IME and selection interactions are fragile: preedit/commit/delete-surrounding must respect editability and selection ordering.
- Scroll reentrancy in `gtk_text_view_value_changed` can recurse through validation; correctness depends on careful state updates and idle cancellation.
- DnD move semantics rely on marks surviving edits; incorrect mark lifecycle could delete wrong ranges.
- Accessibility attribute extraction allocates hash tables/arrays frequently; correctness and lifetime handling are critical.

### Study notes
- Follow control flow around `gtk_text_view_value_changed` first; it ties scrolling, layout validation, IM cursor updates, and redraw/allocate decisions together.
- Map state-bearing fields in `GtkTextViewPrivate` (`layout`, `xoffset/yoffset`, marks, gesture data, popovers) to each subsystem.
- For behavior debugging, trace three paths separately: pointer drag selection, IME commit/preedit, and DnD move/copy.
- Public API wrappers near the bottom mostly delegate to layout/buffer; the behavioral complexity lives in the private helpers above them.
