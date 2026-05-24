# Research: sources/desktop/gtk/examples/application1/org.gtk.exampleapp.desktop

Source group: `group-010438-bf8dbaf76730`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/examples/application1/Makefile.example`
- **Purpose:** Minimal manual build script for GTK4 example app outside Meson.
- **Important symbols/config:**  
  - `CC ?= gcc` (overridable compiler)  
  - `PKGCONFIG = $(shell which pkg-config)`  
  - `CFLAGS/LIBS` from `pkg-config gtk4`  
  - `SRC = main.c exampleapp.c exampleappwin.c`, `OBJS = $(SRC:.c=.o)`  
  - Targets: `all`, pattern rule `%.o`, `exampleapp`, `clean`.
- **Dependencies:** `gcc`/compatible C compiler, `pkg-config`, GTK4 dev package.
- **Integration role:** Alternate to Meson build; produces `exampleapp` binary matching desktop entry `Exec`.
- **Risks:** `which pkg-config` can fail silently; no install target; object/output naming uses `$(@F)` (basename), which can collide in larger trees.
- **Study notes:** Good for understanding direct compile/link flags before moving to Meson workflow.

### `sources/desktop/gtk/examples/application1/README`
- **Purpose:** Run-uninstalled desktop integration steps for GNOME Shell.
- **Important symbols/config:** Rewrites `@bindir@` in desktop file to `$PWD`; copies desktop file and icon into user-local XDG locations.
- **Dependencies:** Shell tools (`mkdir`, `sed`, `cp`), GNOME/XDG desktop lookup behavior.
- **Integration role:** Bridges build output with launcher/icon discovery without system install.
- **Risks:** Hardcodes icon size/path (`48x48`); stale copied files if binary path changes.
- **Study notes:** Demonstrates practical desktop-entry testing loop during development.

### `sources/desktop/gtk/examples/application1/exampleapp.c`
- **Purpose:** Defines `ExampleApp` (`GtkApplication` subclass) and app lifecycle handlers.
- **Important symbols/config:**  
  - `struct _ExampleApp { GtkApplication parent; }`  
  - `G_DEFINE_TYPE(ExampleApp, ..., GTK_TYPE_APPLICATION)`  
  - Handlers: `example_app_activate`, `example_app_open`  
  - `example_app_new()` sets `"application-id" = "org.gtk.exampleapp"` and `"flags" = G_APPLICATION_HANDLES_OPEN`.
- **Dependencies:** GTK/GIO types (`GApplication`, `GtkApplication`, `GFile`, window APIs), `exampleappwin` API.
- **Integration role:** Central orchestrator: creates/presents window on activate; reuses first window and dispatches files via `example_app_window_open` on open.
- **Risks:** Assumes first window in list is suitable for all file opens; `hint` unused; open behavior is placeholder until window open logic is implemented.
- **Study notes:** Core pattern for GTK app architecture: subclass app + override class vfuncs.

### `sources/desktop/gtk/examples/application1/exampleapp.h`
- **Purpose:** Public type/function declarations for `ExampleApp`.
- **Important symbols/config:** `EXAMPLE_APP_TYPE`, `G_DECLARE_FINAL_TYPE(...)`, `example_app_new(void)`.
- **Dependencies:** GTK headers and GObject type system macros.
- **Integration role:** Shared contract used by `main.c` and window module.
- **Risks:** None significant; minimal API surface.
- **Study notes:** Shows modern GObject declaration style (final type in header, define in `.c`).

### `sources/desktop/gtk/examples/application1/exampleapp.png`
- **Purpose:** Application icon asset referenced by desktop entry (`Icon=exampleapp`) and README copy step.
- **Important symbols/config:** PNG binary; header indicates **48x48 RGBA** image (matches `hicolor/48x48/apps` destination).
- **Dependencies:** Desktop icon theme resolution.
- **Integration role:** Visual identity for launcher/shell integration.
- **Risks:** Single-size icon only; no scalable/SVG or multi-resolution variants for HiDPI.
- **Study notes:** Keep naming aligned with desktop entry icon key (`exampleapp`).

### `sources/desktop/gtk/examples/application1/exampleappwin.c`
- **Purpose:** Defines `ExampleAppWindow` (`GtkApplicationWindow` subclass) and window-level API stubs.
- **Important symbols/config:**  
  - `struct _ExampleAppWindow { GtkApplicationWindow parent; }`  
  - `G_DEFINE_TYPE(..., GTK_TYPE_APPLICATION_WINDOW)`  
  - `example_app_window_new()` sets `"application"` property  
  - `example_app_window_open()` currently empty.
- **Dependencies:** GTK window classes, `ExampleApp` type.
- **Integration role:** Window object created by app activate/open flows; intended location for file-open UI behavior.
- **Risks:** Current no-op `open` means file arguments are ignored; init/class_init empty so no UI is built yet.
- **Study notes:** This is scaffolding for later tutorial steps (UI/template/actions typically added here).

### `sources/desktop/gtk/examples/application1/exampleappwin.h`
- **Purpose:** Public declarations for window type and APIs.
- **Important symbols/config:** `EXAMPLE_APP_WINDOW_TYPE`, `G_DECLARE_FINAL_TYPE`, constructors/open method prototypes.
- **Dependencies:** GTK + `exampleapp.h`.
- **Integration role:** Interface consumed by `exampleapp.c` for window creation and file dispatch.
- **Risks:** API promises `open` behavior not yet implemented.
- **Study notes:** Clear separation of app-level and window-level responsibilities.

### `sources/desktop/gtk/examples/application1/main.c`
- **Purpose:** Program entrypoint.
- **Important symbols/config:** `g_application_run(G_APPLICATION(example_app_new()), argc, argv)`.
- **Dependencies:** GTK/GApplication runtime and `exampleapp_new`.
- **Integration role:** Hands lifecycle control to GApplication; all behavior delegated to subclass callbacks.
- **Risks:** None beyond downstream app implementation.
- **Study notes:** Canonical minimal GTK main.

### `sources/desktop/gtk/examples/application1/meson.build`
- **Purpose:** Meson build definition for example binary.
- **Important symbols/config:** `executable('exampleapp', ... dependencies: libgtk_dep, c_args: common_cflags)`.
- **Dependencies:** Meson project context providing `libgtk_dep` and `common_cflags`.
- **Integration role:** Primary build system counterpart to `Makefile.example`.
- **Risks:** File relies on parent Meson scope variables; not standalone.
- **Study notes:** Good reference for integrating sample into larger Meson-based GTK source tree.

### `sources/desktop/gtk/examples/application1/org.gtk.exampleapp.desktop`
- **Purpose:** Desktop launcher metadata.
- **Important symbols/config:**  
  - `Type=Application`, `Name=Example`, `Icon=exampleapp`, `StartupNotify=true`  
  - `Exec=@bindir@/exampleapp` placeholder.
- **Dependencies:** Desktop environment parsing `.desktop` files; bindir substitution during install or README sed workaround.
- **Integration role:** Connects built binary + icon to shell launcher UX.
- **Risks:** `Exec` unusable until substitution; minimal metadata (no categories, no MIME handling).
- **Study notes:** Pairs with `application-id` (`org.gtk.exampleapp`) for consistent app identity across runtime/desktop integration.

