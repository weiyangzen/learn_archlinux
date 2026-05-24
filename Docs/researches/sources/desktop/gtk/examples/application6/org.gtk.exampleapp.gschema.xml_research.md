# Research: sources/desktop/gtk/examples/application6/org.gtk.exampleapp.gschema.xml

Source group: `group-010443-048bee171de4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/examples/application6/Makefile.example`
- Purpose: Manual build pipeline for GTK4 example, including resource/source generation and GSettings schema validation/compilation.
- Important symbols/configuration: `CFLAGS/LIBS` from `pkg-config gtk4`; `GLIB_COMPILE_RESOURCES`; `GLIB_COMPILE_SCHEMAS`; `SRC`, `BUILT_SRC`, `OBJS`; targets `org.gtk.exampleapp.gschema.valid`, `gschemas.compiled`, `resources.c`.
- Dependencies: `gcc`, `pkg-config`, GTK4 dev files, `glib-compile-resources`, `glib-compile-schemas`.
- Integration role: Ensures runtime assets exist for uninstalled local run (`resources.c`, compiled schemas in cwd).
- Risks: `$(shell which pkg-config)` may be empty/non-portable; object output uses `$(@F)` (basename), which can collide in larger trees; schema and resource files must stay in sync with code IDs/paths.
- Study notes: Compare with `meson.build` for modern build flow and equivalent generated artifacts.

### `sources/desktop/gtk/examples/application6/exampleapp.c`
- Purpose: Defines `ExampleApp` (`GtkApplication` subclass) lifecycle and app-level actions.
- Important symbols/configuration: `G_DEFINE_TYPE`; action callbacks `preferences_activated`, `quit_activated`; `app_entries`; overrides `startup`, `activate`, `open`; app ID `org.gtk.exampleapp`; flag `G_APPLICATION_HANDLES_OPEN`.
- Dependencies: GTK/GIO action system, `ExampleAppWindow`, `ExampleAppPrefs`.
- Integration role: Entry orchestration between app actions, window creation, and file-open handling.
- Risks: `preferences_activated` assumes an active window and casts to `EXAMPLE_APP_WINDOW`; could be invalid if no window exists or type differs.
- Study notes: Good reference for mapping menu actions (`app.*`) to callbacks and keyboard accelerators (`<Ctrl>Q`).

### `sources/desktop/gtk/examples/application6/exampleapp.gresource.xml`
- Purpose: Declares UI XML assets bundled into GResource under `/org/gtk/exampleapp`.
- Important symbols/configuration: `prefix="/org/gtk/exampleapp"`; files `window.ui`, `gears-menu.ui`, `prefs.ui`; `preprocess="xml-stripblanks"`.
- Dependencies: `glib-compile-resources` or Meson `gnome.compile_resources`.
- Integration role: Enables `gtk_widget_class_set_template_from_resource` and builder loading from resource paths.
- Risks: Resource path mismatch breaks runtime template/menu loading.
- Study notes: Resource prefix must match hardcoded C resource URIs.

### `sources/desktop/gtk/examples/application6/exampleapp.h`
- Purpose: Public type/interface declaration for app object.
- Important symbols/configuration: `EXAMPLE_APP_TYPE`; `G_DECLARE_FINAL_TYPE`; factory `example_app_new()`.
- Dependencies: GTK type system.
- Integration role: Shared contract used by `main.c` and window module.
- Risks: Minimal; mostly macro/type consistency with `.c`.
- Study notes: Demonstrates standard final GObject header pattern.

### `sources/desktop/gtk/examples/application6/exampleappprefs.c`
- Purpose: Preferences dialog implementation with bidirectional `GSettings` bindings for font and transition.
- Important symbols/configuration: `ExampleAppPrefs` fields `settings`, `font`, `transition`; mapping funcs `string_to_font_desc`/`font_desc_to_string`, `transition_to_pos`/`pos_to_transition`; template resource `/org/gtk/exampleapp/prefs.ui`.
- Dependencies: GTK widgets (`GtkFontDialogButton`, `GtkDropDown`), GSettings, Pango font description API.
- Integration role: Bridges schema string keys (`font`, `transition`) to UI widget property types.
- Risks: Transition mapping hardcodes enum-like positions; UI list order and schema choices must stay aligned; `default: g_assert_not_reached()` can abort on unexpected value.
- Study notes: Strong example of `g_settings_bind_with_mapping` for nontrivial type conversion.

### `sources/desktop/gtk/examples/application6/exampleappprefs.h`
- Purpose: Public declaration for preferences dialog type and constructor.
- Important symbols/configuration: `EXAMPLE_APP_PREFS_TYPE`; `G_DECLARE_FINAL_TYPE`; `example_app_prefs_new(ExampleAppWindow *win)`.
- Dependencies: GTK + `exampleappwin.h`.
- Integration role: Lets app action create modal/transient prefs dialog bound to active window.
- Risks: Constructor requires window pointer validity.
- Study notes: Mirrors standard GTK dialog type header conventions.

### `sources/desktop/gtk/examples/application6/exampleappwin.c`
- Purpose: Main window implementation; manages stack pages for opened files, gears menu, and settings-driven behavior.
- Important symbols/configuration: `ExampleAppWindow` fields `settings`, `stack`, `gears`; template `/org/gtk/exampleapp/window.ui`; menu resource `/org/gtk/exampleapp/gears-menu.ui`; `example_app_window_open()` dynamic page creation and text loading.
- Dependencies: GTK builder/template APIs, GSettings binding, GFile IO.
- Integration role: Core UI surface consuming app-level open events and settings.
- Risks: `g_file_load_contents` failure path leaves empty tab silently; large files loaded fully into memory; font tag binding per opened buffer may accumulate objects over many tabs.
- Study notes: Shows combining template children with runtime builder-loaded menu model.

### `sources/desktop/gtk/examples/application6/exampleappwin.h`
- Purpose: Public window type/constructor/open API.
- Important symbols/configuration: `EXAMPLE_APP_WINDOW_TYPE`; `example_app_window_new`; `example_app_window_open`.
- Dependencies: GTK + app type.
- Integration role: Interface used by `exampleapp.c` for activate/open flows.
- Risks: API assumes caller passes valid `GFile*` and window instance.
- Study notes: Clean separation between app lifecycle and window file-open behavior.

### `sources/desktop/gtk/examples/application6/gears-menu.ui`
- Purpose: Declares app menu model for headerbar gear button.
- Important symbols/configuration: Menu item actions `app.preferences`, `app.quit`; translatable labels with mnemonics.
- Dependencies: `GMenuModel`, action names registered in `exampleapp.c`.
- Integration role: UI trigger layer for app-level actions.
- Risks: Action name drift causes dead menu entries.
- Study notes: Keep action namespace (`app.`) consistent with `GActionMap` entries.

### `sources/desktop/gtk/examples/application6/main.c`
- Purpose: Process entry point and app run call.
- Important symbols/configuration: `g_setenv("GSETTINGS_SCHEMA_DIR", ".", FALSE)` for uninstalled schema discovery; `g_application_run`.
- Dependencies: GLib environment + application factory.
- Integration role: Enables local/dev execution without system installation.
- Risks: Environment hack is dev-only; relying on cwd can fail if launched elsewhere.
- Study notes: Important distinction between uninstalled example behavior vs installed package behavior.

### `sources/desktop/gtk/examples/application6/meson.build`
- Purpose: Meson build definition for example application and generated resources/schemas.
- Important symbols/configuration: `gnome.compile_resources(...)`; `gnome.compile_schemas()`; `executable('exampleapp6', ...)`; `dependencies: libgtk_dep`; `c_args: common_cflags`.
- Dependencies: Meson + GNOME module + GTK dependency variables from parent build context.
- Integration role: Canonical build path in GTK tree; parallels Makefile.example intent.
- Risks: Implicit reliance on top-level Meson vars (`libgtk_dep`, `common_cflags`) can break if extracted standalone.
- Study notes: Useful for understanding how generated schema/resource artifacts are linked into target.

### `sources/desktop/gtk/examples/application6/org.gtk.exampleapp.gschema.xml`
- Purpose: Defines persistent settings schema for app preferences.
- Important symbols/configuration: Schema ID `org.gtk.exampleapp`, path `/org/gtk/exampleapp/`; keys `font` (default `Monospace 12`) and `transition` with constrained choices.
- Dependencies: GSettings backend and schema compilation step.
- Integration role: Source of truth for `g_settings_bind` and mappings in window/prefs code.
- Risks: Choice/default changes require corresponding UI and mapping updates.
- Study notes: Transition key stored as string, but adapted to dropdown index and stack transition property in code.

### `sources/desktop/gtk/examples/application6/prefs.ui`
- Purpose: XML template for `ExampleAppPrefs` dialog layout and controls.
- Important symbols/configuration: Template class `ExampleAppPrefs`; child IDs `font`, `transition`; `GtkFontDialogButton` + `GtkDropDown` (None/Fade/Slide); mnemonic labels.
- Dependencies: Resource compilation and template-child binding in `exampleappprefs.c`.
- Integration role: Provides concrete widget objects bound to settings mappings.
- Risks: Dropdown item order is semantically significant for mapping code; ID changes break `bind_template_child`.
- Study notes: Tight coupling with `transition_to_pos`/`pos_to_transition` logic.

### `sources/desktop/gtk/examples/application6/window.ui`
- Purpose: XML template for `ExampleAppWindow` shell.
- Important symbols/configuration: Template class `ExampleAppWindow`; headerbar with `GtkStackSwitcher` bound to `stack`; `GtkMenuButton` ID `gears`; central `GtkStack`.
- Dependencies: Template binding in `exampleappwin.c`; runtime menu model assignment.
- Integration role: Structural container for tabs, actions menu, and content pages created per opened file.
- Risks: Template IDs/types must match C struct fields and `bind_template_child` calls.
- Study notes: Minimal but complete GTK4 pattern for headerbar + stack-based document switching.

