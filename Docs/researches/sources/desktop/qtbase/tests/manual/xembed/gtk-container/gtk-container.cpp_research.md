# Research: sources/desktop/qtbase/tests/manual/xembed/gtk-container/gtk-container.cpp

Source group: `group-017401-0cbf589a07fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/xembed/gtk-container/CMakeLists.txt`

**Purpose**
- Defines a Qt manual test binary `gtk-container` for XEmbed interoperability testing between GTK and Qt/X11 apps.

**Important symbols / configuration**
- `qt_find_package(GTK3 MODULE)` and `qt_find_package(X11 MODULE)`: optional-module style discovery for GTK3 and X11.
- `qt_internal_add_manual_test(gtk-container ...)`: registers non-automated manual test target.
- `GUI`: marks it as GUI test executable.
- `DEFINES GDK_VERSION_MIN_REQUIRED=GDK_VERSION_3_6`: constrains minimum GTK/GDK API baseline at compile time.
- Links to private Qt APIs: `Qt::CorePrivate`, `Qt::GuiPrivate`.

**Dependencies**
- External: `PkgConfig::GTK3`, `X11::X11`.
- Qt: `Qt::Core`, `Qt::Gui`, plus private modules.

**Integration role**
- CMake-side build wiring for the manual xembed/gtk-container test in QtBase.
- Coexists with qmake `.pro` file for dual build-system compatibility in Qt sources.

**Risks**
- Reliance on private Qt libraries can break with internal refactors.
- X11-only dependency limits portability (not Wayland-native).
- GTK3 requirement may fail in environments with only GTK4 or missing pkg-config metadata.

**Study notes**
- Compare with nearby `xembed` manual tests to map expected client-side executable contract.
- Verify whether `GDK_VERSION_MIN_REQUIRED` is still sufficient for current distro GTK3 headers.

---

## FILE: `sources/desktop/qtbase/tests/manual/xembed/gtk-container/gtk-container.cpp`

**Purpose**
- Implements a GTK host container using `GtkSocket` (XEmbed host) and launches a client app with the socket XID so the client can embed into this GTK window.

**Important symbols / behavior**
- Global `gchar *cmd`: stores client executable command from argv.
- `launch_app(GtkButton*, guint32 *id)`: builds `"<cmd> <socket-id>"` and starts it asynchronously via `g_spawn_command_line_async`.
- `main(...)`:
  - Validates CLI usage (`argv[1]` required).
  - Initializes GTK, creates window + vertical box + `GtkSocket` + launch button.
  - Connects `"plug-removed"` and `"delete-event"` to `gtk_main_quit`.
  - Gets socket ID with `gtk_socket_get_id(GTK_SOCKET(sock))`.
  - Passes socket ID pointer to button click callback, then runs `gtk_main()`.

**Dependencies**
- GTK3 headers: `<gtk/gtk.h>`, `<gtk/gtkx.h>` (`GtkSocket` lives in gtkx/X11 extension path).
- GLib process spawning/signals.
- Implicit X11/XEmbed runtime behavior.

**Integration role**
- Manual harness for testing embedding behavior with external client apps (likely Qt xembed client tests).
- Acts as “container side” counterpart in xembed scenarios.

**Risks**
- Memory leaks: `cmd` and callback `command` are not freed.
- Weak argument policy: allows only exactly one client command token; complex commands/args need shell quoting and may be brittle.
- Uses deprecated/legacy embedding path (`GtkSocket`/XEmbed), tied to X11 and not usable on Wayland-native flows.
- Callback receives pointer to stack-local `id`; safe only while `main` stack frame remains alive (it does here), but pattern is fragile for refactors.

**Study notes**
- Track paired client test to confirm expected CLI format (`<client> <socket-id>`).
- If modernizing, check GTK docs on `GtkSocket` deprecation trajectory and platform constraints.
- For reliability, consider ownership cleanup (`g_free`) and explicit error handling for spawn failures.

---

## FILE: `sources/desktop/qtbase/tests/manual/xembed/gtk-container/gtk-container.pro`

**Purpose**
- Legacy qmake project definition for building the same manual GTK container test app.

**Important symbols / configuration**
- `TEMPLATE = app`, `TARGET = gtk-container`: executable target.
- `QT_FOR_CONFIG += widgets-private`: enables access to private Qt config context.
- `CONFIG += X11`: forces X11 build mode.
- `QMAKE_USE += gtk3`: pulls GTK3 via qmake integration.
- `SOURCES += gtk-container.cpp`: single-source test app.

**Dependencies**
- qmake toolchain.
- Qt Widgets private config and X11 support.
- GTK3 development package.

**Integration role**
- Backward-compatible build path parallel to CMake in QtBase.
- Useful for environments/workflows still invoking qmake-based test builds.

**Risks**
- Dual build files can drift (CMake vs qmake settings divergence).
- Same X11/GTK3 availability constraints as CMake version.
- `widgets-private` dependence can be fragile across Qt internal changes.

**Study notes**
- Check consistency with `CMakeLists.txt` (defines, linked modules, feature flags) during maintenance.
- In Qt’s migration context, qmake file may remain for compatibility but is likely secondary to CMake.

