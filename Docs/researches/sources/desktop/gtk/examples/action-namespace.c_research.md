# Research: sources/desktop/gtk/examples/action-namespace.c

Source group: `group-010437-159002584aa4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/examples/README`
- Purpose: high-level build/run instructions for GTK example programs.
- Important config: `application[1-9]` examples support standalone build via `make -f Makefile.example`; later demos require GSettings schema lookup in current directory.
- Dependencies: GTK build system, system GTK libs for standalone app examples, GSettings runtime.
- Integration role: entry point for contributors running examples in-tree or from API-doc sample dirs.
- Risks: docs mention workaround-based schema resolution; easy to break if run directory differs.
- Study notes: verify which demos are “later demos” and where schemas are generated/installed.

## FILE: `sources/desktop/gtk/examples/action-namespace.c`
- Purpose: demonstrates action namespaces in menus (`doc.*` vs `win.*`) and menu section wiring.
- Important symbols/config: `doc_entries`, `win_entries`, XML `menu_ui`, `action-namespace` menu item attribute, `gtk_widget_insert_action_group(button, "doc", ...)`.
- Dependencies: GTK4, GAction/GSimpleActionGroup, GtkBuilder, GMenu/GMenuModel.
- Integration role: example for namespaced action dispatch from a single menu button.
- Risks: compile/runtime issues visible in snippet: `gtk_window_set_child (GTK_WINDOW (window), button);` uses undefined `window` (should be `win`), `parent` variable unused, no `g_object_unref(app)` in `main`.
- Study notes: compare with canonical GTK action-namespace pattern, especially how unprefixed `win` actions resolve from widget hierarchy.

## FILE: `sources/desktop/gtk/examples/builder.c`
- Purpose: shows loading UI from `.ui` XML and connecting signals in code.
- Important symbols/config: `gtk_builder_add_from_file("builder.ui")`, object IDs `window`, `button1`, `button2`, `quit`; `GTK_SRCDIR` + `g_chdir` to locate UI file.
- Dependencies: GTK4, GtkBuilder, GLib (`g_chdir` via `glib/gstdio.h`).
- Integration role: basic template for split declarative UI + imperative callbacks.
- Risks: no error handling for missing/invalid `builder.ui`; null object fetches would crash on signal connect.
- Study notes: add `GError` handling paths when adapting to production code.

## FILE: `sources/desktop/gtk/examples/builder.ui`
- Purpose: declarative widget tree for `builder.c`.
- Important symbols/config: IDs `window`, `grid`, `button1`, `button2`, `quit`; `GtkGrid` layout (`column`, `row`, `column-span`).
- Dependencies: GTK builder XML schema.
- Integration role: consumed directly by `gtk_builder_add_from_file`; IDs are contract with C code.
- Risks: ID drift breaks runtime lookup silently until use.
- Study notes: useful minimal reference for `GtkGrid` layout tags inside Builder XML.

## FILE: `sources/desktop/gtk/examples/drawing.c`
- Purpose: freehand drawing demo using `GtkDrawingArea`, Cairo backing surface, and gestures.
- Important symbols/config: global `cairo_surface_t *surface`, `resize_cb` surface recreation, `draw_cb`, drag gestures (`drag-begin/update/end`), right-click clear (`pressed`).
- Dependencies: GTK4 event controllers/gestures, Cairo.
- Integration role: demonstrates retained drawing state + explicit redraw invalidation.
- Risks: global surface is single-instance and not multi-window safe; assumes `surface` exists when drawing begins; cleanup tied to window destroy only.
- Study notes: good example of GTK4 input controller migration vs old event signals.

## FILE: `sources/desktop/gtk/examples/grid-packing.c`
- Purpose: minimal `GtkGrid` packing and button signal example.
- Important symbols/config: `gtk_grid_attach` placements `(0,0)`, `(1,0)`, quit spanning `(0,1,2,1)`.
- Dependencies: GTK4 core widgets/signals.
- Integration role: basic imperative layout sample.
- Risks: uses `gtk_window_destroy` callback directly; fine for demo but no app-level shutdown logic.
- Study notes: pair with `builder.ui` to compare code-built vs XML-built same layout idea.

## FILE: `sources/desktop/gtk/examples/labels.js`
- Purpose: GJS demo creating a custom `Gtk.Widget` with `Gtk.GridLayout` and child labels.
- Important symbols/config: `GObject.registerClass` (`GTypeName: 'DemoWidget'`), manual parenting via `set_parent`, layout child row/column assignments.
- Dependencies: GJS, introspection typelibs (`Gtk 4.0`, `GObject`), launcher env vars (`GI_TYPELIB_PATH`, `LD_PRELOAD`).
- Integration role: language-binding example mirroring C layout concepts in JS.
- Risks: custom widget lifecycle relies on manual child parenting; easy to leak/mismanage if extended.
- Study notes: inspect GTK4 widget subclassing best practices in GJS for dispose/unparent behavior.

## FILE: `sources/desktop/gtk/examples/meson.build`
- Purpose: declares which C examples are built and how.
- Important symbols/config: `examples` list, name workaround `builder -> builder_example`, `-DGTK_SRCDIR="<source_dir>"`, `dependencies: libgtk_dep`, `subdir('application1'... 'application9')`.
- Dependencies: Meson build system, shared `common_cflags`, `libgtk_dep`.
- Integration role: build orchestration for examples directory and application subexamples.
- Risks: TODO notes naming clash with testsuite target; unresolved collisions can break builds in larger aggregates.
- Study notes: this file defines runnable coverage; missing files here are not built by default.

## FILE: `sources/desktop/gtk/examples/plugman.c`
- Purpose: larger demo app (“Bloatpad clone”) showing `GtkApplication` subclassing, menubars, actions, file open handling, and dynamic plugin-like action/menu injection.
- Important symbols/config: `PlugMan` type (`G_DEFINE_TYPE`), `app_entries`/`win_entries`, dynamic plugin enable/disable (`enable_plugin`, `disable_plugin`), CSS providers (`red_css`, `black_css`), builder-constructed menubar with placeholder `plugins` section.
- Dependencies: GTK4, GIO application/actions/menus, GFile I/O, CSS styling APIs.
- Integration role: advanced integration sample for app-scoped vs window-scoped actions and runtime menu mutation.
- Risks: plugin state stored in globals (not per-app instance), CSS providers added repeatedly without removal, heavy string-built XML, limited error handling, legacy APIs like `gtk_show_about_dialog`.
- Study notes: strong reference for action/menu architecture; weak as production plugin system (no module loading, no lifecycle isolation).

## FILE: `sources/desktop/gtk/examples/search-bar.c`
- Purpose: minimal `GtkSearchBar` composition and keyboard capture wiring.
- Important symbols/config: `gtk_search_bar_set_child`, `gtk_search_bar_connect_entry`, `gtk_search_bar_set_key_capture_widget(window)`.
- Dependencies: GTK4 search widgets.
- Integration role: focused example of hooking search entry to window-level key events.
- Risks: no menu model/actions for `menu_button`; mostly structural demo.
- Study notes: extend with `GtkShortcutController` or filtering model for practical usage.

## FILE: `sources/desktop/gtk/examples/squares.py`
- Purpose: PyGObject custom widget drawing four colored quadrants via snapshot API.
- Important symbols/config: subclass `Gtk.Widget`, overrides `do_measure` and `do_snapshot`, uses `Gdk.RGBA` + `Graphene.Rect`, app activate handler.
- Dependencies: Python GI (`Gtk4`, `Gdk4`, `Graphene`), typelibs via env in shebang.
- Integration role: demonstrates GTK4 render pipeline concept (`snapshot`) in Python binding.
- Risks: fixed minimum/natural size may not suit all containers; no error paths around color parsing.
- Study notes: good counterpart to Cairo-based `drawing.c` for modern scene-graph rendering style.

## FILE: `sources/desktop/gtk/examples/sunny.c`
- Purpose: simpler multi-window text viewer/editor demo with app menubar and `open` support.
- Important symbols/config: custom `MenuButton` app type, `startup/activate/open` overrides, app actions `about/quit/new`, optional `APP_MENU_FALLBACK` env handling.
- Dependencies: GTK4, GIO `G_APPLICATION_HANDLES_OPEN`, GtkBuilder menu XML, GFile loading.
- Integration role: example of app-level menu/actions without dynamic plugin system complexity.
- Risks: similar global-default assumptions in `quit_app`, limited load error handling, old-style about dialog API.
- Study notes: compare against `plugman.c` to understand incremental complexity in application subclass design.

## FILE: `sources/desktop/gtk/examples/window-default.c`
- Purpose: smallest possible GTK4 application window example.
- Important symbols/config: `activate` creates `GtkApplicationWindow`, sets title/default size, presents.
- Dependencies: GTK4.
- Integration role: baseline skeleton used as starting point for other examples.
- Risks: none beyond intentional minimalism.
- Study notes: use as control sample when isolating behavior introduced by extra widgets/actions.

