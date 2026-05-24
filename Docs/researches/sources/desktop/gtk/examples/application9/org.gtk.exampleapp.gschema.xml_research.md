# Research: sources/desktop/gtk/examples/application9/org.gtk.exampleapp.gschema.xml

Source group: `group-010446-eed31a325914`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/examples/application9/Makefile.example`
- **Purpose:** Manual build flow for the GTK example outside Meson; compiles C sources, generates GResource C, validates/compiles GSettings schema, links executable.
- **Important symbols/config:** `CFLAGS/LIBS` from `pkg-config gtk4`; `GLIB_COMPILE_RESOURCES` and `GLIB_COMPILE_SCHEMAS` resolved from `gio-2.0`; targets `org.gtk.exampleapp.gschema.valid`, `gschemas.compiled`, `resources.c`, `exampleapp`.
- **Dependencies:** `gcc`, `pkg-config`, GTK4 dev package, GLib schema/resource tools.
- **Integration role:** Keeps runtime assets (`resources.c`, `gschemas.compiled`) aligned with code assumptions (`/org/gtk/exampleapp` schema/resource paths).
- **Risks:** `which pkg-config` can fail silently; object rule writes to `$(@F)` (basename), fragile if building from other dirs; schema dir assumption is current working directory.
- **Study notes:** Compare with `meson.build` for modern/portable build behavior.

## `sources/desktop/gtk/examples/application9/README`
- **Purpose:** Minimal label for tutorial step.
- **Important symbols/config:** “Step 9: Using properties” indicates focus on property binding and settings.
- **Dependencies:** None directly.
- **Integration role:** Context marker in GTK example progression.
- **Risks:** No operational guidance; must infer behavior from source.
- **Study notes:** Treat as chapter title, not documentation.

## `sources/desktop/gtk/examples/application9/exampleapp.c`
- **Purpose:** Defines `ExampleApp` (`GtkApplication`) lifecycle and app-level actions.
- **Important symbols/config:** `app_entries` (`preferences`, `quit`), startup accelerator `"<Ctrl>Q"`, open handling via `G_APPLICATION_HANDLES_OPEN`, app-id `org.gtk.exampleapp`.
- **Dependencies:** GTK/GIO action framework; `ExampleAppWindow` and `ExampleAppPrefs`.
- **Integration role:** Entry point for window creation, file-open dispatch, and preferences dialog launch.
- **Risks:** `preferences_activated` assumes active window exists and is correct type; open logic reuses first window only.
- **Study notes:** Good reference for `GActionEntry` + `GtkApplication` startup/activate/open hooks.

## `sources/desktop/gtk/examples/application9/exampleapp.gresource.xml`
- **Purpose:** Declares UI XML files bundled as binary resources.
- **Important symbols/config:** Resource prefix `/org/gtk/exampleapp`; includes `window.ui`, `gears-menu.ui`, `prefs.ui` with `xml-stripblanks`.
- **Dependencies:** `glib-compile-resources`.
- **Integration role:** Enables `gtk_widget_class_set_template_from_resource` and `gtk_builder_new_from_resource`.
- **Risks:** Prefix/path mismatch breaks runtime template/menu loading.
- **Study notes:** Resource namespace must stay consistent across C/UI/build files.

## `sources/desktop/gtk/examples/application9/exampleapp.h`
- **Purpose:** Public type/API declaration for app object.
- **Important symbols/config:** `EXAMPLE_APP_TYPE`, `G_DECLARE_FINAL_TYPE`, `example_app_new()`.
- **Dependencies:** GTK type system.
- **Integration role:** Used by `main.c` and window constructor paths.
- **Risks:** Low; thin header.
- **Study notes:** Standard final-type declaration pattern.

## `sources/desktop/gtk/examples/application9/exampleappprefs.c`
- **Purpose:** Preferences dialog binding UI controls to `GSettings`.
- **Important symbols/config:** `string_to_font_desc`/`font_desc_to_string` mappings for font; `transition_to_pos`/`pos_to_transition` mappings between schema strings and dropdown indices; settings schema `org.gtk.exampleapp`.
- **Dependencies:** GTK4 dialog/template APIs, GSettings, Pango font descriptions.
- **Integration role:** Bridges persistent settings to UI properties (`font-desc`, `selected`).
- **Risks:** Transition mapping is positional/string-coupled; unknown schema value falls to index `2`, but reverse mapping asserts for invalid index.
- **Study notes:** Strong example of `g_settings_bind_with_mapping` for nontrivial type conversions.

## `sources/desktop/gtk/examples/application9/exampleappprefs.h`
- **Purpose:** Public declaration for preferences dialog type and constructor.
- **Important symbols/config:** `EXAMPLE_APP_PREFS_TYPE`, `example_app_prefs_new(ExampleAppWindow *win)`.
- **Dependencies:** `GtkDialog`, `ExampleAppWindow` forward usage.
- **Integration role:** Called from app-level preferences action.
- **Risks:** Tight constructor coupling to window type.
- **Study notes:** Mirrors app/window header style.

## `sources/desktop/gtk/examples/application9/exampleappwin.c`
- **Purpose:** Main window implementation: tabs, file loading, search, word sidebar, line count, settings-driven behavior.
- **Important symbols/config:** Template children (`stack`, `search`, `sidebar`, `words`, etc.); actions `show-words` (settings action) and `show-lines` (property action); settings keys `transition`, `show-words`, `font`.
- **Dependencies:** GTK widgets (stack, search bar, text view, revealer), GSettings, GActionMap, resource menu UI.
- **Integration role:** Core UI controller; consumes app-open files and applies preferences live.
- **Risks:** `update_words` is O(text size) and rebuilds list each update; simple search only finds first match; file load failure is ignored silently; assumes visible stack child is a `GtkScrolledWindow` containing a `GtkTextView`.
- **Study notes:** Demonstrates template callbacks, property binding, and GSettings-backed UI state effectively.

## `sources/desktop/gtk/examples/application9/exampleappwin.h`
- **Purpose:** Public type/API for main window.
- **Important symbols/config:** `EXAMPLE_APP_WINDOW_TYPE`, constructors `example_app_window_new`, `example_app_window_open`.
- **Dependencies:** `GtkApplicationWindow`, `ExampleApp`.
- **Integration role:** Consumed by app object and prefs constructor signatures.
- **Risks:** Minimal.
- **Study notes:** Interface exposes only creation/open; internals stay private.

## `sources/desktop/gtk/examples/application9/gears-menu.ui`
- **Purpose:** Menu model for headerbar menu button.
- **Important symbols/config:** Actions `win.show-words`, `win.show-lines`, `app.preferences`, `app.quit`; translatable labels with mnemonics.
- **Dependencies:** GTK builder/menu model system.
- **Integration role:** Connects declarative menu items to actions registered in app/window code.
- **Risks:** Action name mismatch would fail at runtime without compile-time checks.
- **Study notes:** Clear split of UI declaration and action implementation.

## `sources/desktop/gtk/examples/application9/main.c`
- **Purpose:** Process entrypoint; runs `ExampleApp`.
- **Important symbols/config:** Sets `GSETTINGS_SCHEMA_DIR="."` for uninstalled run; calls `g_application_run`.
- **Dependencies:** GApplication runtime, local compiled schemas.
- **Integration role:** Ensures development-time schema discovery matches build output.
- **Risks:** Works only when launched from directory containing `gschemas.compiled`.
- **Study notes:** Explicitly documents installed vs uninstalled schema behavior.

## `sources/desktop/gtk/examples/application9/meson.build`
- **Purpose:** Meson build definition for this step.
- **Important symbols/config:** `gnome.compile_resources(...)`, `gnome.compile_schemas()`, executable `exampleapp9` with four C sources.
- **Dependencies:** Meson GNOME module, GTK dependency `libgtk_dep`, shared `common_cflags`.
- **Integration role:** Canonical build path in GTK examples (parallel to manual Makefile).
- **Risks:** Relies on parent project defining `libgtk_dep/common_cflags`.
- **Study notes:** Cleaner build graph than Makefile; manages generated artifacts as targets.

## `sources/desktop/gtk/examples/application9/org.gtk.exampleapp.gschema.xml`
- **Purpose:** GSettings schema for persisted preferences.
- **Important symbols/config:** Keys: `font` (`s`, default `'Monospace 12'`), `transition` (`s` choices: `none/crossfade/slide-left-right`), `show-words` (`b`, default `false`); schema path/id `/org/gtk/exampleapp/`, `org.gtk.exampleapp`.
- **Dependencies:** GLib schema compiler and runtime GSettings.
- **Integration role:** Backing store for window/prefs property bindings and actions.
- **Risks:** String choices must stay synchronized with conversion logic in `exampleappprefs.c`.
- **Study notes:** Good example of constrained string enum via `<choices>`.

## `sources/desktop/gtk/examples/application9/prefs.ui`
- **Purpose:** Declarative template for preferences dialog layout and widgets.
- **Important symbols/config:** Template class `ExampleAppPrefs`; child IDs `font` (`GtkFontDialogButton`) and `transition` (`GtkDropDown` with 3 items).
- **Dependencies:** GTK Builder template system.
- **Integration role:** IDs are bound in `exampleappprefs.c`; dropdown order is semantically significant for mapping.
- **Risks:** Reordering transition items without updating mapping breaks behavior subtly.
- **Study notes:** Demonstrates mnemonic labels and compact settings form.

## `sources/desktop/gtk/examples/application9/window.ui`
- **Purpose:** Declarative template for main application window.
- **Important symbols/config:** Headerbar with tabs, search toggle, menu button, optional lines labels; body with `GtkSearchBar`, sidebar revealer (`words` list), and `GtkStack`; signals `search_text_changed`, `visible_child_changed`.
- **Dependencies:** GTK template/signal wiring.
- **Integration role:** Defines widget IDs consumed by `exampleappwin.c` template child bindings and runtime behavior.
- **Risks:** Signal handler names and widget IDs are string-coupled to C code; mismatches fail at runtime.
- **Study notes:** Central artifact for understanding UI structure before tracing controller logic.

