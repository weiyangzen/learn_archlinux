# Research: sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/config-kimpanel.h.cmake

Source group: `group-011748-376560d785d9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/CMakeLists.txt`

**Purpose**
Builds the IBus backend executables for Kimpanel when required dependencies are present.

**Important symbols / configuration**
- Gated by `IBUS_FOUND`, `GLIB2_FOUND`, `GOBJECT_FOUND`.
- Generates `config-kimpanel.h` from `config-kimpanel.h.cmake`.
- Requires XCB components: `XCB_XCB_FOUND` and `XCB_KEYSYMS_FOUND`.
- Sets `CMAKE_C_STANDARD 99` (needed by included C sources).
- Builds:
  - `kimpanel-ibus-panel` from `ibus15/*` sources.
  - `kimpanel-ibus-panel-launcher` from `launcher.cpp`.
- Defines `QT_NO_KEYWORDS` for `kimpanel-ibus-panel`.
- Installs both targets to `${KDE_INSTALL_LIBEXECDIR}`.

**Dependencies**
- Qt: `Core`, `DBus`, `Gui`, `GuiPrivate`
- GLib/GObject via CMake/PkgConfig
- IBus via `PkgConfig::IBUS`
- XCB keysyms

**Integration role**
- This is the build-time integration point connecting KDE/Qt code with IBus/GLib/XCB runtime.
- Commented-out lines show intended/legacy IBus component XML install flow (`kimpanel.xml`), currently disabled.

**Risks**
- Feature silently unavailable if any dependency probe fails.
- `Qt::GuiPrivate` is private API linkage, potentially brittle across Qt versions.
- Disabled XML installation may affect IBus component discovery depending on launch flow.

**Study notes**
- Cross-check how `kimpanel-ibus-panel` is discovered now if XML install remains disabled.
- Verify whether all distros provide required XCB keysyms package names compatible with this probe logic.

---

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/README`

**Purpose**
Minimal runtime note for starting the IBus panel backend manually.

**Important symbols / configuration**
- States version requirement: `ibus>=1.1.0` (and explicitly not `0.1.1`).
- Start command:
  - `ibus-daemon --panel=/...prefix.../lib/libexec/kimpanel-ibus-panel`

**Dependencies**
- Running `ibus-daemon` with custom `--panel` executable path.

**Integration role**
- Documents manual wiring between IBus daemon and KDE panel executable.

**Risks**
- Typo (`WARINGING`) and old/manual path example could confuse users.
- Hardcoded path shape may not match all install layouts.

**Study notes**
- Confirm modern preferred invocation path and whether launcher supersedes this manual command in normal desktop startup.

---

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/config-kimpanel.h.cmake`

**Purpose**
Template header injecting install-time libexec directory into compiled code.

**Important symbols / configuration**
- Defines:
  - `KIMPANEL_LIBEXEC_DIR "${KDE_INSTALL_FULL_LIBEXECDIR}"`

**Dependencies**
- CMake configure-time substitution of KDE install dir variable.

**Integration role**
- Provides launcher/runtime code with absolute libexec root to locate `kimpanel-ibus-panel`.

**Risks**
- If install prefix/libexec dir changes unexpectedly, launcher path resolution can break.

**Study notes**
- Verify this generated header is included wherever executable paths are constructed (confirmed in `launcher.cpp`).

---

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/kimpanel.xml.in`

**Purpose**
IBus component descriptor template for panel component registration.

**Important symbols / configuration**
- Component name: `org.freedesktop.IBus.Panel`
- Exec path template: `@KDE_INSTALL_LIBEXECDIR@/kimpanel-ibus-panel`
- Metadata includes version `1.5.8`, author, GPL, KDE homepage.

**Dependencies**
- Requires CMake `configure_file` substitution and install step to become active.

**Integration role**
- Intended to let IBus discover/identify this panel component declaratively.

**Risks**
- In this tree, generation/install in `CMakeLists.txt` is commented out, so descriptor may be unused.
- Stale metadata risk (e.g., fixed version string) if not maintained.

**Study notes**
- Determine whether runtime now relies fully on launcher/DBus orchestration instead of XML-based component registration.

---

### FILE: `sources/desktop/plasma-desktop/applets/kimpanel/backend/ibus/launcher.cpp`

**Purpose**
Small DBus-aware launcher process that conditionally starts `kimpanel-ibus-panel`.

**Important symbols / configuration**
- Class: `IBusPanelLauncher : QCoreApplication`
- Single-instance DBus service guard:
  - `org.kde.impanel.IBusPanelLauncher`
- Watches session bus services:
  - `org.kde.impanel`
  - `org.freedesktop.IBus`
- Connects to `org.kde.impanel2.PanelRegistered` signal and quits when panel is registered.
- Launch path:
  - `KIMPANEL_LIBEXEC_DIR "/kimpanel-ibus-panel"`
  - started via `QProcess::startDetached(...)`.

**Dependencies**
- Qt Core + Qt DBus + generated `config-kimpanel.h`
- Session DBus availability and service naming contracts.

**Integration role**
- Runtime glue that starts the IBus panel only when:
  - Kimpanel applet service exists, and
  - IBus service is present.
- Exits if applet disappears, preventing orphan launcher behavior.

**Risks**
- `startDetached` result is not checked; launch failures are silent.
- Relies on exact DBus service/interface/signal names; renames break behavior.
- Potential race windows around service registration/discovery (mitigated partly by watchers and startup checks).

**Study notes**
- Review how/where this launcher is started in desktop session lifecycle.
- Verify failure observability/logging for missing executable or DBus issues.

