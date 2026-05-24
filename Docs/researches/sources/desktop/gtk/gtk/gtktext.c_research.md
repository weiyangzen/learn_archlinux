# Research: sources/desktop/gtk/gtk/gtktext.c

Source group: `group-010556-7cfd0c6917ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtktext.c`

**Purpose**
Implements `GtkText`, GTK’s internal single-line text-editing widget used as the core editable delegate behind widgets like `GtkEntry`, `GtkPasswordEntry`, and `GtkSpinButton`.

**Important symbols/configuration**
- Core type: `G_DEFINE_TYPE_WITH_CODE (GtkText, ...)` with interfaces:
  - `GtkEditable`
  - `GtkAccessibleText`
- Private state: `GtkTextPrivate` (buffer, IM context, layout cache, selection/cursor positions, drag/drop, touch handles, popovers, undo history, placeholder, visibility/password settings).
- Properties (`text_props`): buffer/text limits, visibility/invisible char, overwrite mode, IM module, placeholder, input purpose/hints, attrs/tabs, emoji completion, width propagation, extra menu.
- Signals/actions:
  - Signals: `activate`, `move-cursor`, `insert-at-cursor`, `delete-from-cursor`, `backspace`, clipboard ops, `toggle-overwrite`, `preedit-changed`, `insert-emoji`.
  - Actions: `clipboard.*`, `selection.*`, `text.clear`, `text.undo/redo`, `misc.*`, `menu.popup`.
- Constants: `NAT_ENTRY_WIDTH`, `UNDERSHOOT_SIZE`, `DEFAULT_MAX_UNDO`.

**Dependencies**
- Text rendering/layout: Pango (`PangoLayout`, log attrs, cursor movement).
- Input and DND: `GtkIMContext`/`GtkIMMulticontext`, gestures/controllers, `GtkDropTarget`, `GdkClipboard`, `GdkDrag`.
- Styling/render: GTK CSS nodes, snapshot APIs.
- Accessibility: `GtkAccessibleText` APIs.
- Undo engine: `GtkTextHistory` internal helper.
- Emoji and touch UX: emoji chooser/completion, magnifier, text handles, selection bubble.

**Integration role**
- Acts as reusable editable engine for multiple higher-level widgets.
- Bridges model (`GtkEntryBuffer`) ↔ rendering/layout ↔ input methods ↔ clipboard/DND ↔ accessibility.
- Provides unified behavior for keybindings, context menu actions, undo/redo, password masking, and touch editing.

**Risks / notable edges**
- Very stateful; many cross-cutting flags (`change_count`, `need_im_reset`, `preedit_*`, selection/drag flags) can create subtle regressions.
- Password mode has strict behavior changes (copy/cut blocked, undo disabled) that affect UX and tests.
- IM/preedit correctness is delicate (layout cache invalidation + cursor offset handling).
- Potential inconsistency spotted: `gtk_text_set_editable()` appears to add/remove `"read-only"` CSS class in the opposite branch of expected semantics (worth verifying against intended style behavior).
- Clipboard/DND async paths (`paste_received`) and gesture-driven edits can race with focus/selection changes.

**Study notes**
- Start from lifecycle: `gtk_text_init` → signal/controller wiring → `gtk_text_set_positions` → `gtk_text_recompute`.
- For editing correctness, follow `begin_change`/`end_change`/`emit_changed` + history callbacks.
- For rendering/cursor bugs, focus on `gtk_text_create_layout`, `gtk_text_get_display_text`, `gtk_text_adjust_scroll`, `gtk_text_draw_cursor`.
- For platform behavior differences, review keybinding blocks under `#ifdef __APPLE__`.

---

### `sources/desktop/gtk/gtk/gtktext.h`

**Purpose**
Public API declaration for `GtkText` type and its supported properties/operations.

**Important symbols/configuration**
- Type macros and opaque-ish instance struct:
  - `GTK_TYPE_TEXT`, `GTK_TEXT()`, `GTK_IS_TEXT()`
  - `struct _GtkText { GtkWidget parent_instance; }`
- Public constructor/buffer API:
  - `gtk_text_new`, `gtk_text_new_with_buffer`
  - `gtk_text_get_buffer`, `gtk_text_set_buffer`
- Behavior APIs:
  - visibility/invisible char
  - overwrite mode
  - max length/text length
  - activate-default
  - placeholder
  - IM input purpose/hints
  - Pango attrs/tabs
  - extra menu
  - emoji completion
  - propagate text width / truncate multiline
  - cursor extents (`gtk_text_compute_cursor_extents`, since 4.4)
- Autoptr cleanup: `G_DEFINE_AUTOPTR_CLEANUP_FUNC(GtkText, g_object_unref)`.

**Dependencies**
- Includes `gtkeditable.h`, `gtkentrybuffer.h`.
- Exposes GTK/Pango/GMenu/graphene types in signatures.

**Integration role**
- Stable contract used by other GTK components and applications.
- Maps directly to implementation in `gtktext.c`; most semantics are property-driven and action/signal-backed internally.

**Risks / notable edges**
- Header is straightforward; main risk is API/ABI mismatch if implementation semantics diverge (e.g., editable/read-only styling semantics).
- Callers must understand that many behaviors (clipboard, IM, undo availability) are state-dependent, not simple setters/getters.

**Study notes**
- Use this file to enumerate supported surface area, then trace each API in `gtktext.c` for behavior details.
- Versioning marker `GDK_AVAILABLE_IN_4_4` is relevant for compatibility-sensitive consumers.

