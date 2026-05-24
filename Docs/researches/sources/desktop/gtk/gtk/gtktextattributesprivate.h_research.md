# Research: sources/desktop/gtk/gtk/gtktextattributesprivate.h

Source group: `group-010557-b4939ac08418`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtktextattributes.c`

- **Purpose**: Implements lifecycle and composition logic for `GtkTextAttributes`, including refcounted allocation/copy/free and merging effective attributes from ordered `GtkTextTag`s.
- **Important symbols/configuration**:
  - Constructors/lifecycle: `gtk_text_attributes_new/copy/copy_values/ref/unref`.
  - Tag composition: `_gtk_text_attributes_fill_from_tags(dest, tags)`.
  - Display-impact classification: `_gtk_text_tag_affects_size()`, `_gtk_text_tag_affects_nonsize_appearance()`.
  - Composition rules:
    - Later/higher-priority tags override scalar fields.
    - `font_scale` is multiplicative.
    - Margins can be accumulative (`accumulative_margin`) or overriding.
- **Dependencies**:
  - Pango (`PangoFontDescription`, `PangoTabArray`, language/font features).
  - GDK RGBA allocation/copy/free.
  - Tag internals via `gtktexttagprivate.h` (set-flags + priority ordering assumptions).
- **Integration role**:
  - Serves as the bridge from stored tag toggles/state to concrete render/layout attributes used by text layout and drawing.
  - The `affects_*` helpers drive whether changes trigger relayout vs redraw in btree/layout paths.
- **Risks**:
  - Manual ownership churn (many free/copy paths) is sensitive to leaks/double-free if new fields are added without updating copy/unref/fill code.
  - In `_gtk_text_attributes_fill_from_tags`, `font_features` is overwritten with `g_strdup()` without freeing prior value inside the loop; repeated set tags can leak in this path.
  - Correctness depends on input tags being priority-sorted (asserted, not repaired).
- **Study notes**:
  - Track each field across `new`, `copy_values`, `unref`, and `fill_from_tags` to verify ownership symmetry.
  - Compare the two `affects_*` predicates with properties in `GtkTextTag` to understand repaint/relayout triggers.

---

## `sources/desktop/gtk/gtk/gtktextattributesprivate.h`

- **Purpose**: Private struct definitions for text styling state (`GtkTextAppearance`, `GtkTextAttributes`) and prototypes for attribute lifecycle APIs.
- **Important symbols/configuration**:
  - `GtkTextAppearance`: foreground/background/decoration colors, underline/overline/strikethrough enums, rise, and render-time flags (`draw_bg`, `inside_selection`, `is_text`).
  - `GtkTextAttributes`: paragraph/layout/font/text-transform flags, spacing, margins, visibility/editability, hyphen/break/show-space behavior.
  - Bitfields encode many booleans/enum-like flags compactly.
- **Dependencies**:
  - `GdkRGBA`, GTK enums (`GtkWrapMode`, `GtkJustification`, `GtkTextDirection`), Pango types.
- **Integration role**:
  - Canonical in-memory contract used by tags, iters, and layout code; implementation in `gtktextattributes.c` must stay field-synchronized with this struct.
- **Risks**:
  - Struct evolution risk: adding fields requires updates in copy/free/merge logic or behavior/memory bugs occur.
  - Bitfield packing is compiler/ABI-sensitive; safe internally but brittle for external assumptions.
- **Study notes**:
  - Treat as “read-only to consumers”; mutation should happen through tag/attribute machinery.
  - Map each `_set` flag in tag private data to corresponding `GtkTextAttributes` field for precedence reasoning.

---

## `sources/desktop/gtk/gtk/gtktextbtree.c`

- **Purpose**: Core text-buffer storage engine using a B-tree of lines and segments; handles text insert/delete, tag toggle application, mark management, per-view layout caches, invalidation, and consistency checking.
- **Important symbols/configuration**:
  - Core structs: `GtkTextBTree`, `GtkTextBTreeNode`, `GtkTextLine`, `Summary` (tag toggle summaries), `NodeData` (per-view width/height/valid), `BTreeView`.
  - Tree fanout tuning: `MAX_CHILDREN=12`, `MIN_CHILDREN=6` (rebalance thresholds).
  - Sentinel model: always maintains an extra terminal line/newline; many count APIs subtract sentinel artifacts.
  - Change stamps: `chars_changed_stamp`, `segments_changed_stamp` invalidate iter caches.
  - Major operations:
    - Mutation: `_gtk_text_btree_insert`, `_gtk_text_btree_delete`, paintable/child-anchor insertion.
    - Tagging: `_gtk_text_btree_tag` with toggle segments + summary maintenance.
    - Query: line/char lookup, active tags at iter, text extraction, invisibility checks.
    - View/layout: add/remove view, invalidate region, validate incremental regions.
    - Cursor/selection marks: set/move/remove marks with redraw semantics.
    - BiDi propagation: `gtk_text_btree_resolve_bidi`.
- **Dependencies**:
  - Tight coupling to `GtkTextIter`, `GtkTextSegment` subclasses (`char`, `toggle`, mark, child, paintable), `GtkTextTag/Table`, `GtkTextLayout`.
  - Uses Pango/GDK utilities for paragraph splitting and base-direction detection.
  - GLib containers/hashes/signals for mark/tag/view bookkeeping.
- **Integration role**:
  - Central coordination layer between logical buffer model (`GtkTextBuffer`), style system (`GtkTextTag`), and visual layout (`GtkTextLayout`).
  - Supplies both editing semantics and efficient incremental redraw/relayout boundaries.
- **Risks**:
  - High algorithmic complexity and invariant density (toggle counts, tag roots, node summaries, sentinel line assumptions) make regressions easy.
  - Performance hotspots:
    - Linear scans in several tag/visibility/lookaround helpers.
    - `_gtk_text_line_char_to_byte()` is explicitly unimplemented (`g_warning("FIXME not implemented")`).
    - Some paths note known inefficiencies/FIXMEs (toggle cleanup, validation granularity).
  - Memory/ownership sensitivity across manual segment/link/unlink/delete flows.
- **Study notes**:
  - Best reading order: mutation (`insert/delete`) -> `cleanup_line` -> `recompute_node_counts`/rebalance -> tag summary maintenance (`_gtk_change_node_toggle_count`) -> validation.
  - Keep a checklist of invariants:
    - root/children counts (`num_children/num_lines/num_chars`) match descendants,
    - tag `toggle_count` parity and `tag_root` placement,
    - last sentinel line constraints,
    - per-view `NodeData` aggregate consistency.
  - Use debug helpers (`_gtk_text_btree_check`, `_gtk_text_btree_spew*`) as “executable spec” for expected structure.

---

## `sources/desktop/gtk/gtk/gtktextbtreeprivate.h`

- **Purpose**: Private API surface and internal type declarations for the text B-tree subsystem used across GTK text-buffer internals.
- **Important symbols/configuration**:
  - Declares all internal entry points for:
    - Tree lifecycle/refcount.
    - Editing mutations (text/paintable/child-anchor).
    - View validation/invalidation and geometry queries.
    - Tag application and tag-range navigation helpers.
    - Iter bridge functions (implemented in `gtktextiter.c`).
    - Mark/selection APIs.
    - Line traversal/index conversion helpers.
  - Debug macro gate: `DV(x)` controlled by `DEBUG_VALIDATION_AND_SCROLLING`.
  - Exposes internal structs:
    - `GtkTextLineData` (per-view cached metrics).
    - `GtkTextLine` (segment list + bidi direction fields).
- **Dependencies**:
  - Depends on private segment definitions and public GTK text types (`GtkTextBuffer/Tag/Mark/Child/Iter`).
- **Integration role**:
  - Contract layer binding `gtktextbtree.c` with iter, segment, mark, layout, and tag-table internals.
  - Encodes which internals are shared cross-module versus file-local.
- **Risks**:
  - Large private API increases coupling; signature/semantic drift can ripple through multiple internal modules.
  - Some functions expose low-level assumptions (sentinel line, offsets, segment classes) that callers must honor.
- **Study notes**:
  - Use this header as a map before diving into callers: group APIs by concern (mutation/query/view/tag/mark/line).
  - Cross-reference declared helpers with their owning compilation unit (`gtktextbtree.c` vs `gtktextiter.c`) to trace control flow quickly.

