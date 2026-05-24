# Research: sources/desktop/gnome-control-center/tests/interactive-panels/gtp-dynamic-panel.blp

Source group: `group-010191-01228fee97ab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-dynamic-panel.blp`
- **Purpose:** Blueprint UI template for a test `CcPanel` that demonstrates runtime hide/show behavior via a button.
- **Important symbols/config:** `template $GtpDynamicPanel: $CcPanel`, `Button.clicked => $on_button_clicked_cb()`, status-page copy indicating dynamic visibility behavior.
- **Dependencies:** GTK4 (`Gtk`), libadwaita (`Adw`), and template callback binding from the C class.
- **Integration role:** Compiled to `gtp-dynamic-panel.ui`, embedded into test GResource, then loaded by `gtp_dynamic_panel_class_init()` via resource path.
- **Risks:** Callback name must exactly match class template binding; resource path/name drift breaks panel construction.
- **Study notes:** Good minimal example of Blueprint-to-template callback wiring in GNOME test panels.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-dynamic-panel.c`
- **Purpose:** Implements a final `CcPanel` type whose button hides the panel and re-shows it after 3 seconds.
- **Important symbols/config:** `G_DEFINE_FINAL_TYPE`, `set_visibility()`, `cc_shell_model_set_panel_visibility(model, "dynamic-panel", visibility)`, `g_timeout_add_seconds(3, show_panel_cb, self)`.
- **Dependencies:** `CcApplication`, `CcShellModel`, `CcPanel` framework, GTK template system, GLib main loop/timers.
- **Integration role:** Registered in `main.c` panel loader vtable under panel id `"dynamic-panel"`; template loaded from `/org/gnome/control-center/tests/panels/gtp-dynamic-panel.ui`.
- **Risks:** Uses `g_application_get_default()` and casts to `CC_APPLICATION` without explicit null/type checks; timer callback ignores `self` lifetime and does not cancel if panel/app state changes.
- **Study notes:** Demonstrates shell-level panel visibility control from inside a panel implementation, not just widget-level hide/show.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-dynamic-panel.h`
- **Purpose:** Public type declaration for `GtpDynamicPanel`.
- **Important symbols/config:** `GTP_TYPE_DYNAMIC_PANEL`, `G_DECLARE_FINAL_TYPE(..., CcPanel)`.
- **Dependencies:** `shell/cc-panel.h` and GObject type macros.
- **Integration role:** Enables panel type registration function pointer (`gtp_dynamic_panel_get_type`) in loader vtable.
- **Risks:** Minimal; mostly macro-level ABI surface.
- **Study notes:** Standard GNOME header pattern with `G_BEGIN_DECLS`/`G_END_DECLS`.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-static-init.blp`
- **Purpose:** Blueprint UI template for a simple static test panel.
- **Important symbols/config:** `template $GtpStaticInit: $CcPanel`, `Adw.StatusPage` with static title/description.
- **Dependencies:** GTK4 + libadwaita, plus C-side template initialization.
- **Integration role:** Compiled to `.ui`, packed into GResource, loaded in `gtp_static_init_class_init()`.
- **Risks:** Mostly resource/template name coupling risk.
- **Study notes:** Serves as baseline panel with no runtime interaction logic.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-static-init.c`
- **Purpose:** Implements final `CcPanel` type and a standalone static initializer function.
- **Important symbols/config:** `gtp_static_init_func()` logs `"running outside the panel instance"`; vtable in `main.c` references this as init hook.
- **Dependencies:** `CcPanel`, GTK template loading, GLib logging.
- **Integration role:** Registered as `"static-init"` test panel with both type getter and static init function in loader vtable.
- **Risks:** Static init side effects are only logging here; future changes could introduce order-sensitive startup behavior.
- **Study notes:** Illustrates panel-loader support for per-panel static initialization separate from instance lifecycle.

### `sources/desktop/gnome-control-center/tests/interactive-panels/gtp-static-init.h`
- **Purpose:** Public declarations for `GtpStaticInit` type and its static init function.
- **Important symbols/config:** `GTP_TYPE_STATIC_INIT`, `G_DECLARE_FINAL_TYPE`, `void gtp_static_init_func(void);`.
- **Dependencies:** `shell/cc-panel.h`.
- **Integration role:** Exposes symbols used by `main.c` test panel registration.
- **Risks:** Function signature must match expected loader init callback type.
- **Study notes:** Clear example of exposing both GType and an out-of-instance initializer hook.

### `sources/desktop/gnome-control-center/tests/interactive-panels/main.c`
- **Purpose:** Test executable entry point that boots a control-center shell with overridden panel set.
- **Important symbols/config:** `test_panels[]` (`"dynamic-panel"`, `"static-init"`), `cc_panel_loader_override_vtable(...)`, manual `g_resources_register(...)`, `override_xdg_data_dirs()`.
- **Dependencies:** GTK/GLib app runtime, control-center shell internals (`cc-application`, `cc-panel-loader`), generated resources (`resources.h`, `test-panels-resources.h`).
- **Integration role:** Central composition point connecting custom panels, resources, and runtime search-path tweaks for interactive panel testing.
- **Risks:** Global override behavior may mask/default-loader behavior; `XDG_DATA_DIRS` mutation is process-global and can affect test reproducibility if environment assumptions differ.
- **Study notes:** Useful reference for injecting test panels into the real shell without modifying production panel registry.

### `sources/desktop/gnome-control-center/tests/interactive-panels/meson.build`
- **Purpose:** Build recipe for compiling test panel UI/resources and linking `test-interactive-panels`.
- **Important symbols/config:** Blueprint batch compile target, `gnome.compile_resources('test-panels-resources', 'panels.gresource.xml', ...)`, executable `test-interactive-panels`.
- **Dependencies:** Meson fs module helpers, `blueprint_compiler`, GNOME resource tooling, `shell_deps`, `libtestshell_dep`.
- **Integration role:** Ensures `.blp -> .ui` outputs are available as dependencies for GResource C source generation and final test binary.
- **Risks:** Build breaks if blueprint compiler unavailable or filename/resource suffix mapping changes; resource dependency chain must stay aligned.
- **Study notes:** Demonstrates correct Meson ordering: compile Blueprint first, then consume compiled `.ui` in `compile_resources`.

### `sources/desktop/gnome-control-center/tests/interactive-panels/panels.gresource.xml`
- **Purpose:** Declares UI files to embed in test GResource namespace.
- **Important symbols/config:** Prefix `/org/gnome/control-center/tests/panels`; files `gtp-dynamic-panel.ui`, `gtp-static-init.ui`; `preprocess="xml-stripblanks"`.
- **Dependencies:** Generated `.ui` files from Blueprint compile step.
- **Integration role:** Resource paths are consumed directly by `gtk_widget_class_set_template_from_resource(...)` in both panel classes.
- **Risks:** Prefix/file mismatches immediately break template loading at runtime.
- **Study notes:** Confirms the exact runtime resource contract shared between Meson generation and panel class init code.

