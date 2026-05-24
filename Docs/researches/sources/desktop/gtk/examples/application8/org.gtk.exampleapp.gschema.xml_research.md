# Research: sources/desktop/gtk/examples/application8/org.gtk.exampleapp.gschema.xml

Source group: `group-010445-1b65e011fee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/examples/application8/Makefile.example`
- **Purpose:** Manual build flow for GTK4 example app outside Meson; compiles C sources, resources, and GSettings schemas.
- **Important symbols/config:** `CFLAGS/LIBS` via `pkg-config gtk4`; `GLIB_COMPILE_RESOURCES` and `GLIB_COMPILE_SCHEMAS` discovered from `gio-2.0`; targets `resources.c`, `gschemas.compiled`, `exampleapp`.
- **Dependencies:** `gcc`, `pkg-config`, GTK4 dev files, GLib tooling (`glib-compile-resources`, `glib-compile-schemas`).
- **Integration role:** Ensures runtime assets/schemas exist locally so `main.c` can run uninstalled with `GSETTINGS_SCHEMA_DIR=.`
- **Risks:** `which pkg-config` can fail in unusual envs; object output uses `$(@F)` (basename only), which can collide in larger trees; local schema dir assumption.

### `sources/desktop/gtk/examples/application8/README`
- **Purpose:** Labels tutorial step: “Step 8: Adding a sidebar.”
- **Integration role:** Signals this iteration introduces sidebar/word list behavior on top of earlier app steps.
- **Risks/study notes:** No operational detail here; understanding depends on source/UI files.

### `sources/desktop/gtk/examples/application8/exampleapp.c`
- **Purpose:** `GtkApplication` subclass wiring app lifecycle, actions, and file-open behavior.
- **Important symbols/config:** `ExampleApp`; action entries `app.preferences`, `app.quit`; accelerator `<Ctrl>Q`; application-id `org.gtk.exampleapp`; `G_APPLICATION_HANDLES_OPEN`.
- **Dependencies:** `exampleappwin.*` for main window and file loading; `exampleappprefs.*` for preferences dialog; GAction/GApplication APIs.
- **Integration role:** Central controller connecting app-level menu actions to window/prefs and multi-file open flow.
- **Risks:** `preferences_activated` casts active window to `ExampleAppWindow` without null/type checks; assumes active window exists and is correct type.

### `sources/desktop/gtk/examples/application8/exampleapp.gresource.xml`
- **Purpose:** Declares bundled UI resources under `/org/gtk/exampleapp`.
- **Important symbols/config:** Includes `window.ui`, `gears-menu.ui`, `prefs.ui` with `xml-stripblanks`.
- **Dependencies:** Consumed by `glib-compile-resources` / Meson `gnome.compile_resources`.
- **Integration role:** Enables `gtk_widget_class_set_template_from_resource` and builder loading by resource path.
- **Risks:** Resource path/name mismatches break runtime template/menu loading.

### `sources/desktop/gtk/examples/application8/exampleapp.h`
- **Purpose:** Public declaration for `ExampleApp` final type and constructor.
- **Important symbols/config:** `EXAMPLE_APP_TYPE`, `G_DECLARE_FINAL_TYPE`, `example_app_new()`.
- **Dependencies:** GTK type system (`GtkApplication` base).
- **Integration role:** Shared app type for `main.c` and window creation paths.
- **Risks/study notes:** Minimal, standard GObject header pattern.

### `sources/desktop/gtk/examples/application8/exampleappprefs.c`
- **Purpose:** Preferences dialog implementation bound to GSettings keys (`font`, `transition`).
- **Important symbols/config:** `ExampleAppPrefs`; mapping funcs `string_to_font_desc`/`font_desc_to_string`; `transition_to_pos`/`pos_to_transition`; template children `font`, `transition`.
- **Dependencies:** `org.gtk.exampleapp` schema; GTK template `prefs.ui`; Pango font description conversion.
- **Integration role:** Bridges schema string values to widget properties with custom mapping for dropdown index and font-desc boxed type.
- **Risks:** Mapping hard-codes 3 transition values; unknown string maps to index 2; `g_assert_not_reached()` on invalid selected index can abort in debug builds.

### `sources/desktop/gtk/examples/application8/exampleappprefs.h`
- **Purpose:** Public declaration of preferences dialog type and factory.
- **Important symbols/config:** `EXAMPLE_APP_PREFS_TYPE`, `example_app_prefs_new(ExampleAppWindow *win)`.
- **Dependencies:** Depends on `ExampleAppWindow` type for transient parent.
- **Integration role:** Allows app action handler to open prefs modal tied to active window.
- **Risks/study notes:** Straightforward GObject declaration.

### `sources/desktop/gtk/examples/application8/exampleappwin.c`
- **Purpose:** Main window implementation: tabbed text viewers, search, sidebar word extraction, menu/settings integration.
- **Important symbols/config:** `ExampleAppWindow` fields (`stack`, `searchbar`, `sidebar`, `words`, etc.); callbacks `search_text_changed`, `visible_child_changed`; `update_words()` tokenization; `g_settings_bind` for `transition`, `show-words`, and text `font` tag.
- **Dependencies:** GTK widgets/templates from `window.ui`; menu model from `gears-menu.ui`; GSettings schema keys.
- **Integration role:** Core UI behavior for Step 8 sidebar feature; reacts to active tab changes and sidebar visibility to regenerate word list.
- **Risks:** Word extraction is naive (no locale-aware tokenization, no sorting); full-buffer scan each update may scale poorly on large files; search selects first match only; file load errors are silently ignored.

### `sources/desktop/gtk/examples/application8/exampleappwin.h`
- **Purpose:** Public declaration for window type and open API.
- **Important symbols/config:** `example_app_window_new()`, `example_app_window_open()`.
- **Dependencies:** `ExampleApp` and `GFile`.
- **Integration role:** Contract used by app lifecycle handlers (`activate`, `open`).
- **Risks/study notes:** Thin interface, behavior is in `.c`.

### `sources/desktop/gtk/examples/application8/gears-menu.ui`
- **Purpose:** Defines gear-menu actions for Words toggle, Preferences, Quit.
- **Important symbols/config:** `win.show-words`, `app.preferences`, `app.quit`; translatable labels with mnemonics.
- **Dependencies:** Requires matching action registration in window/app classes.
- **Integration role:** UI entry point for sidebar visibility and app-level commands.
- **Risks:** Missing/renamed actions would yield inactive or broken menu items.

### `sources/desktop/gtk/examples/application8/main.c`
- **Purpose:** Program entrypoint; runs `ExampleApp`.
- **Important symbols/config:** Sets `GSETTINGS_SCHEMA_DIR=.` for uninstalled runs, then `g_application_run(...)`.
- **Dependencies:** Local `gschemas.compiled` expected in current directory.
- **Integration role:** Makes tutorial build runnable without system installation.
- **Risks:** Depends on launch cwd; if executed elsewhere, schema lookup can fail.

### `sources/desktop/gtk/examples/application8/meson.build`
- **Purpose:** Meson build definition for this example.
- **Important symbols/config:** `gnome.compile_resources(...)`, `gnome.compile_schemas()`, `executable('exampleapp8', ...)`.
- **Dependencies:** Meson GNOME module, GTK dependency variable `libgtk_dep`, shared `common_cflags`.
- **Integration role:** Preferred build path in GTK source tree; parallels Makefile behavior with generated resources/schemas.
- **Risks/study notes:** Assumes parent build defines `libgtk_dep/common_cflags`; standalone use requires that context.

### `sources/desktop/gtk/examples/application8/org.gtk.exampleapp.gschema.xml`
- **Purpose:** Declares persistent settings schema for app behavior and appearance.
- **Important symbols/config:** Keys: `font` (`s`, default `'Monospace 12'`), `transition` (`s` with fixed choices), `show-words` (`b`, default `false`); schema id/path `org.gtk.exampleapp` / `/org/gtk/exampleapp/`.
- **Dependencies:** Consumed by `g_settings_new("org.gtk.exampleapp")`.
- **Integration role:** Single source of truth for prefs dialog and window bindings.
- **Risks:** Changing choices/types can break existing mapping code and bindings.

### `sources/desktop/gtk/examples/application8/prefs.ui`
- **Purpose:** GTK template for preferences dialog layout and controls.
- **Important symbols/config:** `GtkFontDialogButton id="font"`; `GtkDropDown id="transition"` with display values None/Fade/Slide; mnemonic labels.
- **Dependencies:** Bound in `exampleappprefs.c` via template child binding and custom GSettings mappings.
- **Integration role:** Presentation layer for schema-backed settings editing.
- **Risks:** Dropdown order must stay aligned with `transition_to_pos`/`pos_to_transition` mapping logic.

### `sources/desktop/gtk/examples/application8/window.ui`
- **Purpose:** Main window template including headerbar tabs, search UI, sidebar revealer, and content stack.
- **Important symbols/config:** IDs used in C bindings (`stack`, `gears`, `search`, `searchbar`, `searchentry`, `words`, `sidebar`); signals `search-changed` and `notify::visible-child`.
- **Dependencies:** Callbacks implemented in `exampleappwin.c`; sidebar action state bound via GSettings.
- **Integration role:** Structural backbone enabling Step 8 sidebar and word-list workflow.
- **Risks:** Template ID/signal drift will break runtime binding/callback hookup; no explicit empty-state UI when no files loaded.

