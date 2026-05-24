# Research: sources/desktop/gtk/examples/application3/exampleapp.gresource.xml

Source group: `group-010440-7c4c5fa8fc27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/examples/application3/Makefile.example`
- **Purpose:** Minimal manual build pipeline for GTK4 example app, including resource code generation.
- **Important symbols/configuration:** `CC`, `PKGCONFIG`, `CFLAGS`, `LIBS`, `GLIB_COMPILE_RESOURCES`, `SRC`, `BUILT_SRC`, `OBJS`; target `resources.c` generated from `exampleapp.gresource.xml`.
- **Dependencies:** `gcc`, `pkg-config`, GTK4 dev packages, `glib-compile-resources` (resolved via `gio-2.0` pkg-config variable).
- **Integration role:** Produces `exampleapp` binary from `main.c`, `exampleapp.c`, `exampleappwin.c`, and generated `resources.c`; ensures embedded UI resource is compiled in.
- **Risks:** `which pkg-config` may fail or be non-portable; no dependency tracking for header changes; object output uses `$(@F)` (flattens path, okay here but fragile in nested dirs).
- **Study notes:** Good contrast with `meson.build` for understanding GTK resource workflows in both raw Make and Meson.

## FILE: `sources/desktop/gtk/examples/application3/README`
- **Purpose:** Labels tutorial milestone: “Step 3: Opening files, add a stack switcher”.
- **Important symbols/configuration:** None.
- **Dependencies:** Implicitly depends on prior tutorial steps/context.
- **Integration role:** Documents intent of this example variant (file-open support + tab-like stack switching).
- **Risks:** Extremely sparse; lacks run/build instructions if viewed standalone.
- **Study notes:** Use as semantic anchor for why `G_APPLICATION_HANDLES_OPEN` and `GtkStackSwitcher` appear in code/UI.

## FILE: `sources/desktop/gtk/examples/application3/exampleapp.c`
- **Purpose:** Defines `ExampleApp` (`GtkApplication` subclass) and app lifecycle handlers.
- **Important symbols/configuration:** `G_DEFINE_TYPE`, `example_app_activate`, `example_app_open`, `example_app_new`; application ID `org.gtk.exampleapp`; flag `G_APPLICATION_HANDLES_OPEN`.
- **Dependencies:** GTK/GIO application APIs, `ExampleAppWindow` creation/open helpers.
- **Integration role:** Entry-point logic routes activate/open signals to a window instance and presents it; central controller between CLI/file-open events and UI.
- **Risks:** Reuses first window only; no per-file window policy; ignores `hint`; no explicit error reporting on open failures (delegated to window layer).
- **Study notes:** Key learning point is overriding `GApplicationClass.open` to support OS/file-manager open actions.

## FILE: `sources/desktop/gtk/examples/application3/exampleapp.gresource.xml`
- **Purpose:** Declares bundled runtime resources.
- **Important symbols/configuration:** Resource prefix `/org/gtk/exampleapp`; includes `window.ui` with `preprocess="xml-stripblanks"`.
- **Dependencies:** GLib resource compiler (`glib-compile-resources` / Meson `gnome.compile_resources`).
- **Integration role:** Enables loading UI template via resource URI instead of filesystem path.
- **Risks:** Prefix/path mismatch would break template loading at runtime.
- **Study notes:** Resource URI used in code must exactly match this manifest (`/org/gtk/exampleapp/window.ui`).

## FILE: `sources/desktop/gtk/examples/application3/exampleapp.h`
- **Purpose:** Public type/API declaration for `ExampleApp`.
- **Important symbols/configuration:** `EXAMPLE_APP_TYPE`, `G_DECLARE_FINAL_TYPE(...)`, `example_app_new()`.
- **Dependencies:** GTK type system/macros.
- **Integration role:** Shared contract used by `main.c` and window code to construct/use app instance safely.
- **Risks:** Minimal; final type prevents subclassing (intentional for sample).
- **Study notes:** Demonstrates modern GObject declaration style with `G_DECLARE_FINAL_TYPE`.

## FILE: `sources/desktop/gtk/examples/application3/exampleappwin.c`
- **Purpose:** Implements `ExampleAppWindow` (`GtkApplicationWindow` subclass) and file content display behavior.
- **Important symbols/configuration:** `GtkWidget *stack` template child; `gtk_widget_class_set_template_from_resource`; `example_app_window_open`; `gtk_stack_add_titled`.
- **Dependencies:** GTK template system, `GFile` content loading (`g_file_load_contents`), `window.ui` resource.
- **Integration role:** UI workhorse: creates stack pages per opened file, each page containing non-editable `GtkTextView` in a scroller.
- **Risks:** Loads entire file into memory (not scalable for large files); assumes text data (binary may render poorly); no user-facing error state when load fails; tab identity tied to basename (name collisions possible).
- **Study notes:** Good example of combining UI template binding with runtime dynamic page creation.

## FILE: `sources/desktop/gtk/examples/application3/exampleappwin.h`
- **Purpose:** Public declarations for window type and open function.
- **Important symbols/configuration:** `EXAMPLE_APP_WINDOW_TYPE`, `G_DECLARE_FINAL_TYPE(...)`, `example_app_window_new`, `example_app_window_open`.
- **Dependencies:** GTK and `ExampleApp` declaration.
- **Integration role:** Connects app controller (`exampleapp.c`) to window implementation.
- **Risks:** API surface small; error signaling absent in `open` API (void return).
- **Study notes:** Header-level dependency on `exampleapp.h` makes app/window relation explicit.

## FILE: `sources/desktop/gtk/examples/application3/main.c`
- **Purpose:** Program entry point.
- **Important symbols/configuration:** `g_application_run(G_APPLICATION(example_app_new()), argc, argv)`.
- **Dependencies:** GTK/GApplication runtime; `example_app_new`.
- **Integration role:** Boots the app and delegates control to `ExampleApp` lifecycle callbacks.
- **Risks:** None notable for sample; no custom CLI parsing.
- **Study notes:** Canonical minimal GTK4 `GtkApplication` startup pattern.

## FILE: `sources/desktop/gtk/examples/application3/meson.build`
- **Purpose:** Meson-native build definition for this example.
- **Important symbols/configuration:** `gnome.compile_resources(...)` for `exampleapp.gresource.xml`; executable target `exampleapp3`; uses `libgtk_dep`, `common_cflags`.
- **Dependencies:** Meson, GNOME Meson module, GTK dependency variables from parent build.
- **Integration role:** Preferred build path in GTK source tree; mirrors Makefile behavior with generated resource source included in target.
- **Risks:** Relies on external variables (`libgtk_dep`, `common_cflags`) being defined by higher-level Meson files.
- **Study notes:** Shows idiomatic Meson resource compilation versus manual command invocation.

## FILE: `sources/desktop/gtk/examples/application3/window.ui`
- **Purpose:** GtkBuilder XML template for `ExampleAppWindow`.
- **Important symbols/configuration:** Template class `ExampleAppWindow`; `GtkHeaderBar` with `GtkStackSwitcher` (`stack` property references object id `stack`); default size 600x400.
- **Dependencies:** GTK template/resource loader; C class binding in `exampleappwin.c`.
- **Integration role:** Defines static window structure while `example_app_window_open` injects dynamic stack pages.
- **Risks:** ID/class mismatches with C bindings break init; stack switcher UX degrades if many files opened (no overflow strategy shown).
- **Study notes:** Critical linkage points are template class name and object IDs (`stack`) matching GObject template bindings exactly.

