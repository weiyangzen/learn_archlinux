# Research: sources/desktop/gtk/gtk/gtkpanedhandleprivate.h

Source group: `group-010543-aefadd44431e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtknumericsorter.c`
- **Purpose:** Implements `GtkNumericSorter` (`GtkSorter` subclass) that evaluates a `GtkExpression` per item and compares numeric results.
- **Important symbols/config:** `GtkNumericSorter` fields (`sort_order`, `expression`), properties `expression`/`sort-order`, `gtk_numeric_sorter_compare()`, `gtk_numeric_sort_keys_new()`, macro-generated typed key classes (`NUMERIC_SORT_KEYS`), NaN handling for float/double.
- **Dependencies:** `GtkSorter` internals (`gtksorterprivate.h`), `GtkExpression`, `GValue` numeric getters, GLib type system and ordering enums.
- **Integration role:** Provides both direct comparator path and sort-key path; emits `gtk_sorter_changed_with_keys()` on expression/order changes so list models can re-sort efficiently.
- **Risks:** Expression type must be numeric; otherwise logs critical and degrades to equality. Evaluation failures are intentionally pushed to end. Macro-heavy code is harder to audit; compatibility helper casts in generated code are fragile-looking.
- **Study notes:** Compare behavior between `compare()` and key comparators (especially descending + NaN + default values) when debugging ordering inconsistencies.

## `sources/desktop/gtk/gtk/gtknumericsorter.h`
- **Purpose:** Public API for `GtkNumericSorter`.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE`, constructor, expression getter/setter, sort-order getter/setter.
- **Dependencies:** `GtkExpression`, `GtkSorter`, `GtkSortType`.
- **Integration role:** Exposes the sorter for list/filter/sort model stacks.
- **Risks:** API allows nullable expression; callers must handle “no-op/equal” sorting semantics.
- **Study notes:** Pair with `.c` to understand when property changes trigger full reorder vs inversion.

## `sources/desktop/gtk/gtk/gtkopenuriportal.c`
- **Purpose:** Async integration with `xdg-desktop-portal` OpenURI/OpenFile/OpenDirectory DBus APIs.
- **Important symbols/config:** Singleton proxy `openuri`, `init_openuri_portal()`, `OpenUriData`, async chain (`open_async` → exported window handle → portal call → `Response` signal), cancellation path sends `Request.Close`.
- **Dependencies:** GIO DBus (`GDBusConnection`, `GTask`), generated `xdp-dbus.h` proxy, `GtkWindow` handle export, Unix FD passing (`GUnixFDList`) on native files.
- **Integration role:** Backend used by GTK to open files/folders/URIs safely in sandboxed/portal environments.
- **Risks:** Portal version gating (requires >=3; scheme check path uses >=5). Many async ownership edges (signal unsubscribe, cancel handler, handle replacement) can leak or double-complete if altered incorrectly.
- **Study notes:** Trace task layering carefully: inner portal task completion is bridged to outer API task (`data->task`) in `open_uri_done()`.

## `sources/desktop/gtk/gtk/gtkopenuriportal.h`
- **Purpose:** Internal/public-ish declarations for portal open helpers.
- **Important symbols/config:** `GtkOpenuriFlags` (`ASK`, `WRITABLE`), async open/open_uri start+finish APIs, availability and capability checks.
- **Dependencies:** `GtkWindow`, `GFile`, `GCancellable`, `GAsyncReadyCallback`.
- **Integration role:** Thin API surface consumed by higher-level URI opening paths.
- **Risks:** Flag semantics differ between URI and file/folder calls (e.g., writable/ask only for non-folder file flows).
- **Study notes:** Match finish function to the exact async starter; source-tag checks enforce this.

## `sources/desktop/gtk/gtk/gtkorientable.c`
- **Purpose:** Implements `GtkOrientable` interface behavior and property definition.
- **Important symbols/config:** Interface property `orientation`, wrappers `gtk_orientable_set_orientation/get_orientation`, runtime CSS orientation update for widgets.
- **Dependencies:** GObject interface system, `GtkWidget` private orientation updater.
- **Integration role:** Shared orientation contract used by container/widgets (e.g., paned, box-like controls).
- **Risks:** Implementers must actually expose/handle `orientation` property correctly; wrapper assumes property exists.
- **Study notes:** CSS class side effects (`horizontal`/`vertical`) come from widget orientation updates, not from interface itself.

## `sources/desktop/gtk/gtk/gtkorientable.h`
- **Purpose:** Declares `GtkOrientable` interface API/macros.
- **Important symbols/config:** Type macros, iface struct, set/get orientation functions.
- **Dependencies:** `GtkWidget`, `GtkOrientation`.
- **Integration role:** Standard interface include for orientation-capable widgets.
- **Risks:** Legacy-style macros (`GET_IFACE`) and interface casting require correct type registration by implementers.
- **Study notes:** Used by `GtkPaned` via property override.

## `sources/desktop/gtk/gtk/gtkoverlay.c`
- **Purpose:** Implements `GtkOverlay` container: one main child + stacked overlay children.
- **Important symbols/config:** `child` property, `get-child-position` signal/default handler, snapshot clipping helper, buildable child type `"overlay"`, per-overlay API (`add/remove`, measure/clip flags proxies).
- **Dependencies:** `GtkWidget` child list APIs, `GtkOverlayLayout` manager, `GtkBuildable`, snapshot/render pipeline.
- **Integration role:** High-level UI primitive for badges/floating controls over primary content.
- **Risks:** Main child is measured differently from overlay children; misuse of measure/clip flags can cause unexpected overflow or sizing.
- **Study notes:** Positioning contract is signal-driven; custom placement should hook `get-child-position`.

## `sources/desktop/gtk/gtk/gtkoverlay.h`
- **Purpose:** Public API for `GtkOverlay`.
- **Important symbols/config:** Constructor, main child accessors, overlay add/remove, per-overlay measure/clip toggles.
- **Dependencies:** `GtkWidget`.
- **Integration role:** User-facing container API.
- **Risks:** `remove_overlay` must not be used on main child; implementation enforces this.
- **Study notes:** Child property corresponds only to main content child.

## `sources/desktop/gtk/gtk/gtkoverlaylayout.c`
- **Purpose:** Layout manager + layout child implementation backing `GtkOverlay`.
- **Important symbols/config:** `GtkOverlayLayoutChild` properties `measure` and `clip-overlay`, measurement logic includes main child plus opted-in overlays, allocation via `"get-child-position"` signal, CSS edge class updates (`left/right/top/bottom`).
- **Dependencies:** `GtkLayoutManager`, `GtkLayoutChild`, `GtkOverlay`, widget private child iteration, Graphene rect helpers.
- **Integration role:** Encapsulates overlay-specific geometry semantics and style-class state.
- **Risks:** Relies on overlay signal returning valid allocations; edge-class detection depends on exact boundary equality.
- **Study notes:** Overlay clipping is acted on in `gtkoverlay.c` snapshot stage, not directly in layout allocation.

## `sources/desktop/gtk/gtk/gtkoverlaylayout.h`
- **Purpose:** Declares `GtkOverlayLayout` and `GtkOverlayLayoutChild` APIs.
- **Important symbols/config:** Final type declarations, child property setter/getters.
- **Dependencies:** `GtkLayoutManager` base types.
- **Integration role:** Documents and exposes layout child knobs used by `GtkOverlay` helpers.
- **Risks:** Not intended as a generic reusable manager; assumes host widget is `GtkOverlay`.
- **Study notes:** Mostly consumed indirectly through `GtkOverlay` convenience methods.

## `sources/desktop/gtk/gtk/gtkpadcontroller.c`
- **Purpose:** `GtkEventController` subclass mapping tablet pad events (buttons/ring/strip/dial/modes) to `GActionGroup` actions.
- **Important symbols/config:** `GtkPadController` fields (`action_group`, `pad`, `action_entries`), event filter/handler, match resolution (`index`/`mode` allow `-1` wildcard), Wayland feedback updates on mode switches.
- **Dependencies:** GDK pad event APIs, Gio actions, event-controller framework, optional Wayland-specific API.
- **Integration role:** Bridges low-level pad hardware input to app-defined semantic actions.
- **Risks:** Action parameter type expectations for axis events (`double`) must match action definitions; mixing pad-specific and “all pads” controllers on same window can be nondeterministic (documented).
- **Study notes:** Entry insertion keeps priority ordering by mode/index; first match wins.

## `sources/desktop/gtk/gtk/gtkpadcontroller.h`
- **Purpose:** Public declarations for pad controller and pad action entry schema.
- **Important symbols/config:** `GtkPadActionType` enum (includes dial), `GtkPadActionEntry`, constructor and action mapping APIs.
- **Dependencies:** `GdkDevice`, `GtkEventController`, `GActionGroup`.
- **Integration role:** App-facing API for tablet pad customization.
- **Risks:** `label` is user-visible and may be used by compositor feedback; should be localized.
- **Study notes:** Use `set_action_entries()` for bulk setup, then targeted `set_action()` overrides.

## `sources/desktop/gtk/gtk/gtkpaned.c`
- **Purpose:** Implements `GtkPaned` split container with draggable separator, keyboard interaction, accessibility range, and buildable compatibility.
- **Important symbols/config:** Core properties (`position`, `position-set`, min/max, resize/shrink per side, `wide-handle`, orientation), keybinding signals (focus cycling/move/accept/cancel), drag gestures (touch + pointer), `gtk_paned_compute_position()` and allocation/measurement logic.
- **Dependencies:** `GtkOrientable`, gesture/event controllers, custom handle widget, accessibility range interface, CSS/style change hooks, buildable interface.
- **Integration role:** Central GTK split-pane widget for resizable two-child layouts.
- **Risks:** Position math depends on prior allocation and resize/shrink flags; RTL/horizontal logic in drag and allocation is easy to regress. Focus-cycling across nested paneds is complex and recursion-sensitive.
- **Study notes:** For sizing bugs, follow flow: measure children → compute min/max/pos → allocate handle/start/end → notify properties.

## `sources/desktop/gtk/gtk/gtkpaned.h`
- **Purpose:** Public API for `GtkPaned`.
- **Important symbols/config:** Constructor, start/end child setters/getters, resize/shrink controls, divider position APIs, wide-handle toggle.
- **Dependencies:** `GtkWidget`, `GtkOrientation`.
- **Integration role:** Stable widget API consumed by app code and UI builders.
- **Risks:** Naming asymmetry (`start/end`) vs old builder child types (`start`/`end`) can confuse legacy code.
- **Study notes:** Negative position in setter means “unset” (recompute automatically).

## `sources/desktop/gtk/gtk/gtkpanedhandle.c`
- **Purpose:** Internal separator/handle widget used by `GtkPaned`.
- **Important symbols/config:** `snapshot` renders CSS icon, `contains` expands hit area unless wide-handle, css name `"separator"`.
- **Dependencies:** GTK CSS internals (`GtkCssStyle`, boxes), Graphene geometry, parent `GtkPaned`.
- **Integration role:** Encapsulates interactive/visual handle behavior separate from paned logic.
- **Risks:** Hit-testing depends on parent wide-handle state and border box geometry; subtle UX regressions possible if CSS metrics change.
- **Study notes:** Finalize explicitly unparents children if any were attached.

## `sources/desktop/gtk/gtk/gtkpanedhandleprivate.h`
- **Purpose:** Private type declaration for `GtkPanedHandle`.
- **Important symbols/config:** Type macros, struct/class layouts, constructor prototype.
- **Dependencies:** `GtkWidget`, enum headers.
- **Integration role:** Internal linkage between paned implementation and handle widget.
- **Risks:** Private header; external use would be ABI-fragile.
- **Study notes:** Keeps handle out of public API surface.

## `sources/desktop/gtk/gtk/gtkpango.c`
- **Purpose:** GTK/Pango utility layer for attribute parsing, AT-SPI-style attribute export, text granularity extraction, and color-glyph detection.
- **Important symbols/config:** `_gtk_pango_attr_list_merge()`, XML attribute parser (`gtk_pango_attribute_start_element` + `attribute_from_text`), enum-to-string converters, default/run/font attribute exporters, `gtk_pango_get_string_at()` with character/word/sentence/line/paragraph granularity.
- **Dependencies:** Pango layout/log attrs/iterators, `GtkBuilder` parsing helpers, GDK RGBA conversion, GLib containers.
- **Integration role:** Shared helper code for builder markup handling and accessibility text backends.
- **Risks:** Large attribute switch is maintenance-heavy; partial backward-compat parsing paths (e.g., underline/baseline-shift) can mask malformed input. Offset handling mixes UTF-8 char offsets with byte indices; correctness relies on careful conversions.
- **Study notes:** Granularity extraction uses Pango cursor/word/sentence boundaries, not simple Unicode codepoint slicing.

## `sources/desktop/gtk/gtk/gtkpangoprivate.h`
- **Purpose:** Private declarations for `gtkpango.c` helpers.
- **Important symbols/config:** parser data struct, merge/parser/attribute conversion APIs, run/default attribute APIs, text extraction and color-glyph checks.
- **Dependencies:** `GtkBuildable`, `GtkAccessibleText`, Pango/Cairo headers.
- **Integration role:** Internal contract used by GTK text/accessibility/builder components.
- **Risks:** Private API shape ties multiple internal modules; signature changes ripple widely.
- **Study notes:** Good index for locating Pango-related utility entry points in GTK internals.

