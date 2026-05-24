# Research: sources/desktop/gtk/gtk/gtktexthistoryprivate.h

Source group: `group-010559-cee1cd3b3118`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtktexthandle.c`
- **Purpose:** Implements `GtkTextHandle`, a small popup-based widget used for text cursor/selection handles and drag interaction.
- **Important symbols/config:**
  - Signals: `drag-started`, `handle-dragged(int x, int y)`, `drag-finished`.
  - State fields: `role`, `dragged`, visibility flags, `pointing_to`, `surface_transform`.
  - `DEBUG_TEXTHANDLE_LOGIC` gates pointer/extents debug drawing and motion tracing.
  - CSS behavior via classes: `"top"`, `"bottom"`, `"insertion-cursor"`, CSS name `"cursor-handle"`.
- **Dependencies:** `GtkWidget`/`GtkNative`, `GdkSurface` popup APIs, `GskRenderer`, gesture/event controllers (`GtkGestureDrag`, motion controller), CSS box/style internals.
- **Integration role:** Parent text widget sets role/position, calls `gtk_text_handle_present()`, and listens to drag signals to update cursor/selection model.
- **Risks:**
  - Coordinate-space bugs are easy (controller/native/parent/tip transforms).
  - Gesture controller lifecycle is tied to map/unmap; leaks or stale callbacks if misused.
  - Integer casts during drag/popup placement may cause off-by-one jitter.
- **Study notes:** Trace flow `set_position -> present_surface -> popup placement`, then `drag-begin/update/end` transform math.

### `sources/desktop/gtk/gtk/gtktexthandleprivate.h`
- **Purpose:** Private interface for `GtkTextHandle`.
- **Important symbols/config:** `GtkTextHandleRole` enum (`CURSOR`, `SELECTION_START`, `SELECTION_END`) and methods for construction, presentation, role/position updates, drag state query.
- **Dependencies:** `GtkWidget`, `GdkRectangle`.
- **Integration role:** Used internally by text editing/view components; not public API.
- **Risks:** Role/position API is minimal; caller must manage visibility/timing correctly.
- **Study notes:** Treat as control surface for the `.c` implementation; behavior is mostly signal-driven.

### `sources/desktop/gtk/gtk/gtktexthistory.c`
- **Purpose:** Undo/redo engine for text widgets, tracking inserts/deletes/grouping/barriers and replaying through callbacks.
- **Important symbols/config:**
  - `ActionKind`: insert, delete variants, group, barrier.
  - Core state: `undo_queue`, `redo_queue`, `in_user`, `irreversible`, `enabled`, `max_undo_levels`, modified flags.
  - Callback dispatchers: `change_state`, `insert`, `delete`, `select`.
  - Coalescing logic in `action_chain()`; grouping lifecycle via `begin/end_user_action`.
- **Dependencies:** GLib containers (`GQueue`, `GList`), `IString` helper for UTF-8 payload storage/counts.
- **Integration role:** Host text buffer/widget must report `selection_changed`, `text_inserted`, `text_deleted`, `modified_changed`; history calls back into host for actual replay.
- **Risks:**
  - Mismatched `begin/end_user_action` or irreversible boundaries can corrupt expected undo grouping.
  - Disabled mode clears all history immediately.
  - Selection-sensitive delete classification affects redo/undo semantics.
- **Study notes:** Read `gtk_text_history_push()`, `action_chain()`, and `undo/redo` together; that’s the behavioral core.

### `sources/desktop/gtk/gtk/gtktexthistoryprivate.h`
- **Purpose:** Private API contract for text history subsystem.
- **Important symbols/config:** `GtkTextHistoryFuncs` callback table and full lifecycle/mutation API (`begin/end user action`, `undo/redo`, enable/disable, max levels, change notifications).
- **Dependencies:** `glib-object`.
- **Integration role:** Adapter boundary between generic history logic and concrete text storage/editor behavior.
- **Risks:** Incorrect callback implementations (especially `delete` expected text handling) can desync buffer vs history model.
- **Study notes:** Start from this header to understand required embedding hooks before reading implementation.

### `sources/desktop/gtk/gtk/gtktextiter.c`
- **Purpose:** Core implementation of `GtkTextIter` navigation, querying, comparison, and text search over `GtkTextBuffer`/B-tree storage.
- **Important symbols/config:**
  - Internal `GtkTextRealIter` with cached line/char/byte offsets, segment pointers, and mutation stamps.
  - `gtk_text_iter_make_surreal()` vs `gtk_text_iter_make_real()` enforces lazy validity/segment recomputation.
  - `FIX_OVERFLOWS` and many guard checks handle API edge cases.
  - Search/movement logic includes line/word/sentence/cursor-boundary traversal (Pango `LogAttr`), visible-only modes, and UTF-8 case-insensitive matching helpers.
- **Dependencies:** `gtktextbtreeprivate`, `gtktextbufferprivate`, `gtktextattributes`, UTF-8 GLib utilities, Pango log attributes.
- **Integration role:** Fundamental iterator engine used by public `GtkTextBuffer`/`GtkTextView` APIs and internal tag/mark/search operations.
- **Risks:**
  - Iterator invalidation after indexable buffer mutations is strict; stale iter use triggers warnings/errors.
  - Byte vs char offsets can break on mid-codepoint indices.
  - Some visible/search paths are explicitly expensive (linear scans, repeated text extraction).
- **Study notes:** First understand invariants in `_gtk_text_iter_check()`, then follow movement primitives (`forward_char`, segment stepping), then high-level searches.

### `sources/desktop/gtk/gtk/gtktextiter.h`
- **Purpose:** Public API declaration for `GtkTextIter`.
- **Important symbols/config:**
  - `GtkTextSearchFlags` (`VISIBLE_ONLY`, `TEXT_ONLY`, `CASE_INSENSITIVE`).
  - Opaque `GtkTextIter` struct and broad API surface: offsets, dereference, movement, tag/mark interaction, searching, comparisons.
- **Dependencies:** Public GTK headers (`gtktextchild.h`, `gtktexttag.h`), GDK/Pango types exposed via signatures.
- **Integration role:** Main consumer-facing cursor/position abstraction for text buffers.
- **Risks:** API is large; misuse usually centers on iterator lifetime validity and misunderstanding visible/text-only search semantics.
- **Study notes:** Use header as capability map; pair each function family with corresponding implementation section in `gtktextiter.c`.

### `sources/desktop/gtk/gtk/gtktextiterprivate.h`
- **Purpose:** Internal/private iterator helpers and debug hooks.
- **Important symbols/config:** Accessors for segments/line/btree, low-level segment stepping, same-line check, internal attributes fetch, `_gtk_text_iter_check`.
- **Dependencies:** private btree/attributes headers.
- **Integration role:** Shared internal contract for text subsystem internals that need deeper iterator mechanics than public API allows.
- **Risks:** Private functions assume stronger invariants; callers must ensure iterator validity.
- **Study notes:** Useful for tracing how higher layers bridge from public iter API to B-tree segment-level operations.

