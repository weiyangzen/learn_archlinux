# Research: sources/desktop/gtk/gtk/gtktextviewchildprivate.h

Source group: `group-010561-0c716a44496b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtktexttag.c`
- **Purpose:** Implements `GtkTextTag` (`GObject`) as the styling/behavior unit applied to `GtkTextBuffer` ranges.
- **Important symbols/config:** Massive property registry (`PROP_*`) for text appearance, layout, editing, and corresponding `*-set` flags; `gtk_text_tag_set_property/get_property`; `gtk_text_tag_changed`; priority APIs (`gtk_text_tag_get_priority`, `gtk_text_tag_set_priority`); `_gtk_text_tag_array_sort`.
- **Dependencies:** GObject property system, Pango font/typography APIs, `GdkRGBA`, `GtkTextAttributes`, `GtkTextTagTable` internals (`_gtk_text_tag_table_tag_changed`).
- **Integration role:** Central bridge between user-visible tag properties and internal `GtkTextAttributes`; emits table-level change notifications so `GtkTextView`/layout can recompute rendering and geometry.
- **Risks:**  
  - High property complexity; easy to break `*-set` semantics vs value semantics.  
  - Frequent notifications/signals per property set can cause churn (comment notes potential batching optimization).  
  - Some inversion semantics (`fallback` -> `no_fallback`, `allow-breaks` -> `no_breaks`) are easy to misuse.  
  - `PROP_TABS` has an inline FIXME about potential leak risk.
- **Study notes:** Track `size_changed` propagation paths; verify font-mask logic (`set_font_desc_fields`, `notify_set_changed`) when modifying font property behavior.

## `sources/desktop/gtk/gtk/gtktexttag.h`
- **Purpose:** Public API/type declaration for `GtkTextTag`.
- **Important symbols/config:** Type macros, opaque-ish `GtkTextTag` with private pointer, public methods (`new`, `get/set_priority`, `changed`), autoptr cleanup.
- **Dependencies:** `gdk/gdk.h`, GTK enums/types.
- **Integration role:** Public contract used by `GtkTextBuffer`, `GtkTextTagTable`, and app code.
- **Risks:** ABI-sensitive legacy macros (`GET_CLASS` style) must remain stable.
- **Study notes:** Pair with `.c` and private header to map which internals are intentionally hidden.

## `sources/desktop/gtk/gtk/gtktexttagprivate.h`
- **Purpose:** Internal `GtkTextTagPrivate` layout and text-tag helper declarations.
- **Important symbols/config:** `GtkTextTagPrivate` fields: owning table, name, `GtkTextAttributes *values`, priority, many bitfield “set” flags, `accumulative_margin`; private helpers for applying/sorting tags and “affects_*” checks.
- **Dependencies:** `gtktextattributesprivate.h`, GTK core internals.
- **Integration role:** Shared internal contract across text subsystem files that need direct tag internals.
- **Risks:** Bitfield additions/reordering can break assumptions in other internal code; comment about `name` ownership looks historically stale vs current finalize behavior.
- **Study notes:** Cross-check helpers’ implementations in other files when debugging attribute merge behavior.

## `sources/desktop/gtk/gtk/gtktexttagtable.c`
- **Purpose:** Implements `GtkTextTagTable`, the container/registry for tags attached to buffers.
- **Important symbols/config:** Signals `tag-changed`, `tag-added`, `tag-removed`; storage split between named tags (`GHashTable`) and anonymous tags (`GSList` + `anon_count`); buffer tracking list; `seen_invisible` optimization flag.
- **Dependencies:** `GtkBuildable`, `GtkTextTag` private internals, text-buffer private hook `_gtk_text_buffer_notify_will_remove_tag`.
- **Integration role:** Governs tag lifecycle, uniqueness-by-name, priority consistency, and fanout notifications to buffers/views.
- **Risks:**  
  - Iteration disallows structural mutation.  
  - Uses internal “hack” callbacks into text buffer before removal; coupling risk.  
  - Visibility optimization (`seen_invisible`) is monotonic and may over-approximate after later changes.
- **Study notes:** Priority maintenance relies on tag-side `gtk_text_tag_set_priority` and table-wide foreach delta adjustments.

## `sources/desktop/gtk/gtk/gtktexttagtable.h`
- **Purpose:** Public API for tag table creation, lookup, add/remove, iteration, size.
- **Important symbols/config:** `GtkTextTagTableForeach`, type macros, exported methods.
- **Dependencies:** `gtktexttag.h`.
- **Integration role:** App-facing and buffer-facing table management API.
- **Risks:** Caller must avoid add/remove during `foreach`.
- **Study notes:** Signal behavior is defined in `.c`, not here; keep both in view when auditing event flows.

## `sources/desktop/gtk/gtk/gtktexttagtableprivate.h`
- **Purpose:** Private hooks for buffer integration and internal visibility query.
- **Important symbols/config:** `_add_buffer`, `_remove_buffer`, `_tag_changed`, `_affects_visibility`.
- **Dependencies:** public tag table/tag types.
- **Integration role:** Internal coupling point between `GtkTextTagTable` and `GtkTextBuffer`/view internals.
- **Risks:** Private API stability is internal-only; refactors must update all callers.
- **Study notes:** Good entry points for tracing buffer-table synchronization.

## `sources/desktop/gtk/gtk/gtktexttypes.c`
- **Purpose:** Small shared text-type utilities/constants.
- **Important symbols/config:** `_gtk_text_unknown_char_utf8` (U+FFFC replacement-object marker), `gtk_text_unknown_char_utf8_gtk_tests_only`, `gtk_text_byte_begins_utf8_char`.
- **Dependencies:** minimal, from `gtktexttypesprivate.h`.
- **Integration role:** Used by text internals to represent embedded non-character objects and inspect UTF-8 byte boundaries.
- **Risks:** UTF-8 helper is low-level bit check; callers must validate pointer bounds.
- **Study notes:** U+FFFC convention is important for serialization/debug output behavior.

## `sources/desktop/gtk/gtk/gtktexttypesprivate.h`
- **Purpose:** Private shared declarations/types for text engine internals.
- **Important symbols/config:** Forward declarations for btree/segments/marks; external segment-class symbols from multiple compilation units; UTF-8 constants/APIs.
- **Dependencies:** GTK core + `gtktexttagprivate.h`.
- **Integration role:** Common internal header stitching together text buffer/tree/layout subsystem pieces.
- **Risks:** Tight compile-time coupling; symbol drift across files can break linkage.
- **Study notes:** Use as subsystem map for navigating text internals.

## `sources/desktop/gtk/gtk/gtktextutil.c`
- **Purpose:** Text utility routines for drag icons and cursor geometry.
- **Important symbols/config:**  
  - Drag icon builders: `gtk_text_util_create_drag_icon`, `gtk_text_util_create_rich_drag_icon`.  
  - Line limiting (`DRAG_ICON_MAX_*`, ellipsis insertion).  
  - Block cursor geometry: `_gtk_text_util_get_block_cursor_location`.
- **Dependencies:** Pango layout APIs, GTK snapshot/render/CSS internals, `GtkTextLayout`, `GtkTextView` gutter width.
- **Integration role:** Shared rendering helpers used by text widgets for DnD visuals and cursor drawing correctness.
- **Risks:** Complex bidi/line-end cursor logic; subtle RTL and zero-width character handling can regress easily.
- **Study notes:** Cursor function is a key hotspot for IME/bidi rendering bugs; test with mixed-direction and wrapped lines.

## `sources/desktop/gtk/gtk/gtktextutilprivate.h`
- **Purpose:** Private declarations for text utility helpers.
- **Important symbols/config:** Drag-icon APIs and block-cursor-location API.
- **Dependencies:** `gtktextbuffer.h` and core widget/text types.
- **Integration role:** Shared internal interface between `GtkTextView`, `GtkEntry`, and text layout code.
- **Risks:** Private API means no ABI guarantee; keep callsites synchronized.
- **Study notes:** Start here when tracking where cursor rect or drag preview behavior is sourced.

## `sources/desktop/gtk/gtk/gtktextview.h`
- **Purpose:** Public API for `GtkTextView`.
- **Important symbols/config:**  
  - Enums: `GtkTextWindowType`, `GtkTextViewLayer`, `GtkTextExtendSelection`.  
  - Large class vfunc surface (cursor movement, selection, snapshot layers, IME, clipboard, emoji).  
  - Extensive geometry/scrolling/coordinate conversion APIs and default style setters/getters.
- **Dependencies:** `GtkWidget`, IM context, `GtkTextBuffer`, Pango types.
- **Integration role:** Primary public text editor/view widget interface layered over buffer/tag/layout subsystems.
- **Risks:** Broad API surface; behavioral changes can ripple across accessibility, keybindings, IME, and rendering.
- **Study notes:** Separate concerns: buffer model ops, view geometry ops, and style defaults often interact but are not equivalent.

## `sources/desktop/gtk/gtk/gtktextviewchild.c`
- **Purpose:** Internal widget managing `GtkTextView` child windows/gutters/overlays.
- **Important symbols/config:** Final type `GtkTextViewChild`; `window-type` construct-only property; overlay list (`Overlay` struct + `GQueue`); allocation and snapshot logic with offset handling.
- **Dependencies:** GTK widget internals/CSS node APIs, `GtkTextWindowType`.
- **Integration role:** Handles placement of one primary child plus arbitrary overlays in text/border windows, including scroll-offset compensation.
- **Risks:** Coordinate math differs by window type; mistakes produce overlay drift/clipping. Lifetime management mixes parent/unparent + refs for overlays and single child.
- **Study notes:** `gtk_text_view_child_set_offset` drives scroll-linked repositioning; check this first for misplaced overlays.

## `sources/desktop/gtk/gtk/gtktextviewchildprivate.h`
- **Purpose:** Private API for `GtkTextViewChild`.
- **Important symbols/config:** Internal constructor/accessors and child/overlay mutation functions.
- **Dependencies:** `gtkwidget.h`, `gtktextview.h`.
- **Integration role:** Consumed by `GtkTextView` internals to manage per-window containers.
- **Risks:** Internal-only API; changing semantics requires coordinated `GtkTextView` updates.
- **Study notes:** Good compact surface for understanding how text-view overlays are manipulated.

## `sources/desktop/gtk/gtk/gtktextviewprivate.h`
- **Purpose:** Private hooks into `GtkTextView` internals for CSS nodes, default attributes, key controller, attribute runs, and layout access.
- **Important symbols/config:** `gtk_text_view_get_text_node`, `gtk_text_view_get_selection_node`, `gtk_text_view_get_default_attributes`, `gtk_text_view_get_attributes_run`, `gtk_text_view_get_layout`.
- **Dependencies:** text attributes/layout private headers, CSS node internals.
- **Integration role:** Cross-file bridge for rendering/style/layout subsystems interacting with text view internals.
- **Risks:** Exposes deep internals; misuse can bypass invariants.
- **Study notes:** Use when tracing style resolution from tags/defaults into layout output.

## `sources/desktop/gtk/gtk/gtktogglebutton.c`
- **Purpose:** Implements `GtkToggleButton` behavior, state, grouping, and signal/property plumbing.
- **Important symbols/config:**  
  - Private state: linked-list style group pointers (`group_prev/group_next`), `active` bit.  
  - Properties: `active`, `group`; signal: `toggled`.  
  - Key methods: `gtk_toggle_button_set_active`, `gtk_toggle_button_set_group`, clicked/mnemonic overrides, accessible pressed state updates.
- **Dependencies:** `GtkButton` base class, accessibility APIs, action helper checks.
- **Integration role:** Reusable checkable button primitive (also supports radio-like exclusivity via group links).
- **Risks:**  
  - Grouping implementation is pointer-linked; cycle setup is documented undefined behavior.  
  - `clicked` suppresses toggling for active grouped buttons and actionable buttons; subtle interaction with actions.
- **Study notes:** Group mutual exclusion is enforced by recursively deactivating peers before activating target.

## `sources/desktop/gtk/gtk/gtktogglebutton.h`
- **Purpose:** Public type and API for toggle button creation/state/grouping.
- **Important symbols/config:** Type macros, class with `toggled` vfunc, constructors, `set/get_active`, `set_group`, deprecated `toggled()` emitter.
- **Dependencies:** `gtkbutton.h`.
- **Integration role:** Public contract for app/UI-builder usage.
- **Risks:** Deprecated emitter should not be used by apps; property/signal side effects are in `.c`.
- **Study notes:** Prefer `set_active` for state transitions to preserve accessibility/state flags/signal flow.

## `sources/desktop/gtk/gtk/gtktooltip.c`
- **Purpose:** Implements display-level tooltip controller (`GtkTooltip`) with delayed show/hide, query cycle, and positioning.
- **Important symbols/config:**  
  - Timeouts: `HOVER_TIMEOUT`, `BROWSE_TIMEOUT`, `BROWSE_DISABLE_TIMEOUT`.  
  - One tooltip object per display via `quark_current_tooltip`.  
  - Core flows: `_gtk_tooltip_handle_event`, `gtk_tooltip_run_requery`, `gtk_tooltip_position`, `gtk_tooltip_show_tooltip/hide_tooltip`.
- **Dependencies:** `GtkTooltipWindow`, `GtkNative`, event/surface APIs, widget query-tooltip signal path.
- **Integration role:** Central runtime engine for all GTK tooltip behavior; mediates between events, widget-provided content, and popup window lifecycle.
- **Risks:**  
  - Event-driven state machine with multiple timers; race/lifetime bugs are possible.  
  - Coordinate transforms across surface/native/widget spaces are delicate.  
  - Touchscreen intentionally excluded in `tooltips_enabled`.
- **Study notes:** Requery climbs parent chain until a widget accepts tooltip; important for complex composed widgets.

## `sources/desktop/gtk/gtk/gtktooltip.h`
- **Purpose:** Public tooltip content API.
- **Important symbols/config:** Setters for markup/text/icon/custom widget/tip area.
- **Dependencies:** GTK window types, `GdkPaintable`, `GIcon`.
- **Integration role:** Used in `query-tooltip` handlers to populate tooltip content/context area.
- **Risks:** Ownership/lifecycle of custom widgets must follow runtime behavior (window swaps content).
- **Study notes:** Public API is content-focused; timing/display is managed internally by `gtktooltip.c`.

## `sources/desktop/gtk/gtk/gtktooltipprivate.h`
- **Purpose:** Private tooltip runtime hooks.
- **Important symbols/config:** Event handling entry points, explicit hide, trigger query, coordinate picking helper, allocation/surface lifecycle helpers.
- **Dependencies:** `gtktooltip.h`, `gtknative.h`.
- **Integration role:** Called by widget/native internals to integrate tooltip controller with event loop and surface lifecycle.
- **Risks:** Internal entry points expect correct coordinate spaces and valid native/surface context.
- **Study notes:** `_gtk_widget_find_at_coords` is reused by tooltip logic to map surface coordinates to widget-local coordinates.

## `sources/desktop/gtk/gtk/gtktooltipwindow.c`
- **Purpose:** Implements tooltip popup widget (`GtkTooltipWindow`) as a `GtkWidget` + `GtkNative` popup surface with template-driven UI.
- **Important symbols/config:**  
  - Native interface methods for surface/renderer/transform/layout.  
  - Popup anchoring state (`rect`, anchors, hints, offsets) and relayout via `gdk_popup_present`.  
  - Content setters for label/image/custom widget; `relative_to` reparenting.
- **Dependencies:** GDK popup/surface APIs, GSK renderer, CSS box metrics, template resource `/org/gtk/libgtk/ui/gtktooltipwindow.ui`.
- **Integration role:** Concrete rendering/positioning backend used by `GtkTooltip` controller.
- **Risks:**  
  - Realize/map/unmap lifecycle must stay consistent with popup surface and transform callbacks.  
  - Custom widget replacement can recurse; code guards this explicitly.
- **Study notes:** `gtk_tooltip_window_present` + relayout path is key when tooltip parent/native geometry changes.

## `sources/desktop/gtk/gtk/gtktooltipwindowprivate.h`
- **Purpose:** Private declaration surface for tooltip window type and mutators.
- **Important symbols/config:** Constructor, present, content setters, anchoring/relative-to APIs.
- **Dependencies:** `gio/gio.h`, `gtkwindow.h`.
- **Integration role:** Internal API consumed by tooltip controller.
- **Risks:** Internal contract; changing args/semantics impacts tooltip runtime.
- **Study notes:** Anchoring API mirrors GDK popup concepts directly.

## `sources/desktop/gtk/gtk/gtktrashmonitor.c`
- **Purpose:** Internal singleton monitor for `trash:///` emptiness state and icon selection.
- **Important symbols/config:**  
  - Singleton `the_trash_monitor`.  
  - Async query using `G_FILE_ATTRIBUTE_TRASH_ITEM_COUNT`.  
  - File monitor + rate limiting (`UPDATE_RATE_SECONDS`, pending flag, timeout).  
  - Signal `trash-state-changed`.
- **Dependencies:** GIO (`GFile`, `GFileMonitor`, async query), GTK source naming helper.
- **Integration role:** Supplies dynamic trash-full/trash-empty icon state to GTK UI elements without expensive full directory enumeration.
- **Risks:**  
  - Backend-dependent behavior (gvfs trash URI/attribute availability).  
  - Event bursts are coalesced; short-lived transitions may be delayed.
- **Study notes:** Rate-limiting design is explicit to avoid flooding gvfsd-trash under heavy delete workloads.

## `sources/desktop/gtk/gtk/gtktrashmonitorprivate.h`
- **Purpose:** Private API/type declarations for trash monitor singleton.
- **Important symbols/config:** Type macros, `_get()`, `_get_icon()`, `_get_has_trash()`.
- **Dependencies:** `gio/gio.h`.
- **Integration role:** Internal consumers query current trash state or icon without reimplementing monitoring.
- **Risks:** Singleton lifetime and weak-pointer behavior must remain consistent with callers’ ref management.
- **Study notes:** `_gtk_trash_monitor_get()` returns a new ref each call; callers must unref.

