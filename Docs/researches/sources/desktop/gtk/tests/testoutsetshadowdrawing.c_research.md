# Research: sources/desktop/gtk/tests/testoutsetshadowdrawing.c

Source group: `group-010719-b9218c0fe02e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/tests/testiconview.c`
- **Purpose:** Stress/demo harness for deprecated `GtkIconView` behaviors: custom renderers, selection, editing, DnD, popovers, bulk insert/remove, oversized icons.
- **Key symbols/config:** 5-column `GtkListStore` (`pixbuf,text,int,markup,toggle`), `fill_model()`, `add_n_items()`, `swap_rows()`, context menu via `GtkGestureClick` + `gtk_popover_new()`, DnD targets with `GTK_TYPE_TREE_ROW_DATA`.
- **Dependencies/integration:** GTK4 + GDK pixbuf; shares one model between `GtkIconView` and `GtkTreeView` to compare behavior.
- **Risks/quirks:** Multiple leaks (`pixbuf`/scaled pixbufs not always unref’d; `g_strdup_printf` passed directly in places), final UI bug: second `icon_list = gtk_icon_view_new()` replaces pane end child and can orphan earlier tree view setup.
- **Study notes:** Good reference for old icon-view APIs and for migration checks to `GtkGridView`/`GtkListView`.

### `sources/desktop/gtk/tests/testinfobar.c`
- **Purpose:** Interactive demo of `GtkInfoBar` properties and response handling.
- **Key symbols/config:** `on_info_bar_response()` handles `GTK_RESPONSE_CLOSE` and custom `RESPONSE_UNREVEAL`; bidirectional bindings from toggles/combo to `visible`, `revealed`, `show-close-button`, `message-type`.
- **Dependencies/integration:** `GtkApplication` lifecycle; shows property binding-heavy test style.
- **Risks/quirks:** Combo `active` (int) bound directly to enum property assumes enum ordering.
- **Study notes:** Clear example of property binding for rapid widget state testing.

### `sources/desktop/gtk/tests/testinhibitshortcuts.c`
- **Purpose:** Tests `GdkToplevel` system-shortcut inhibition/restore.
- **Key symbols/config:** `gdk_toplevel_inhibit_system_shortcuts()`, `restore_system_shortcuts()`, sync UI from `notify::shortcuts-inhibited`.
- **Dependencies/integration:** Needs realized native surface (`gtk_native_get_surface()` after `gtk_widget_realize()`).
- **Risks/quirks:** Behavior depends on compositor/window-system support; inconsistent checkbox state used as pending indicator.
- **Study notes:** Useful for platform capability verification around global shortcut grabs.

### `sources/desktop/gtk/tests/testkineticscrolling.c`
- **Purpose:** Compare kinetic scrolling on viewport-wrapped non-scrollables vs native scrollables (`TreeView`, `TextView`).
- **Key symbols/config:** Three scrolled windows with `gtk_scrolled_window_set_kinetic_scrolling(TRUE)`; treeview DnD enabled.
- **Dependencies/integration:** GTK widgets + DnD content formats.
- **Risks/quirks:** Deprecated APIs (`GtkTreeView` family), infinite loop with manual main context.
- **Study notes:** Handy tactile test for touchpad/touch kinetic behavior consistency.

### `sources/desktop/gtk/tests/testlevelbar.c`
- **Purpose:** Demonstrates `GtkLevelBar` offsets, custom CSS offset class, animated value cycling, mode toggle.
- **Key symbols/config:** Offsets `LOW/HIGH/full/my-offset`; CSS `levelbar block.my-offset`; timer updates every 100ms.
- **Dependencies/integration:** CSS provider on display; timeout-driven UI updates.
- **Risks/quirks:** No explicit unref for CSS provider; relies on global display.
- **Study notes:** Good compact sample for semantic thresholds and custom levelbar styling.

### `sources/desktop/gtk/tests/testlist.c`
- **Purpose:** Exhaustive `GtkListBox` playground for sorting/filtering/headers/selection/activation/row mutation.
- **Key symbols/config:** Custom `Row` subclass with `sort_id`; callbacks `sort_cb`, `filter_cb`, `update_header_cb`; dynamic row add/change/visibility.
- **Dependencies/integration:** CSS styling of list rows; mixed simple and complex row content.
- **Risks/quirks:** Several leaked strings from `g_strdup_printf` passed without free; header label set with transient allocation; legacy test quality not production-safe.
- **Study notes:** Strong reference for classic listbox callback contracts and row state updates (`gtk_list_box_row_changed`).

### `sources/desktop/gtk/tests/testlist2.c`
- **Purpose:** Animated insertion/removal in `GtkListBox` using `GtkRevealer`.
- **Key symbols/config:** Remove path (`remove_this_row` -> revealer hide -> `row_unrevealed` remove), add path (`add_row_below` -> insert revealer -> `row_revealed` unwrap).
- **Dependencies/integration:** Relies on parent/child hierarchy manipulations and temporary refs.
- **Risks/quirks:** Uses container assumptions (`gtk_box_remove` on row content) that must match row structure.
- **Study notes:** Practical pattern for smooth row transitions without custom list model.

### `sources/desktop/gtk/tests/testlist3.c`
- **Purpose:** `GtkListBox` row reordering via drag-and-drop controllers.
- **Key symbols/config:** `GtkDragSource` `prepare` returns `GTK_TYPE_LIST_BOX_ROW`; `drag_begin` sets drag icon; `GtkDropTarget` re-inserts source at target index.
- **Dependencies/integration:** Event controllers + listbox row APIs.
- **Risks/quirks:** DnD payload is widget object; requires same-process/object lifetime assumptions.
- **Study notes:** Clean minimal DnD row move implementation in GTK4 controller model.

### `sources/desktop/gtk/tests/testlist4.c`
- **Purpose:** Tests row activation through `GAction` on `GtkListBoxRow` plus fallback signal activation.
- **Key symbols/config:** Custom `GtkApplication` subclass; window action map with no-param/string/int actions; rows call `gtk_actionable_set_action_name/target`.
- **Dependencies/integration:** Integrates listbox activation with action framework (`win.*` action namespace).
- **Risks/quirks:** Several `g_strdup_printf` results not freed.
- **Study notes:** Good reference for action-based row activation patterns.

### `sources/desktop/gtk/tests/testlistdnd.c`
- **Purpose:** Comprehensive list-family model/view test across `GtkGridView`, `GtkListView`, `GtkColumnView`, and tree via `GtkTreeListModel`, with editable labels.
- **Key symbols/config:** Custom `TestObject` GObject (`string`,`number`,`allow-children`); factory setup/bind/unbind pairs; hierarchical child model generator.
- **Dependencies/integration:** GListModel ecosystem, selection models, list item factories, tree expander.
- **Risks/quirks:** `text_changed` writes object property on every notify; potential churn. Indentation typo suggests quick-test code style.
- **Study notes:** High-value file for understanding GTK4 list architecture and reusable factory patterns.

### `sources/desktop/gtk/tests/testlistview-animating.c`
- **Purpose:** Compare animated behavior of `GtkListView` vs `GtkListBox` under frequent random insert/remove plus periodic sorter reversal.
- **Key symbols/config:** Timers `do_stuff` (100ms) and `revert_sort` (3s); store items carry `"counter"`/`"message"` object data; numeric sorter via expression.
- **Dependencies/integration:** `GtkSortListModel`, `GtkSingleSelection`, `gtk_list_box_bind_model`.
- **Risks/quirks:** Uses object data instead of typed model object; weak type safety.
- **Study notes:** Useful for visual regressions in list animation/stability under churn.

### `sources/desktop/gtk/tests/testlistview.c`
- **Purpose:** Large file-browser-like test: async directory expansion, filtering, custom selection model over `GFileInfo` attributes, thumbnail/icon updates.
- **Key symbols/config:** `FileInfoSelection` implements `GListModel` + `GtkSelectionModel`; async throttling (`active/pending` directory lists); `RowData` per-listitem with cancellable thumbnail query.
- **Dependencies/integration:** `GtkDirectoryList`, `GtkTreeListModel`, `GtkFilterListModel`, `GtkCustomFilter`, `GtkListView`, `GtkStatusbar`.
- **Risks/quirks:** Manual global concurrency bookkeeping is fragile; many attribute-string conventions (`filechooser::*`) are ad hoc; statusbar uses tick callback polling.
- **Study notes:** Core example for advanced GTK4 model composition and async row data binding/unbinding discipline.

### `sources/desktop/gtk/tests/testlockbutton.c`
- **Purpose:** `GtkLockButton` test/screenshot tool with fake `GPermission`.
- **Key symbols/config:** `GTestPermission` overrides acquire/release sync+async; control panel mutates permission state; snapshot pipeline renders widget to PNG.
- **Dependencies/integration:** `GtkBuilder` UI + external CSS input args; GSK renderer snapshot APIs.
- **Risks/quirks:** Requires valid argv paths; no argument validation; screenshot timing depends on invalidate cycle.
- **Study notes:** Valuable for custom `GPermission` behavior modeling and render-to-texture screenshot flow.

### `sources/desktop/gtk/tests/testlogout.c`
- **Purpose:** Exercises session inhibition APIs on `GtkApplication`.
- **Key symbols/config:** Toggle computes `GtkApplicationInhibitFlags`, calls `gtk_application_inhibit/uninhibit`, tracks inhibitor cookie in button data.
- **Dependencies/integration:** Requires session registration (`register-session=TRUE`).
- **Risks/quirks:** Effective behavior depends on desktop/session manager support.
- **Study notes:** Good practical map of inhibit flags and UI state locking while active.

### `sources/desktop/gtk/tests/testmenubutton.c`
- **Purpose:** Tests menu button/popover alignment behavior and `GMenuModel` integration.
- **Key symbols/config:** Global `menubuttons` list; combo callbacks set popover `halign`/`valign`; dynamic menu items with optional icon attribute.
- **Dependencies/integration:** `GtkMenuButton`, `GtkPopover`, `GMenu`.
- **Risks/quirks:** Vertical combo initializes with `INITIAL_HALIGN` (likely typo); global list never freed.
- **Study notes:** Simple harness for alignment regression checks.

### `sources/desktop/gtk/tests/testmodelbutton.c`
- **Purpose:** Internal `GtkModelButton` behavior/style test with role/iconic property toggles and action activation.
- **Key symbols/config:** Includes private header `gtkmodelbuttonprivate.h`; CSS checks subnodes and `button.model`; binds combo/toggle to `role` and `iconic`.
- **Dependencies/integration:** Uses action `app.beep`.
- **Risks/quirks:** Source has compile issues (`gtk_box_append(GTK_BOX(widget), box)` where `widget` is window; missing semicolon after `gtk_window_present(...)`), plus private API dependence.
- **Study notes:** Treat as internal/fragile test, not external API example.

### `sources/desktop/gtk/tests/testmountoperation.c`
- **Purpose:** CLI-driven exerciser for `GtkMountOperation` dialogs: ask-password, ask-question, show-processes, RTL.
- **Key symbols/config:** `GOptionEntry` flags control requested fields; `got_reply()` prints resulting data and password-save mode.
- **Dependencies/integration:** `gtk_mount_operation_new(NULL)`; signal emission by name for mount op prompts.
- **Risks/quirks:** Typo in output (“Anymous”); `else if (G_MOUNT_OPERATION_UNHANDLED)` condition is constant-like and suspicious.
- **Study notes:** Good for validating mount prompt permutations without actual mount backend.

### `sources/desktop/gtk/tests/testnativecontrols.c`
- **Purpose:** Demonstrates `GtkHeaderBar:use-native-controls` in multiple app windows.
- **Key symbols/config:** Top window spawns side window; both set native controls on header bars.
- **Dependencies/integration:** `GtkApplication` multi-window behavior.
- **Risks/quirks:** Platform-specific visual effect (only meaningful where native controls integration exists).
- **Study notes:** Minimal reproducer for native titlebar control behavior.

### `sources/desktop/gtk/tests/testnotebookdnd.c`
- **Purpose:** Notebook DnD stress test: reorder, detach to new windows, inter-notebook grouping, nested notebooks, drop-to-delete.
- **Key symbols/config:** Group names (`GROUP_A/B`), `create-window` handler, tab add action widget, drop target for `GTK_TYPE_NOTEBOOK_PAGE` with idle removal.
- **Dependencies/integration:** Heavy `GtkNotebook` API coverage, including detachable/reorderable tabs and popup menus.
- **Risks/quirks:** `remove_in_idle` assumes parent removable via `gtk_box_remove`; complex parentage could break assumptions.
- **Study notes:** Strong reference for tab detachment/group interoperability tests.

### `sources/desktop/gtk/tests/testnouiprint.c`
- **Purpose:** Non-UI print operation example drawing directly via Cairo/Pango.
- **Key symbols/config:** `draw_page()` paints shapes/text; print operation action is `PRINT` with predefined settings.
- **Dependencies/integration:** GtkPrintOperation + Cairo + Pango.
- **Risks/quirks:** No explicit `gtk_init()` call in this file; depends on toolkit behavior/environment.
- **Study notes:** Minimal pattern for headless-ish print rendering path.

### `sources/desktop/gtk/tests/testoutsetshadowdrawing.c`
- **Purpose:** Visual test for CSS `box-shadow` rendering edge cases (offsets, blur, radius, CSD-like shadow).
- **Key symbols/config:** Large inline CSS with classes `.one`..`.five`, `.b1`; undecorated window and fixed spacing layout.
- **Dependencies/integration:** CSS provider at application priority.
- **Risks/quirks:** Purely visual/manual; hard-coded red color and large margins.
- **Study notes:** Good regression fixture for shadow rasterization and clipping.

### `sources/desktop/gtk/tests/testoverlay.c`
- **Purpose:** Multi-scenario `GtkOverlay` test suite: margins, custom child positioning, fill alignment, scrolling interaction, builder loading, input stacking, dynamic hover behavior.
- **Key symbols/config:** Scenario builders `test_nonzerox`, `test_relative`, `test_fullwidth`, `test_scrolling`, `test_builder`, `test_chase`, `test_stacking`, `test_input_stacking`; `get-child-position` hook.
- **Dependencies/integration:** Overlay + grid/text/scrolledwindow combinations; CSS class theming.
- **Risks/quirks:** Reads local `testoverlay.c` contents for text; infinite loop.
- **Study notes:** Canonical exploratory harness for overlay geometry and input/event layering.

### `sources/desktop/gtk/tests/testoverlaystyleclass.c`
- **Purpose:** Checks overlay child style classes and positioning (including custom `get-child-position`) under scrolled context.
- **Key symbols/config:** CSS trims border sides with `.top/.bottom/.left/.right`; prints child pointers and labels with addresses.
- **Dependencies/integration:** `GtkOverlay` + `GtkScrolledWindow`.
- **Risks/quirks:** Mostly diagnostic output; pointer-text labels are unstable across runs.
- **Study notes:** Useful for debugging overlay child placement and style class assignment expectations.

### `sources/desktop/gtk/tests/testperf.c`
- **Purpose:** CLI performance harness running a GTK command repeatedly, capturing Sysprof trace, extracting `gtk` mark duration for `"style"`.
- **Key symbols/config:** `--runs`; sets `GTK_TRACE_FD` and `GTK_DEBUG_AUTO_QUIT=1`; parses syscap frames via cursor condition.
- **Dependencies/integration:** `sysprof-capture` API + `GSubprocess`.
- **Risks/quirks:** No return at end of `main`; error handling uses `g_error` (abort); assumes child emits expected mark.
- **Study notes:** Good template for automated perf sampling across multiple runs with min/max/avg summary.

### `sources/desktop/gtk/tests/testplacesview.c`
- **Purpose:** Minimal launcher for internal `GtkPlacesView`.
- **Key symbols/config:** Includes private header `gtkplacesviewprivate.h`; window hosts `gtk_places_view_new()`.
- **Dependencies/integration:** Internal GTK widget, likely not stable public API.
- **Risks/quirks:** Private API coupling; test-only relevance.
- **Study notes:** Primarily a smoke test for widget instantiation/rendering.

### `sources/desktop/gtk/tests/testpopover.c`
- **Purpose:** Popover/menu testbed combining menu models, nested popover menus, builder-defined popovers, and runtime property toggles.
- **Key symbols/config:** Large action table (`entries`), three menu buttons with different popover construction paths, controls for `hexpand`, `vexpand`, `autohide`, direction, alignment.
- **Dependencies/integration:** `GtkBuilder` files `popover.ui`/`popover2.ui`; action group on window.
- **Risks/quirks:** Requires external UI files in working dir (`GTK_SRCDIR` handling).
- **Study notes:** Useful to compare popover menu construction APIs and behavior parity.

### `sources/desktop/gtk/tests/testpopup.c`
- **Purpose:** Popover appearance/position playground (arrow, offset, side, shadow classes).
- **Key symbols/config:** CSS classes `no-shadow`..`shadow4`; bindings to `has-arrow` and `position`; dropdown-driven class switching.
- **Dependencies/integration:** `GtkMenuButton` + custom `GtkPopover`.
- **Risks/quirks:** Visual test only; style behavior theme/compositor-dependent.
- **Study notes:** Focused repro for popover shadow and offset rendering behavior.

### `sources/desktop/gtk/tests/testprint.c`
- **Purpose:** Two-part printing demo: direct drawing export and custom print operation subclass export.
- **Key symbols/config:** `request_page_setup()` alters page 2 to landscape A5; `draw_page()` cairo/pango sample; uses `TestPrintFileOperation`.
- **Dependencies/integration:** Depends on `testprintfileoperation.[ch]`.
- **Risks/quirks:** Hard-coded outputs `test.pdf` and `test2.pdf` in cwd.
- **Study notes:** Good bridge from simple print callbacks to subclassed reusable print ops.

### `sources/desktop/gtk/tests/testprintfileoperation.c`
- **Purpose:** Implements `TestPrintFileOperation`, a `GtkPrintOperation` subclass that prints a source file with header and page numbers.
- **Key symbols/config:** Overrides `begin_print`, `draw_page`, `end_print`; computes `lines_per_page` from printable height; splits file into lines.
- **Dependencies/integration:** Used by `testprint.c`.
- **Risks/quirks:** No error handling for `g_file_get_contents`; assumes non-empty input; `lines_per_page` could become problematic with tiny page/font.
- **Study notes:** Clear example of lifecycle hooks in `GtkPrintOperation` subclassing.

### `sources/desktop/gtk/tests/testprintfileoperation.h`
- **Purpose:** Public header for `TestPrintFileOperation` type and API.
- **Key symbols/config:** Type macros, struct layout (includes internal fields), constructor + font-size setter declarations.
- **Dependencies/integration:** Included by `testprint.c` and implementation.
- **Risks/quirks:** Exposes internal struct fields directly (not opaque), reducing ABI flexibility.
- **Study notes:** Historical style header; modern APIs often hide instance fields.

### `sources/desktop/gtk/tests/testrevealer.c`
- **Purpose:** Matrix demo of `GtkRevealer` transition types/directions and duration effects.
- **Key symbols/config:** Multiple toggles bound to each revealer’s `reveal-child`; covers `NONE`, `CROSSFADE`, slide/swing in all directions.
- **Dependencies/integration:** Grid layout with fixed filler labels to stabilize geometry.
- **Risks/quirks:** Infinite loop with no close condition handling.
- **Study notes:** Quick visual catalog of revealer transitions for regression checks.

### `sources/desktop/gtk/tests/testrevealer2.c`
- **Purpose:** Realistic sidebar reveal/hide in app window, with animation enable/disable tied to global settings.
- **Key symbols/config:** Headerbar toggle controls `GtkRevealer:reveal-child`; switch bound to `GtkSettings:gtk-enable-animations`.
- **Dependencies/integration:** `GtkApplication`; singleton window reuse on re-activate.
- **Risks/quirks:** Global animation setting mutation affects entire process UI behavior.
- **Study notes:** Better product-like revealer usage than the synthetic transition matrix.

### `sources/desktop/gtk/tests/testscale.c`
- **Purpose:** Demonstrates `GtkScale` marks, labels, fill-level, orientation flipping, inversion, range trough toggle.
- **Key symbols/config:** Global `scales` GSList; callbacks `flip`, `invert`, `trough`, `extra`; varied mark label positions and markup.
- **Dependencies/integration:** Classic range/scale APIs and mark annotations.
- **Risks/quirks:** Global mutable state and manual list management; test-only lifecycle.
- **Study notes:** Good reference for mark APIs and dynamic orientation changes.

### `sources/desktop/gtk/tests/testscrolledge.c`
- **Purpose:** Tests scrolled-window edge signals (`edge-reached`, `edge-overshot`) with lazy-loading pattern.
- **Key symbols/config:** On bottom overshot shows overlay popup + spinner, schedules delayed `add_rows`.
- **Dependencies/integration:** `GtkOverlay` above `GtkScrolledWindow` + `GtkListBox`.
- **Risks/quirks:** Timer-based fake loading; no cancellation path if window closes mid-timeout.
- **Study notes:** Solid demonstration of infinite-scroll UX trigger mechanics.

### `sources/desktop/gtk/tests/testscrolledwindow.c`
- **Purpose:** Broad scrolled-window behavior lab: scrollable policies, content min/max sizing, kinetic scrolling, popover-contained scrollers.
- **Key symbols/config:** Controls for viewport `hscroll-policy/vscroll-policy`; spin bindings to content size props; dynamic list add/remove in popover scroller.
- **Dependencies/integration:** Uses `GtkViewport`, `GtkScrolledWindow`, `GtkPopover`, `GtkListBox`.
- **Risks/quirks:** Heavy imperative setup; no explicit teardown; manual infinite loop.
- **Study notes:** Useful “knob board” for scrolled-window property interactions.

### `sources/desktop/gtk/tests/testscrolltofocus.c`
- **Purpose:** Verifies `GtkViewport:scroll-to-focus` by hosting large grid of entries in scrolled viewport.
- **Key symbols/config:** 20x20 entry grid; explicit viewport with scrolled adjustments; `scroll-to-focus=TRUE`.
- **Dependencies/integration:** `GtkScrolledWindow` + `GtkViewport` + `GtkGrid`.
- **Risks/quirks:** Main loop uses non-blocking iteration (`FALSE`) in infinite loop, potentially busy-spinning.
- **Study notes:** Minimal reproducer for focus-driven autoscroll behavior.

### `sources/desktop/gtk/tests/testsections.c`
- **Purpose:** Tests sectioned models and headers across `GtkListView`, `GtkGridView`, `GtkColumnView`, including async file-line ingestion and section dumping.
- **Key symbols/config:** Sort model with primary string sorter + section sorter (`get_first`), optional header factory toggle, async buffered read pipeline (`load_file`).
- **Dependencies/integration:** `GtkStringList`, `GtkSortListModel`, section model APIs, stack switcher with multiple views.
- **Risks/quirks:** Global `done_reading`; async reading logic can grow buffer repeatedly; timeout-based section dump races avoided only by flag.
- **Study notes:** High-value file for section-header mechanics and large incremental model feeding.

### `sources/desktop/gtk/tests/testselectionmode.c`
- **Purpose:** Recreates “selection mode” UX (header style changes + multi-select check reveal) using custom `GtkListBoxRow`.
- **Key symbols/config:** `SelectableRow` subclass wraps check in `GtkRevealer`; enter/leave callbacks toggle headerbar classes, list selection mode, activation mode; actions `win.select-all/none`.
- **Dependencies/integration:** Builder file `selectionmode.ui`; action group on window.
- **Risks/quirks:** Assumes every list child is `SelectableRow`; state-flag manipulation (`unset selected`) is unconventional.
- **Study notes:** Useful pattern for list-based selection-mode UX without switching widget types.

### `sources/desktop/gtk/tests/testsensitive.c`
- **Purpose:** Demonstrates sensitivity propagation and state-flag diagnostics.
- **Key symbols/config:** Button can directly disable sibling container; switch bidirectionally bound to container `sensitive`; prints state flag transitions.
- **Dependencies/integration:** Basic widget state APIs and `state-flags-changed`.
- **Risks/quirks:** Infinite loop; debug logging only.
- **Study notes:** Good quick probe for state flag semantics (`INSENSITIVE`, `FOCUSED`, etc.).

### `sources/desktop/gtk/tests/testsounds.c`
- **Purpose:** Simple media playback test for button-triggered UI sounds.
- **Key symbols/config:** `play()` creates `GtkMediaFile` from `tests/*.oga`, sets volume, starts playback, unreferences on `notify::ended`.
- **Dependencies/integration:** GTK media stream stack and local sound files.
- **Risks/quirks:** Relative path dependency; no error handling for missing/unsupported media.
- **Study notes:** Tiny example for fire-and-forget sound playback wiring.

### `sources/desktop/gtk/tests/testspinbutton.c`
- **Purpose:** Spinbutton wrap/orientation stress test over increasingly large numeric ranges.
- **Key symbols/config:** Creates two windows (horizontal/vertical spin orientation); per-spin `GtkAdjustment` with large max values; global window count controls loop exit.
- **Dependencies/integration:** Uses `close-request` to terminate when both windows closed.
- **Risks/quirks:** Potential numeric/UX edge behaviors at very large ranges; deprecated style test loop.
- **Study notes:** Good for regression around spinbutton rendering and wrapping with extreme limits.

### `sources/desktop/gtk/tests/testsplitheaders.ui`
- **Purpose:** Builder UI fixture for split headerbars/sidebar-main layout sizing.
- **Key symbols/config:** Window with composite titlebar (`GtkBox` + two `GtkHeaderBar`s + separator), content split (`GtkListBox` sidebar + `GtkScrolledWindow` main form), two `GtkSizeGroup`s aligning header/content widths.
- **Dependencies/integration:** Consumed by test code elsewhere (not in provided snippet) via GtkBuilder.
- **Risks/quirks:** Static fixture; behavior depends on external controller code binding widgets like `decorations`, `layout-entry`.
- **Study notes:** Useful reference for size-group-based synchronized split-pane/header geometry.

