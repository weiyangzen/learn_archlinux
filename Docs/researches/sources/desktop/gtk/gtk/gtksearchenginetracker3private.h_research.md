# Research: sources/desktop/gtk/gtk/gtksearchenginetracker3private.h

Source group: `group-010550-5d636a3a95ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkscrolledwindow.c`
- **Purpose:** Full `GtkScrolledWindow` implementation: child wrapping (`GtkViewport` fallback), scrollbar policy/layout, wheel/touch/pan/swipe scrolling, kinetic deceleration, overshoot/undershoot rendering, overlay indicators, and keybinding-driven scrolling.
- **Important symbols/config:** `GtkScrolledWindowPrivate`; properties (`hadjustment`, `vadjustment`, policy, placement, frame, min/max content, kinetic/overlay, propagate-natural-* , child); signals (`scroll-child`, `move-focus-out`, `edge-overshot`, `edge-reached`); constants like `MAX_OVERSHOOT_DISTANCE`, `DECELERATION_FRICTION`, `MAGIC_SCROLL_FACTOR`, indicator fade timings.
- **Dependencies:** Core GTK widget lifecycle (`measure`, `size_allocate`, `snapshot`, `map/unmap/realize`), `GtkAdjustment`, `GtkScrollable`, `GtkScrollbar`, gestures/controllers (`drag`, `pan`, `swipe`, `long-press`, scroll/motion controllers), kinetic scrolling helper (`gtkkineticscrollingprivate.h`), CSS node APIs.
- **Integration role:** Central scrolling container behavior used by many high-level widgets; bridges input events to adjustments and visual feedback; adapts non-scrollable children through auto-viewport.
- **Risks:** Complex visibility/allocation loop can regress edge layouts; RTL + `window_placement` paths are easy to break; overshoot/unclamped adjustment sync is subtle; many timers/tick callbacks require careful cleanup to avoid leaks/state desync.
- **Study notes:** Trace event flow in order: gesture/scroll callbacks -> `_gtk_scrolled_window_set_adjustment_value()` -> adjustment signals -> snapshot (overshoot/undershoot). Focus on `gtk_scrolled_window_size_allocate()` and indicator lifecycle (`setup_indicator/remove_indicator`).

## `sources/desktop/gtk/gtk/gtkscrolledwindow.h`
- **Purpose:** Public API for `GtkScrolledWindow`.
- **Important symbols/config:** `GtkCornerType`, `GtkPolicyType`, constructors/getters/setters for adjustments, policies, placement, frame, kinetic/overlay scrolling, min/max content sizing, natural-size propagation, child management.
- **Dependencies:** `GtkWidget`, `GtkAdjustment`, `GtkEditable`-style GObject API conventions.
- **Integration role:** Stable external contract used by applications and other GTK widgets.
- **Risks:** API docs imply behavior that is partly policy-dependent (e.g., increments and external scrollbars); callers can misuse min/max constraints.
- **Study notes:** Map each API here to implementation paths in `gtkscrolledwindow.c` when debugging behavior mismatches.

## `sources/desktop/gtk/gtk/gtkscrollinfo.c`
- **Purpose:** Implements lightweight `GtkScrollInfo` boxed type for computing target viewport offsets to bring an area into view.
- **Important symbols/config:** `GtkScrollInfo` with manual `ref_count`, per-orientation `enabled[]`; `default_scroll_info`; `gtk_scroll_info_compute_for_orientation()` and `gtk_scroll_info_compute_scroll()`.
- **Dependencies:** GLib boxed type/refcount patterns; `GtkOrientation`; `cairo_rectangle_int_t`; `math.h` (`ceil`/`floor`).
- **Integration role:** Shared utility for “scroll into view” logic with optional axis disabling.
- **Risks:** Manual refcount (non-atomic) assumes single-threaded GTK usage; integer/float boundary rounding may produce off-by-one behavior at edges.
- **Study notes:** Verify call sites to ensure disabled-axis semantics are expected (`return viewport_origin` unchanged).

## `sources/desktop/gtk/gtk/gtkscrollinfo.h`
- **Purpose:** Public API for `GtkScrollInfo` (since 4.12).
- **Important symbols/config:** type macro `GTK_TYPE_SCROLL_INFO`; ctor/ref/unref; horizontal/vertical enable toggles.
- **Dependencies:** GDK/GTK base headers, `GtkOrientation` enums.
- **Integration role:** Exposes configuration object for callers that want non-default scrolling behavior.
- **Risks:** Public API is minimal; advanced behavior is private-only (compute helpers), so consumers may assume more capabilities than provided.
- **Study notes:** Use with private compute helpers indirectly through GTK internals, not app-side direct geometry math.

## `sources/desktop/gtk/gtk/gtkscrollinfoprivate.h`
- **Purpose:** Private geometry compute API for `GtkScrollInfo`.
- **Important symbols/config:** `gtk_scroll_info_compute_scroll()`, `gtk_scroll_info_compute_for_orientation()`.
- **Dependencies:** `gtkscrollinfo.h`, Cairo rectangle types.
- **Integration role:** Internal bridge used by widgets/containers needing precise viewport target calculations.
- **Risks:** Private header means no ABI/API guarantees; downstream internal users must track GTK changes.
- **Study notes:** Pair with implementation to understand exact “bring area into view” rules and rounding.

## `sources/desktop/gtk/gtk/gtksearchbar.c`
- **Purpose:** `GtkSearchBar` widget implementation: reveal/hide search UI, connect entry, capture key events from another widget, optional close button.
- **Important symbols/config:** properties (`search-mode-enabled`, `show-close-button`, `child`, `key-capture-widget`); internal widgets (`GtkRevealer`, `GtkCenterBox`, close button); `capture_widget_key_handled()` logic; automatic `GtkSearchEntry` integration.
- **Dependencies:** `GtkRevealer`, `GtkEventControllerKey`, `GtkSearchEntry`/`GtkEditable`, buildable interface.
- **Integration role:** UX component for incremental search toggled by typing/Ctrl+F-style app action flows.
- **Risks:** If no entry connected, keystroke capture warns and no behavior; event forwarding logic differs for `GtkSearchEntry` vs generic editable; bubble-phase capture may conflict with upstream key handling expectations.
- **Study notes:** Follow state transitions through `notify::reveal-child` callback and capture-controller setup/teardown to debug “search bar not appearing” cases.

## `sources/desktop/gtk/gtk/gtksearchbar.h`
- **Purpose:** Public API for `GtkSearchBar`.
- **Important symbols/config:** create widget, connect editable entry, toggle search mode/close button, set/get key capture widget, set/get child.
- **Dependencies:** `GtkWidget`, `GtkEditable`.
- **Integration role:** Application-facing search UI control surface.
- **Risks:** API allows setting child without connecting intended entry unless child is directly editable.
- **Study notes:** For non-direct entry hierarchies, `gtk_search_bar_connect_entry()` is required explicitly.

## `sources/desktop/gtk/gtk/gtksearchengine.c`
- **Purpose:** Base/composite internal search engine object orchestrating backend engines (native tracker/quartz + model fallback), deduplicating hits, and forwarding lifecycle signals.
- **Important symbols/config:** `GtkSearchEnginePrivate` fields (`native`, `model`, running flags/errors, `hits` hash table, `query`); signals (`hits-added`, `finished`, `error`); hit dedupe (`search_hit_hash/equal` using `GFile`).
- **Dependencies:** GLib/GObject signals, `GtkQuery`, `GtkFileSystemModel`, backend private headers.
- **Integration role:** Shared backend abstraction for file chooser/search surfaces; hides platform/backend details.
- **Risks:** `update_status()` only checks `native_running` for overall running state, ignoring `model_running` (possible completion-timing bug if both backends active); `recursive` field exists but unused in shown code.
- **Study notes:** Validate behavior when both native and model engines are configured; inspect signal ordering under mixed success/error cases.

## `sources/desktop/gtk/gtk/gtksearchenginemodel.c`
- **Purpose:** Simple in-memory/model-based search backend over `GtkFileSystemModel`.
- **Important symbols/config:** `do_search()` idle callback, `info_matches_query()` filter (display name, hidden exclusion, `gtk_query_matches_string`), emits one `hits-added` batch then `finished`.
- **Dependencies:** `GListModel`, `GFileInfo`, file chooser utils (`_gtk_file_info_get_file`), query matching API.
- **Integration role:** Fallback/local backend when native indexing backend is unavailable or supplemented.
- **Risks:** Full linear scan on idle can be costly for large models; no chunked yield once running; hidden files always filtered here regardless of higher-level preferences.
- **Study notes:** Performance tuning would likely start by chunking loop iterations or integrating cancellation checks inside `do_search()`.

## `sources/desktop/gtk/gtk/gtksearchenginemodelprivate.h`
- **Purpose:** Private type/macros and constructor declaration for model backend.
- **Important symbols/config:** `GTK_TYPE_SEARCH_ENGINE_MODEL`, `_gtk_search_engine_model_new()`.
- **Dependencies:** `gtksearchengineprivate.h`, `gtkfilesystemmodelprivate.h`.
- **Integration role:** Internal-only construction/typing glue.
- **Risks:** Uses legacy GObject macros (`G_TYPE_INSTANCE_GET_CLASS`) in private API; modernization opportunity only if broader codebase aligns.
- **Study notes:** Mostly structural; logic is in `.c`.

## `sources/desktop/gtk/gtk/gtksearchengineprivate.h`
- **Purpose:** Internal base class contract for search engines and search hits.
- **Important symbols/config:** `GtkSearchEngineClass` vfuncs (`set_query/start/stop`), signals (`hits_added/finished/error`), `GtkSearchHit { GFile *file; GFileInfo *info; }`, helper APIs for emit/dup/free and model attachment.
- **Dependencies:** `GtkQuery`, `GtkFileSystemModel`, GIO.
- **Integration role:** Core abstraction enabling multiple pluggable search backends behind unified signaling.
- **Risks:** Header’s `finished` class signal signature omits `got_results` arg while implementation emits a boolean; potential documentation/type confusion for maintainers.
- **Study notes:** Keep this header and `gtksearchengine.c` signal definitions synchronized when modifying ABI/internal callbacks.

## `sources/desktop/gtk/gtk/gtksearchenginequartz.c`
- **Purpose:** macOS Spotlight-backed search backend using Objective-C `NSMetadataQuery`.
- **Important symbols/config:** mixed ObjC/GObject bridge (`ResultReceiver` + `GtkSearchEngineQuartz`), observers for update/progress/finished notifications, predicate built from query text and optional scoped path.
- **Dependencies:** Cocoa (`NSMetadataQuery`, notifications), GDK macOS guards, GTK private search engine API.
- **Integration role:** Native macOS backend for indexed full-text/name search.
- **Risks:** `submitHits()` iterates from index 0 on every update/progress and increments `submitted_hits` by total result count each time, which may overcount and stop early; string interpolation in NSPredicate (`*%s*`) should be reviewed for escaping behavior.
- **Study notes:** Validate duplicate handling and max-hit logic under large dynamic result sets; composite engine dedupe masks some duplication symptoms.

## `sources/desktop/gtk/gtk/gtksearchenginequartzprivate.h`
- **Purpose:** Private type declaration for Quartz backend.
- **Important symbols/config:** `GTK_TYPE_SEARCH_ENGINE_QUARTZ`, `_gtk_search_engine_quartz_new()`.
- **Dependencies:** base search engine private API.
- **Integration role:** Internal constructor/type glue for macOS path.
- **Risks:** Platform-guarded behavior can drift if non-mac builds never compile/test this path regularly.
- **Study notes:** Ensure CI/build coverage includes macOS Objective-C compilation.

## `sources/desktop/gtk/gtk/gtksearchenginetracker3.c`
- **Purpose:** Tracker3 SPARQL-backed backend for Linux indexed search.
- **Important symbols/config:** SPARQL query templates (`SEARCH_QUERY`, `SEARCH_RECURSIVE_QUERY`), batch delivery size `N_RESULT_BATCH_ITEMS`, async execution (`tracker_sparql_statement_execute_async`), idle batching via `handle_cursor_idle_cb`.
- **Dependencies:** `libtracker-sparql`, GIO cancellable, GTK query API, GLib main loop.
- **Integration role:** Primary native search backend when Tracker3 is available.
- **Risks:** Minimum query length hardcoded (`strlen <= 1` skipped) may surprise callers; cancellation resets pending state but async callback race handling must remain correct; content-type fallback uses `"application/text"` which may be semantically odd.
- **Study notes:** Follow lifecycle: `start` binds params -> async execute -> cursor idle batching -> `cursor_data_free` emits `finished`. Good place to tune responsiveness and batch size tradeoffs.

## `sources/desktop/gtk/gtk/gtksearchenginetracker3private.h`
- **Purpose:** Private final-type declaration and constructor for Tracker3 backend.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GtkSearchEngineTracker3, ...)`, `gtk_search_engine_tracker3_new()`.
- **Dependencies:** base search engine private API.
- **Integration role:** Internal entrypoint for enabling Tracker3-backed search in composite engine.
- **Risks:** Compile-time optional backend (`HAVE_TRACKER3`) means runtime capability matrix varies by build.
- **Study notes:** Keep backend selection logic in `gtksearchengine.c` consistent with this private interface.

