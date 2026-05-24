# Research: sources/desktop/gtk/gtk/gtktextlinedisplaycacheprivate.h

Source group: `group-010560-ee3ab2c4e8e5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtktextlayout.c`

- **Purpose:** Core `GtkTextLayout` implementation for `GtkTextView`-style text layout, invalidation, cursor/selection geometry, line wrapping, display-line navigation, and snapshot rendering.
- **Important symbols/configuration:**
  - `GtkTextLayoutPrivate`: caches `cursor_line` and `GtkTextLineDisplayCache *cache`.
  - Signals: `invalidated`, `changed(y, old_height, new_height)`, `allocate-child`.
  - Key state: `screen_width`, `default_style`, `ltr_context/rtl_context`, cursor mode/visibility, overwrite mode, IM preedit string/attrs.
  - Custom Pango attr type: `gtk_text_attr_appearance_type` via `gtk_text_attr_appearance_new()`.
- **Dependencies:**
  - Text model internals: `gtktextbtreeprivate.h`, `gtktextbufferprivate.h`, `gtktextiterprivate.h`, segment/tag internals.
  - Rendering/layout: Pango, GSK renderer (`gskpangoprivate.h`), snapshot/CSS internals.
  - Cache layer: `gtktextlinedisplaycacheprivate.h`.
- **Integration role:** Bridges buffer/BTrees and rendering. Converts line segments/tags/marks/children into `PangoLayout` + attributes, emits damage signals for view redraw, and drives visual cursor/selection behavior.
- **Risks:**
  - Complex invalidation paths (`invalidate`, `invalidate_range/y_range`, cursor-only invalidation) can desync cache vs geometry if changed incorrectly.
  - Preedit/index translation (`line_display_iter_to_index` / reverse) is easy to regress for IME and cursor movement.
  - Uses many private GTK internals; API/ABI assumptions are tightly coupled.
- **Study notes:**
  - Follow lifecycle first: `set_buffer()` signal wiring, `update_cursor_line()`, cache invalidation.
  - Then trace display build pipeline: `gtk_text_layout_create_display()` -> attrs/segments -> `PangoLayout`.
  - Finally trace paint path: `gtk_text_layout_snapshot()` + `render_para()` and block cursor handling.

## `sources/desktop/gtk/gtk/gtktextlayoutprivate.h`

- **Purpose:** Private declarations/struct layout for `GtkTextLayout` and `GtkTextLineDisplay`.
- **Important symbols/configuration:**
  - `struct _GtkTextLayout`: full mutable layout state (contexts, style, cursor flags, preedit fields, paddings, dimensions).
  - `struct _GtkTextLineDisplay`: cached rendered line metadata (`PangoLayout`, node cache, margins, cursor array, block cursor, flags).
  - Internal API for validation, invalidation, iter movement, snapshot, and MRU sizing.
- **Dependencies:** Public GTK headers plus private text attribute internals; forward-declares `GtkTextLine`/`GtkTextLineData`.
- **Integration role:** Contract shared by text layout, cache, and related text internals.
- **Risks:** Bitfields and internal structs are not stable API; misuse from outside GTK internals would be fragile.
- **Study notes:** Use this header as the map of responsibilities and state touched by `gtktextlayout.c`.

## `sources/desktop/gtk/gtk/gtktextlinedisplaycache.c`

- **Purpose:** Caching layer for `GtkTextLineDisplay` objects with MRU eviction and targeted invalidation.
- **Important symbols/configuration:**
  - `GtkTextLineDisplayCache`: `GSequence sorted_by_line`, `GHashTable line_to_display`, `GQueue mru`, `cursor_line`, delayed eviction source.
  - Tunables: `DEFAULT_MRU_SIZE=250`, `BLOW_CACHE_TIMEOUT_SEC=20`.
  - Key APIs: `..._get()`, `..._invalidate_*()`, `..._delay_eviction()`, `..._set_cursor_line()`, `..._set_mru_size()`.
- **Dependencies:** `GtkTextLayout` creation/update hooks and BTree line/y lookup internals.
- **Integration role:** Performance-critical mediator between repeated line queries and expensive display recreation; also coordinates cursor/child update freshness.
- **Risks:**
  - Invalidation correctness is subtle (line/range/y-range/cursor-only).
  - Deferred GC via idle queue (`purge_in_idle`) can hide lifetime bugs if references are mishandled.
  - Sorted-by-line search relies on line-number ordering assumptions.
- **Study notes:** Start with `gtk_text_line_display_cache_get()` hit/miss paths, then inspect each invalidation strategy and cursor-line transitions.

## `sources/desktop/gtk/gtk/gtktextlinedisplaycacheprivate.h`

- **Purpose:** Private API surface for the line display cache.
- **Important symbols/configuration:** Declares constructor/destructor, retrieval, all invalidation variants, eviction delay, cursor-line setter, MRU size setter.
- **Dependencies:** Includes `gtktextlayoutprivate.h` for `GtkTextLayout`, `GtkTextLineDisplay`, `GtkTextLine`, `GtkTextIter`.
- **Integration role:** Narrow interface consumed by `gtktextlayout.c`.
- **Risks:** Callers must choose correct invalidation granularity; wrong variant can cause stale render or unnecessary churn.
- **Study notes:** Keep this header open while reading cache call sites in layout code.

## `sources/desktop/gtk/gtk/gtktextmark.c`

- **Purpose:** `GtkTextMark` object implementation and its backing BTree segment behavior.
- **Important symbols/configuration:**
  - GObject properties: `name` (construct-only), `left-gravity` (construct-only).
  - `gtk_mark_segment_new()` creates zero-width mark segment with right-gravity default.
  - Segment classes: `gtk_text_right_mark_type` and `gtk_text_left_mark_type`.
  - Segment callbacks: `mark_segment_delete_func`, `mark_segment_cleanup_func`, `mark_segment_check_func`.
- **Dependencies:** Strong coupling to `GtkTextLineSegment` and `GtkTextBTree` internals.
- **Integration role:** Binds public mark API semantics (visibility, gravity, deletion state, buffer access) to low-level segment storage and movement.
- **Risks:**
  - Finalizing a mark still in a buffer logs a warning about ownership misuse.
  - Gravity and segment-type mapping are fundamental to insertion-point behavior; regressions affect cursor and selection semantics.
- **Study notes:** Track the dual identity: GObject facade (`GtkTextMark`) vs embedded line segment (`mark->segment`).

## `sources/desktop/gtk/gtk/gtktextmark.h`

- **Purpose:** Public API declaration for `GtkTextMark`.
- **Important symbols/configuration:**
  - Public constructors/getters: `gtk_text_mark_new()`, visibility, name, deleted state, buffer, gravity.
  - Type macros and autoptr cleanup.
- **Dependencies:** Public GTK include boundary enforcement (`__GTK_H_INSIDE__` / `GTK_COMPILATION`).
- **Integration role:** User-facing text-buffer bookmark API that maps to internal segment machinery.
- **Risks:** Header intentionally hides internals; external code should not rely on private `segment` field behavior.
- **Study notes:** Compare with `gtktextmark.c` to understand which semantics are stable API vs internal implementation detail.

## `sources/desktop/gtk/gtk/gtktextmarkprivate.h`

- **Purpose:** Private mark-segment definitions used by text internals.
- **Important symbols/configuration:**
  - `GTK_IS_TEXT_MARK_SEGMENT` macro checks segment class pointer.
  - `struct _GtkTextMarkBody`: object pointer, name, owning tree/line, visibility, non-deleteable flag.
  - `_gtk_mark_segment_set_tree()` for internal attachment.
- **Dependencies:** Private text types and layout internals.
- **Integration role:** Shared schema between mark object code and generic segment/BTtree code.
- **Risks:** Direct segment-type pointer checks are brittle if type wiring changes.
- **Study notes:** Essential when reading segment union usage in `gtktextsegmentprivate.h`.

## `sources/desktop/gtk/gtk/gtktextprivate.h`

- **Purpose:** Private class/API for `GtkText` (entry-like single-line widget), not `GtkTextBuffer` paragraph layout.
- **Important symbols/configuration:**
  - `GtkTextClass` virtual/action signal handlers (`activate`, cursor movement/editing, clipboard ops, overwrite toggle, emoji, undo/redo).
  - Internal helpers for layout text, IM context reset, positions, key controller.
- **Dependencies:** `gtktext.h`, event controller, IM context.
- **Integration role:** Internal control surface for text-entry widget behavior and input method integration.
- **Risks:** Easy confusion with `GtkTextView`/`GtkTextLayout` internals due to naming overlap.
- **Study notes:** Treat as separate subsystem from multi-line BTree layout files in this group.

## `sources/desktop/gtk/gtk/gtktextsegment.c`

- **Purpose:** Core segment manipulation for text BTree lines, especially character and tag-toggle segments.
- **Important symbols/configuration:**
  - `gtk_text_line_segment_split()` handles split-at-iter semantics with gravity-aware zero-width handling.
  - Character segment APIs: `_gtk_char_segment_new*`, split/cleanup/delete/check functions.
  - Toggle segment APIs: `_gtk_toggle_segment_new/free`, delete/cleanup/line-change funcs.
  - Segment class vtables: `gtk_text_char_type`, `gtk_text_toggle_on_type`, `gtk_text_toggle_off_type`.
- **Dependencies:** BTree internals, iter internals, tag/tagtable, layout-private types.
- **Integration role:** Low-level storage invariants for text content and tag boundaries; consumed by buffer editing and layout/style resolution.
- **Risks:**
  - UTF-8 boundary/count correctness is critical (`byte_count` vs `char_count`).
  - Toggle node-count bookkeeping (`inNodeCounts`) must stay balanced across deletes/moves.
  - Cleanup merge/cancel logic affects style range correctness.
- **Study notes:** Verify invariants mentally: adjacent char segments should merge; zero-width toggles/marks obey gravity and deletion rules.

## `sources/desktop/gtk/gtk/gtktextsegmentprivate.h`

- **Purpose:** Private type system for all line segments and segment class callbacks.
- **Important symbols/configuration:**
  - `GtkTextTagInfo`, `GtkTextToggleBody`, `GtkTextLineSegmentClass`, `GtkTextLineSegment` union layout.
  - Function pointer contracts: split/delete/cleanup/lineChange/check.
  - Segment bodies include chars/toggle/mark/paintable/child widget anchors.
- **Dependencies:** Public text/tag headers + private mark/child internals.
- **Integration role:** Structural backbone for BTree text line representation; shared across mark, layout, tag, and child-object code.
- **Risks:** Union-backed variable-size allocations are error-prone; each segment kind must honor callback contracts and size assumptions.
- **Study notes:** Read this before any segment implementation file; it defines the invariants every segment type must satisfy.

