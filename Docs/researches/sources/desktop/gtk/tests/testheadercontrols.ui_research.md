# Research: sources/desktop/gtk/tests/testheadercontrols.ui

Source group: `group-010718-cf9f6a053c55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/tests/testgtk.c`
- **Purpose:** Large interactive GTK test harness (`testgtk`) that opens many demo windows to exercise widget behavior, layout, input, rendering, dialog behavior, surface/window states, and ad-hoc performance benchmarks.
- **Important symbols/configuration:**
  - `done` global main-loop stop flag; several demos run nested loops with `g_main_context_iteration()`.
  - `buttons[]` registry maps UI button labels to `create_*` demo constructors; `do_not_benchmark` excludes fragile demos from `--bench`.
  - `build_option_menu()`, shared helper for combobox-driven option panels.
  - Multiple static singleton windows (`static GtkWidget *window`) with weak pointers to avoid stale references after destroy.
  - Benchmark path: `--bench ALL|<name>[:count]` parsed in `main()`, executed via `do_bench()`/`do_real_bench()`.
  - Runtime CSS loading from `testgtk.css` or `tests/testgtk.css`, plus in-memory CSS for version label.
- **Dependencies:**
  - GTK/GDK/GLib core (`gtk/gtk.h`, `gdk/gdk.h`, `glib/gstdio.h`), plus Cairo/Pango, GdkPixbuf.
  - Optional backend-specific APIs under `GDK_WINDOWING_X11`/`GDK_WINDOWING_WAYLAND`.
  - External assets: `test.xpm`, optional `marble.xpm`, CSS files.
- **Integration role:** Primary manual/interactive regression surface for GTK test suite; central launcher for many widget-specific scenarios and stress points.
- **Risks:**
  - Heavy use of deprecated APIs (explicitly wrapped with `G_GNUC_BEGIN_IGNORE_DEPRECATIONS`).
  - Nested modal loops and global flags can cause reentrancy complexity and hard-to-debug state coupling.
  - Many static globals/singletons make tests stateful between opens.
  - Some demos depend on local files/working directory assumptions.
- **Study notes:** Best approached by the `buttons[]` registry: each entry corresponds to a self-contained demo function; benchmark behavior only measures open/close iteration latency, not comprehensive rendering/input correctness.

## `sources/desktop/gtk/tests/testgtk.css`
- **Purpose:** Main stylesheet for `testgtk`, including visual overrides for main-window demo buttons and label states.
- **Important symbols/configuration:**
  - `@import url("testgtk2.css");` base style layer.
  - Global `*` font defaults.
  - `label:selected`, `label:hover` state styling.
  - `#main_window scrolledwindow button:hover` overrides imported hover color specifically in demo list.
- **Dependencies:** GTK CSS parser; relies on widget name `main_window` set in `create_main_window()`.
- **Integration role:** Demonstrates CSS cascading and selector specificity behavior in the test harness.
- **Risks:** Depends on relative file lookup and import path; global `*` selector can mask per-widget defaults during debugging.
- **Study notes:** Intended to show override layering against `testgtk2.css` rather than production style design.

## `sources/desktop/gtk/tests/testgtk2.css`
- **Purpose:** Secondary imported CSS used by `testgtk.css` to establish baseline main-window button typography/hover styling.
- **Important symbols/configuration:**
  - `#main_window button` sets monospace + smaller font.
  - `#main_window button:hover` sets translucent blue background.
- **Dependencies:** Imported from `testgtk.css`; same `#main_window` naming dependency.
- **Integration role:** Baseline layer to be selectively overridden by `testgtk.css`.
- **Risks:** If imported standalone, expectations about overrides in `testgtk.css` are unmet.
- **Study notes:** Useful for testing CSS import order and specificity conflicts.

## `sources/desktop/gtk/tests/testheaderbar.c`
- **Purpose:** Focused test program for header bar/titlebar patterns (native titlebar, in-content header, overlays, split/stacked headers, custom controls, “technorama” styling).
- **Important symbols/configuration:**
  - Window creation variants: `create_regular`, `create_headerbar_as_titlebar`, `create_headerbar_inside_window`, `create_headerbar_overlay`, `create_hiding_headerbar`, `create_fake_headerbar`, etc.
  - `unset_title()` installs hidden titlebar widget to suppress normal titlebar.
  - `split_decorations()` reacts to `GtkSettings:gtk-decoration-layout`, splitting decoration buttons across two headerbars.
  - Builder-driven demos from UI files: `tests/testsplitheaders.ui`, `tests/teststackedheaders.ui`, `tests/testheadercontrols.ui`.
  - `create_technorama()` applies custom CSS and switches between default/custom header content.
- **Dependencies:** GTK application API (`GtkApplication`), GtkBuilder UI files, runtime CSS provider.
- **Integration role:** Dedicated exploratory testbed for compositor/window-manager interactions with GTK headerbar behaviors.
- **Risks:**
  - Runtime dependency on external `.ui` files; missing files only warn and skip demos.
  - Uses deprecated APIs (deprecation suppression enabled).
  - Static state in callbacks (e.g., fullscreen toggle flag) can be simplistic across multiple windows.
- **Study notes:** Good reference for practical titlebar replacement strategies and for binding settings/property synchronization in Builder-based UIs.

## `sources/desktop/gtk/tests/testheadercontrols.ui`
- **Purpose:** GtkBuilder XML defining a window whose titlebar (`GtkHeaderBar`) embeds mixed interactive controls.
- **Important symbols/configuration:**
  - Root `GtkWindow` with default size and icon.
  - Titlebar child `GtkHeaderBar id="main-header"` with `start`, `title`, `end` slots.
  - Start: `GtkButton` + `GtkCheckButton`; center title widget: `GtkEntry`; end: `GtkScale` with inline `GtkAdjustment`.
- **Dependencies:** Loaded by `create_controls()` in `testheaderbar.c`.
- **Integration role:** Declarative counterpart to headerbar control demo; validates complex headerbar composition from UI markup.
- **Risks:** Pure UI file has no behavior wiring by itself; behavior depends on consumer code.
- **Study notes:** Useful template for slot-based headerbar composition in Builder XML.

## `sources/desktop/gtk/tests/testheightforwidth.c`
- **Purpose:** Demonstrates height-for-width/natural-size negotiation across labels, boxes, expanders, frames, and combo boxes using multiple embedded GtkBuilder interface definitions.
- **Important symbols/configuration:**
  - `TestInterface` table with `name`, `tooltip`, inline XML `interface`, and cached `window`.
  - `interfaces[]` contains multiple geometry scenarios (ellipsizing, wrapping labels, hbox behavior, width/max-width label params, wrapping expander/frame labels, combo/menu wrapping).
  - `test_clicked()` lazily builds each interface via `gtk_builder_add_from_string()` and reuses the created window (`hide-on-close`).
- **Dependencies:** GTK + GtkBuilder string parser; interface XML declares `<requires lib="gtk" version="3.99"/>`.
- **Integration role:** Targeted layout-regression playground for geometry manager behavior, especially wrapping/ellipsizing under constrained width.
- **Risks:**
  - Large inline XML strings are hard to maintain and diff.
  - Builder parse failures only surfaced at runtime per test button.
  - Cached window pointers in static table create persistent cross-run state within process.
- **Study notes:** Strong examples of how `width-chars` and `max-width-chars` influence minimum vs natural width requests.

## `sources/desktop/gtk/tests/testhover.c`
- **Purpose:** Exercises hover/motion event-controller behavior when widgets are dynamically mutated during pointer enter/leave.
- **Important symbols/configuration:**
  - `annoying_event_controller_motion_new()` hooks `enter/motion/leave` and prints pointer containment/is-pointer diagnostics.
  - Four tests:
    - `test1`: child `remove()/append()`
    - `test2`: `hide()/show()`
    - `test3`: `GtkStack` visible child switch
    - `test4`: `GtkFixed` child move offscreen/onscreen
  - CSS injected in `main()` highlights `:hover` states for visibility.
- **Dependencies:** GTK event controllers (`GtkEventControllerMotion`), widget containers (`GtkBox`, `GtkStack`, `GtkFixed`).
- **Integration role:** Behavioral stress test for hover state consistency when widget trees change under pointer.
- **Risks:** Debug output is noisy; behavior can vary subtly across backends/compositors due to pointer semantics timing.
- **Study notes:** Useful for reproducing hover invalidation bugs and checking enter/leave ordering during structural changes.

## `sources/desktop/gtk/tests/testiconview-keynav.c`
- **Purpose:** Demonstrates extending keyboard navigation between two adjacent `GtkIconView` groups using `keynav-failed`.
- **Important symbols/configuration:**
  - `get_model()` builds a shared list store; `get_filter_model(first)` splits into two filtered views.
  - `keynav_failed()` intercepts up/down boundary navigation and transfers focus/cursor to matching column in other view.
  - `focus_changed()` ensures focused view has a cursor/selection and unfocused view clears selection.
  - Small CSS provider sets window background via `@base_color`.
- **Dependencies:** GTK model/view stack (`GtkListStore`, `GtkTreeModelFilter`, `GtkIconView`), keyboard-direction handling.
- **Integration role:** Reference pattern for grouped-icon navigation UX when default key traversal is insufficient.
- **Risks:**
  - Relies on deprecated `GtkIconView` APIs (deprecation suppression enabled).
  - Infinite main loop (`while (TRUE)`) has no explicit quit path.
- **Study notes:** Core pattern is “on keynav failure, compute logical target path in neighboring view, set cursor, then transfer focus.”

