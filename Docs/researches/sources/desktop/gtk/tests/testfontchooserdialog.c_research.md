# Research: sources/desktop/gtk/tests/testfontchooserdialog.c

Source group: `group-010717-791ee4c0e9b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/tests/testentryicons.c`
- **Purpose:** Interactive GTK testbed for `GtkEntry` icon APIs (primary/secondary icons, tooltips, drag source, emoji icon, custom icon-like layout).
- **Important symbols/config:** `clear_pressed`, `set_blank`/`set_icon_name`/`set_gicon`/`set_texture`, `icon_pressed_cb`, `cssdata`, manual `done` loop via `quit_cb`.
- **Dependencies:** GTK4 (`GtkEntry`, `GtkPasswordEntry`, `GtkGestureClick`, CSS provider), GDK (`GdkTexture`, content provider), icon theme/resource paths.
- **Integration role:** Regression/demo coverage for entry icon behavior, RTL direction handling, icon sensitivity/tooltip/press signals.
- **Risks:** Hardcoded resource path (`/org/gtk/libgtk/...network-workgroup.png`) may fail outside expected install; repeated check-button toggles rely on grouped behavior; manual main loop style is test-oriented.
- **Study notes:** Compare entry-internal icons vs manually composed icon row (`GtkBox + GtkImage`) for focus/border behavior and click handling.

### `sources/desktop/gtk/tests/testerrors.c`
- **Purpose:** Validates X11 error trapping semantics in GDK across sync/non-sync, nested traps, and multiple displays.
- **Important symbols/config:** `test_error_trapping`, `gdk_x11_display_error_trap_push/pop/pop_ignored`, explicit X11 calls that trigger `BadWindow`/`BadValue`.
- **Dependencies:** X11 (`Xlib.h`), GDK X11 backend (`x11/gdkx.h`), GTK init.
- **Integration role:** Backend correctness test for X11 error routing and trap stack behavior.
- **Risks:** X11-specific; not meaningful on Wayland-only contexts; uses deprecated APIs (explicitly ignored); assumes specific X error behavior.
- **Study notes:** Good reference for trap nesting ownership rules (“innermost active trap gets error”) and for round-trip vs non-round-trip request timing.

### `sources/desktop/gtk/tests/testexpand.c`
- **Purpose:** Visual test for `hexpand`/`vexpand` behavior inside nested `GtkBox` and `GtkGrid`.
- **Important symbols/config:** `on_toggle_hexpand`, `on_toggle_vexpand`, `create_box_window`, `create_grid_window`, optional `RTL` env handling.
- **Dependencies:** GTK layout widgets and toggle signals.
- **Integration role:** Manual verification of expansion negotiation across container types.
- **Risks:** Infinite main loop with no quit path; test-only ergonomics; expansion effect depends on window size/layout pressure.
- **Study notes:** Useful minimal sample to isolate expand flags from alignment and margins.

### `sources/desktop/gtk/tests/testfilechooser.c`
- **Purpose:** Legacy `GtkFileChooserDialog` exerciser with filters, shortcuts, choices, initial selection, and control window for edge cases.
- **Important symbols/config:** `response_cb`, `set_current_folder`, `set_filename`, option parsing (`--action`, `--multiple`, RTL, initial file/folder), `notify::filter`, auxiliary control window callbacks.
- **Dependencies:** GTK file chooser/dialog APIs, GIO `GFile`, GLib `GOption`.
- **Integration role:** Broad compatibility/regression harness for file chooser behavior and error reporting paths.
- **Risks:** Deprecated surface (`G_GNUC_BEGIN_IGNORE_DEPRECATIONS`); hardcoded test paths (`/nonexistent`, `/usr/...`, `/usr/share/pixmaps`); UI behavior depends on platform file portal/backend.
- **Study notes:** Good map of chooser API coverage: filters, choice APIs, shortcut folders, selection introspection, remap/remount-style lifecycle.

### `sources/desktop/gtk/tests/testfiledialog.c`
- **Purpose:** Exercises modern async `GtkFileDialog` APIs for open/save/select and multi-select variants, including text-file encoding metadata.
- **Important symbols/config:** finish callbacks (`open_done`, `save_text_done`, etc.), `add_text_filters`, cancellable timeout (`--timeout`), action dispatch via CLI string matching.
- **Dependencies:** GTK4 `GtkFileDialog`, GIO async patterns (`GAsyncResult`, `GCancellable`, `GFile`, `GListModel`), GLib options.
- **Integration role:** API coverage for new dialog abstraction and async completion/error handling.
- **Risks:** `action = argv[1]` without argc guard beyond parse context; action string parsing is permissive/quirky (`g_pattern_match_simple` + separator check); global `done` flag means single operation per run.
- **Study notes:** Clear reference for finish-function signatures, especially text open/save returning encoding and line ending.

### `sources/desktop/gtk/tests/testfilelauncher.c`
- **Purpose:** Validates `GtkFileLauncher` async launch of files passed on command line.
- **Important symbols/config:** `launched_cb`, per-arg `gtk_file_launcher_set_file` + `gtk_file_launcher_launch`.
- **Dependencies:** GTK file launcher, GIO `GFile`, top-level window lifecycle.
- **Integration role:** Smoke test for desktop launcher integration.
- **Risks:** No explicit wait for all launch callbacks beyond toplevel window count loop; success path prints little, so silent failures rely on callback timing.
- **Study notes:** Minimal launcher usage sample for commandline paths (`g_file_new_for_commandline_arg`).

### `sources/desktop/gtk/tests/testflowbox.c`
- **Purpose:** Comprehensive interactive harness for `GtkFlowBox` behavior: item sets, selection, filtering, sorting, spacing, orientation, alignment.
- **Important symbols/config:** `items_type`, `populate_flowbox_*`, `filter_func`, `sort_func`, control callbacks (`*_changed`, `*_toggled`), `on_child_activated`.
- **Dependencies:** GTK widgets (`GtkFlowBox`, `GtkScrolledWindow`, controls), Pango wrapping, GLib object data for item IDs.
- **Integration role:** High-coverage exploratory test for flowbox layout/interaction semantics.
- **Risks:** Large item counts (`N_ITEMS=1000`, including large images) can stress performance/memory; uses global `the_flowbox`; manual event loop.
- **Study notes:** Strong reference for runtime reconfiguration patterns (filter/sort funcs swap, dynamic repopulation) and focus/selection edge cases.

### `sources/desktop/gtk/tests/testfontchooserdialog.c`
- **Purpose:** Tests `GtkFontButton`/`GtkFontChooser` notifications, activation, optional monospace filtering, and chooser level flags.
- **Important symbols/config:** `monospace_filter`, `notify_font_cb`, `level_changed`, checkbuttons bound to `GtkFontChooserLevel` flags, optional `--monospace`.
- **Dependencies:** GTK font chooser APIs, Pango; optional Fontconfig/PangoFT branch (`HAVE_PANGOFT`) for custom font map from CLI files.
- **Integration role:** Debug harness for font selection metadata and feature-level toggles.
- **Risks:** `if (argc > 0)` in PangoFT block likely intended as user-supplied files (includes argv[0]); deprecated APIs suppressed.
- **Study notes:** Useful for understanding chooser level bitmask behavior and custom font-map injection path.

### `sources/desktop/gtk/tests/testfontoptions.c`
- **Purpose:** Demonstrates per-widget Cairo font rendering options (antialias/subpixel/hintstyle) and visual comparison.
- **Important symbols/config:** global combo widgets, `set_font_options`, `gtk_widget_set_font_options`, combo indices mapped directly to Cairo enums.
- **Dependencies:** GTK widgets + Cairo font options APIs.
- **Integration role:** Rendering diagnostics for typography quality settings.
- **Risks:** Implicit enum-index coupling depends on combo order matching cairo enum values; infinite loop/no close handling.
- **Study notes:** Good quick probe for platform font rasterization differences.

### `sources/desktop/gtk/tests/testframe.c`
- **Purpose:** Tests `GtkFrame` label alignment tuning with spin control and floating-point normalization.
- **Important symbols/config:** `EPSILON`, `double_normalize`, `spin_xalign_cb`, frame with button child.
- **Dependencies:** GTK frame/spin/grid widgets; math library.
- **Integration role:** Focused regression UI for label-xalign boundary behavior (`0.0`, `1.0`).
- **Risks:** Minimal coverage (only xalign); normalization heuristic may hide tiny precision drift by design.
- **Study notes:** Nice small example of user-facing handling for FP edge values in widget properties.

### `sources/desktop/gtk/tests/testfullscreen.c`
- **Purpose:** Exercises fullscreen transitions using `GdkToplevelLayout` for current-monitor vs all-monitors modes.
- **Important symbols/config:** `set_fullscreen_monitor_cb`, `remove_fullscreen_cb`, `GDK_FULLSCREEN_ON_CURRENT_MONITOR`/`...ALL_MONITORS`.
- **Dependencies:** GTK native/surface access, GDK toplevel layout APIs.
- **Integration role:** Manual verification of fullscreen negotiation in compositor/windowing backends.
- **Risks:** Behavior backend-dependent; no status callbacks to confirm compositor acceptance.
- **Study notes:** Useful pattern for explicit layout-based fullscreen requests instead of older convenience APIs.

### `sources/desktop/gtk/tests/testgaction.c`
- **Purpose:** Demonstrates action-driven UI wiring: buttons, menu items, toggle and radio actions sharing one action group.
- **Important symbols/config:** global `label`, callbacks (`change_label_button`, `toggle_menu_item`, `radio`), `win_actions`, XML `menu_data`.
- **Dependencies:** GTK actionables (`GtkActionable`), `GSimpleActionGroup`, `GtkBuilder` menu model, popover menu.
- **Integration role:** Compact reference for action state propagation between menu entries and widget controls.
- **Risks:** Builder object not unref’d in shown code path (minor in test); global mutable label; infinite loop/no explicit teardown.
- **Study notes:** Good sample of `gtk_actionable_set_detailed_action_name` for radio targets (`win.radio::N`).

### `sources/desktop/gtk/tests/testglarea.c`
- **Purpose:** OpenGL rendering demo in `GtkGLArea` with shader selection by context type (GLES/core/legacy) and interactive axis rotation.
- **Important symbols/config:** shader sources (`*_gles`, `*_330`, `*_legacy`), `create_shader`, `init_shaders`, `compute_mvp`, `render`, axis adjustments.
- **Dependencies:** GTK GLArea, GDK GL context inspection, Epoxy/OpenGL API, math functions.
- **Integration role:** Graphics integration/regression sample for GL context setup, shader compile/link diagnostics, and draw lifecycle.
- **Risks:** Fixed gradient divisor (`400`) ignores actual framebuffer height; assertions require successful GL init; no VAO deletion shown (buffer/program cleanup only).
- **Study notes:** Valuable for context-conditional shader compatibility and minimal MVP math path.

### `sources/desktop/gtk/tests/testglblending.c`
- **Purpose:** Visual test of compositing/blending between GL-rendered widget (`gtk_gears`) and regular GTK widgets (`GtkSpinner`) in overlapping `GtkFixed`.
- **Important symbols/config:** repeated spinner/gears placement with partial overlap; title indicates GL/GTK inter-blending.
- **Dependencies:** GTK core + local `gtkgears.h` helper widget.
- **Integration role:** Backend compositing sanity check for mixed render pipelines.
- **Risks:** `GtkFixed` hardcoded positions/sizes make it non-adaptive; relies on availability/behavior of custom gears widget.
- **Study notes:** Good quick artifact reproducer for transparency/z-order issues.

### `sources/desktop/gtk/tests/testgmenu.c`
- **Purpose:** Advanced test of `GMenuModel` + `GActionGroup`, dynamic menu/action mutation, and optional D-Bus export/import.
- **Important symbols/config:** `menu_markup`, `get_model` (runtime “size” items), `actions[]`, action treeview cell funcs/edit handlers, toggles for adding italic/sumerian/speed, CLI flags `--export`/`--import`.
- **Dependencies:** GTK widgets/views, GIO actions/menus, D-Bus (`g_dbus_*`, `g_bus_get_sync`), deprecated API allowances.
- **Integration role:** Deep integration harness for declarative menus, stateful actions, live UI updates, and remote action/menu transport.
- **Risks:** Complex index-based menu mutation (`g_menu_remove` at positional assumptions) can break if menu structure changes; limited error handling for bus failures beyond warnings/exits.
- **Study notes:** Strong reference for end-to-end menu/action architecture, including remote (`GDBusMenuModel`, `GDBusActionGroup`) scenarios.

### `sources/desktop/gtk/tests/testgrid.c`
- **Purpose:** Multi-scenario grid behavior lab: orientation toggling, height-for-width, box-vs-grid comparison, sparse/empty grids, scrolling, insertion/removal, spanning.
- **Important symbols/config:** helper widgets with CSS color (`oriented_test_widget`), `toggle_orientation`, scenario builders (`simple_grid`, `insert`, `spanning_grid`, etc.), optional `RTL` env.
- **Dependencies:** GTK grid/box/paned/scrolled-window/gesture APIs, Pango ellipsize/wrap.
- **Integration role:** Broad regression surface for `GtkGrid` geometry and mutation semantics.
- **Risks:** Heavy manual UI with many windows and no structured test assertions beyond a few `g_assert` checks; some deprecated style-context API usage.
- **Study notes:** High-value file for learning grid insertion/removal APIs (`insert_row/column`, `insert_next_to`) and sparse coordinate effects.

### `sources/desktop/gtk/tests/testgridbaseline.c`
- **Purpose:** Baseline-alignment diagnostic for `GtkGrid`, contrasting baseline-aligned and non-baseline rows.
- **Important symbols/config:** sets `GTK_DEBUG=baselines,layout`, label valign combinations (`GTK_ALIGN_BASELINE_FILL` vs `GTK_ALIGN_START`), margin offsets.
- **Dependencies:** GTK grid/label alignment and debug logging.
- **Integration role:** Reproducer-style layout debug case focused on baseline computation.
- **Risks:** Relies on debug env behavior; no close condition (infinite loop).
- **Study notes:** Useful to observe when grid should skip baseline computation for rows without baseline requests.

### `sources/desktop/gtk/tests/testgrouping.c`
- **Purpose:** TreeView grouping demo with non-selectable group headers and manual expand/collapse via row activation.
- **Important symbols/config:** `create_model` (`GtkTreeStore` hierarchical dataset), `set_color_func` for header shading, `tree_view_select_func`, `tree_view_row_activated`.
- **Dependencies:** GTK tree model/view/cell renderer/selection APIs.
- **Integration role:** UX behavior example for grouped lists using classic tree widgets.
- **Risks:** Deprecated tree APIs (suppressed); hardcoded sample data; custom selection rule based on path depth assumes 2-level hierarchy.
- **Study notes:** Clear example for “group row not selectable, child rows selectable” pattern.

### `sources/desktop/gtk/tests/testgtk.1`
- **Purpose:** Man page for `testgtk` sample program.
- **Important symbols/config:** Standard man sections (`NAME`, `SYNOPSIS`, `DESCRIPTION`, `BUGS`, `AUTHOR`).
- **Dependencies:** `man`/troff formatting conventions (`.TH`, `.SH`, `.B`).
- **Integration role:** User-facing documentation artifact for the legacy GTK test app.
- **Risks:** “Absolutely none whatsoever” in BUGS is intentionally non-literal; documentation may be historically stale.
- **Study notes:** Confirms historical intent of `testgtk` as broad widget showcase/example, not strict automated test.

