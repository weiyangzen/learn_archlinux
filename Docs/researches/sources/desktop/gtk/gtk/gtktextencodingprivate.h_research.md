# Research: sources/desktop/gtk/gtk/gtktextencodingprivate.h

Source group: `group-010558-040561982372`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/gtk/gtktextbuffer.c`
- **Purpose:** Core `GtkTextBuffer` implementation: text storage/editing, tags, marks, selection, clipboard integration, serialization, undo/redo, and commit notifications.
- **Important symbols/configuration:** `GtkTextBufferPrivate` (tag table, B-tree, history, selection clipboard state, commit hooks); `DEFAULT_MAX_UNDO=200`; property IDs (`text`, `has-selection`, `cursor-position`, `can-undo`, `can-redo`, `enable-undo`); signal IDs (`insert-text`, `delete-range`, `changed`, `undo`, `redo`, etc.); `GtkTextBufferContent` (`GdkContentProvider` wrapper for clipboard).
- **Dependencies:** Internal text engine (`gtktextbtreeprivate.h`, `gtktextiterprivate.h`, `gtktexttag*private.h`), history engine (`gtktexthistoryprivate.h`), GObject signaling/properties, GDK clipboard/content serializer APIs, Pango logical attributes and markup parsing.
- **Integration role:** Central bridge between public API and internal B-tree. Most mutating API paths emit signals, call default handlers, update history state, and notify properties; clipboard/paste uses async `GdkClipboard` value reads with `GtkTextBuffer` payloads.
- **Risks / tricky behavior:** Iterator invalidation after edits; strict UTF-8 assumptions; reentrancy guards (`in_commit_notify`) prevent buffer mutation inside commit callbacks; tag-table identity required for cross-buffer range insert; async paste lifecycle and override marks can leak logic bugs if not cleared; `remove_all_tags` can remove unrelated formatting.
- **Study notes:** Trace mutation flow via `gtk_text_buffer_insert/delete` -> signal emit -> `gtk_text_buffer_real_*`; separately trace undo path via `GtkTextHistoryFuncs`; commit notify (`BEFORE/AFTER INSERT/DELETE`) is a newer low-level observation API (since 4.16) and is intentionally stricter than normal signals.

### `sources/desktop/gtk/gtk/gtktextbuffer.h`
- **Purpose:** Public API contract for `GtkTextBuffer` and class vfunc/signal surface.
- **Important symbols/configuration:** `GtkTextBuffer`/`GtkTextBufferClass`; `GtkTextBufferCommitNotify` callback contract with `GtkTextBufferNotifyFlags`; all editing/selection/tag/mark/clipboard/undo APIs; availability macros (`GDK_AVAILABLE_IN_*`) show feature/version gates.
- **Dependencies:** Public GTK/GDK text types (`GtkTextIter`, `GtkTextTagTable`, `GtkTextMark`, `GtkTextChildAnchor`, `GdkClipboard`, `GdkContentProvider`).
- **Integration role:** Stable ABI used by widgets like `GtkTextView`; exposes behavior implemented in `gtktextbuffer.c` and reserves class padding for ABI evolution.
- **Risks:** API users must respect iterator ownership/invalidations and callback restrictions (commit notify forbids mutation); varargs tag helpers require proper `NULL` termination.
- **Study notes:** Good map for grouping APIs by domain (insert/delete, marks, tags, clipboard, undo). Version markers help isolate newer behavior (`add/remove_commit_notify` in 4.16).

### `sources/desktop/gtk/gtk/gtktextbufferprivate.h`
- **Purpose:** Private/internal declarations extending `GtkTextBuffer` beyond public API.
- **Important symbols/configuration:** `_gtk_text_buffer_get_btree`, `_gtk_text_buffer_get_line_log_attrs`, `_gtk_text_buffer_notify_will_remove_tag`, debug helper `_gtk_text_buffer_spew`, run-attribute serialization helper `gtk_text_buffer_add_run_attributes`.
- **Dependencies:** Internal text types (`gtktexttypesprivate.h`) plus Pango-facing structures.
- **Integration role:** Shared internal surface for GTK text subsystem components that need direct B-tree/log-attr access without exposing it publicly.
- **Risks:** Private APIs bypass public invariants; callers can create hard-to-debug state corruption if misused.
- **Study notes:** Treat as “friend API”; useful to understand hidden cross-module coupling points (layout, serialization, tag lifecycle).

### `sources/desktop/gtk/gtk/gtktextchild.c`
- **Purpose:** Implements embedded object support in text: paintable segments and child-widget anchors (`GtkTextChildAnchor`).
- **Important symbols/configuration:** Segment classes `gtk_text_paintable_type` and `gtk_text_child_type`; creation helpers `_gtk_paintable_segment_new`, `_gtk_widget_segment_new`; anchor lifecycle (`gtk_text_child_anchor_new[_with_replacement]`, finalize, register/unregister child); replacement-character handling.
- **Dependencies:** Internal B-tree/text-layout machinery (`gtktextbtreeprivate.h`, `gtktextlayoutprivate.h`), GTK widgets, GDK paintables/signals.
- **Integration role:** Supplies segment implementations consumed by text B-tree/layout; keeps anchored widgets connected to layout invalidation and view insertion/removal.
- **Risks:** Manual memory/layout invalidation paths are sensitive; anchored child removal relies on parent `GtkTextView` cooperation; finalize warns on invalid refcount ownership patterns; replacement char must be exactly one UTF-8 character.
- **Study notes:** Follow deletion/cleanup callbacks to understand ownership transfer; inspect invalidate-size/contents hooks to see how non-static paintables trigger relayout.

### `sources/desktop/gtk/gtk/gtktextchild.h`
- **Purpose:** Public API for `GtkTextChildAnchor`, the handle for embedding widgets in text.
- **Important symbols/configuration:** `GtkTextChildAnchor` type/class, constructors (`new`, `new_with_replacement`), `get_widgets`, `get_deleted`.
- **Dependencies:** GObject/GTK widget types.
- **Integration role:** Lets applications create/query anchors while actual segment/layout wiring stays internal.
- **Risks:** `get_deleted` is only meaningful if caller holds a reference; anchored widgets list order is unspecified.
- **Study notes:** Minimal and stable API; most complexity lives in `gtktextchild.c` and internal segment APIs.

### `sources/desktop/gtk/gtk/gtktextchildprivate.h`
- **Purpose:** Internal definitions for paintable/child segment payload structs and helper functions.
- **Important symbols/configuration:** `GtkTextPaintable`, `GtkTextChildBody`; segment add/remove/ref helpers; `_gtk_anchored_child_get_layout`; `gtk_text_child_anchor_get_replacement`.
- **Dependencies:** Internal text core types (`gtktexttypesprivate.h`), GTK widgets/layout types.
- **Integration role:** Internal contract between B-tree/layout/text child code for embedded object bookkeeping.
- **Risks:** Callers must honor segment type invariants (`paintable` vs `child-widget`) and reference discipline.
- **Study notes:** Useful for understanding union payloads in `GtkTextLineSegment` and why segment-specific allocation sizes are used.

### `sources/desktop/gtk/gtk/gtktextencoding.c`
- **Purpose:** Provides curated text-encoding and line-ending lookup tables for UI/settings flows.
- **Important symbols/configuration:** Static arrays `gtk_text_encodings[]` and `gtk_line_endings[]`; lookup/list APIs: `*_get_names`, `*_get_labels`, `*_from_name`; translation contexts via `NC_` / `g_dpgettext2`.
- **Dependencies:** GLib string-vector builder, gettext i18n macros.
- **Integration role:** Supplies user-facing encoding/line-ending choices and canonical mapping to iconv charset names / literal EOL sequences.
- **Risks:** Static list can become outdated vs platform codecs; duplicates in human labels (e.g., multiple “Unicode” entries) depend on appended charset text for disambiguation.
- **Study notes:** `automatic` and `as-is` are semantic options, not literal codecs/EOLs; `from_name` returns canonical table pointers or `NULL` for validation.

### `sources/desktop/gtk/gtk/gtktextencodingprivate.h`
- **Purpose:** Private header exporting text-encoding/line-ending helpers within GTK.
- **Important symbols/configuration:** Declarations for encoding and EOL name/label/lookup functions.
- **Dependencies:** `gtkenums.h`, GLib C declarations.
- **Integration role:** Internal include point for editor-like GTK components needing encoding and EOL menus without making it public ABI.
- **Risks:** Private API stability is not guaranteed; external consumers should not depend on it.
- **Study notes:** Very thin shim; behavior is entirely in `gtktextencoding.c`.

