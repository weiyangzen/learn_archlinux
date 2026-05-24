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
