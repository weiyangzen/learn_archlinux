# Research: sources/desktop/plasma-desktop/applets/kimpanel/backend/scim/config-scim.h.cmake

Source group: `group-011751-8cff1e50ea10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/applets/kimpanel/backend/scim/CMakeLists.txt`

- **Purpose**: Conditionally builds and installs the SCIM backend panel bridge executable when SCIM is detected.
- **Important symbols/config**:
  - `if(SCIM_FOUND)`: hard gate for this backend.
  - `SCIM_ICON_DIR` from `${PC_SCIM_PREFIX}/share/scim/icons` and injected via `configure_file`.
  - Target: `kimpanel-scim-panel` from `main.cpp`, with `AUTOMOC TRUE`.
  - Install destination: `${KDE_INSTALL_LIBEXECDIR}`.
- **Dependencies**: `Qt::Core`, `Qt::DBus`, `PkgConfig::SCIM`.
- **Integration role**: Produces the runtime helper process that connects SCIM panel-agent events to KDE kimpanel DBus signals.
- **Risks**:
  - Build silently skipped if `SCIM_FOUND` is false (feature disappears without explicit failure).
  - `SCIM_ICON_DIR` correctness depends on pkg-config prefix layout.

---

### `sources/desktop/plasma-desktop/applets/kimpanel/backend/scim/README`

- **Purpose**: Legacy operator instructions for building and wiring SCIM panel replacement.
- **Important symbols/config**:
  - Tells user to switch SCIM global setting `/DefaultPanelProgram` from `scim-panel-gtk` to `scim-panel-dbus`.
- **Dependencies**: Assumes SCIM installed and writable global config (example path `/etc/scim/global`).
- **Integration role**: Documents how this backend is selected at SCIM runtime.
- **Risks**:
  - Instructions appear stale versus current CMake target (`kimpanel-scim-panel` vs `scim-panel-dbus` binary naming).
  - Uses `qmake/make` flow while source is now CMake-based.
  - “reboot” guidance is operationally heavy; process restart likely sufficient.

---

### `sources/desktop/plasma-desktop/applets/kimpanel/backend/scim/config-scim.h.cmake`

- **Purpose**: Template header exposing compile-time SCIM icon directory.
- **Important symbols/config**:
  - `#define SCIM_ICON_DIR "@SCIM_ICON_DIR@"`.
- **Dependencies**: Filled by CMake `configure_file` from `CMakeLists.txt`.
- **Integration role**: Used by runtime property/icon setup in `main.cpp` (`/Logo` icon path, fallback branding icon).
- **Risks**:
  - If path substitution is wrong, UI properties may reference missing icons.

---

### `sources/desktop/plasma-desktop/applets/kimpanel/backend/scim/main.cpp`

- **Purpose**: Main SCIM-to-kimpanel bridge daemon/executable; receives SCIM `PanelAgent` callbacks and emits/consumes DBus messages for KDE input panel UI.
- **Important symbols/configuration**:
  - Core globals: `_panel_agent`, `_dbus_handler`, `_config`, `_helper_list`.
  - Event transport: custom `DBusEvent` (`QEvent` type `1988`) to marshal cross-thread SCIM callbacks into Qt event handling.
  - `DBusHandler`:
    - Subscribes to incoming DBus control calls (`MovePreeditCaret`, `SelectCandidate`, `TriggerProperty`, `ReloadConfig`, `Configure`, etc.).
    - Emits outgoing UI update signals on `/kimpanel`, interface `org.kde.kimpanel.inputmethod` (`ShowPreedit`, `UpdateLookupTable`, `RegisterProperties`, etc.).
  - Conversion helpers: `AttrList2String`, `LookupTable2VariantList`, `Property2String`, property filtering via `PropertyList2LeafOnlyStringList`.
  - SCIM wiring: `initialize_panel_agent()` connects a large set of SCIM signals to local slot_* functions.
  - Runtime options: `--config`, `--display`, `--daemon`, `--no-stay`, debug verbosity/output.
- **Dependencies**:
  - Qt: `QCoreApplication`, `QDBusConnection`, `QDBusMessage`, `QThread`, `QProcess`, containers/metatype system.
  - SCIM C++ API (`scim.h`): `PanelAgent`, config modules, helper/factory/property types.
  - POSIX: signals and process/env helpers.
- **Integration role**:
  - Acts as compatibility adapter between SCIM IM engine ecosystem and Plasma kimpanel frontend over DBus.
  - Manages helper lifecycle and exposes SCIM properties/actions as panel menu/property operations.
- **Risks / technical debt**:
  - **Initialization ordering risk**: `_dbus_handler` is created and panel thread started before `QCoreApplication app(...)`; callbacks using `qApp->postEvent(...)` could race before `qApp` exists.
  - **Legacy/unused argv path**: `new_argv` is built (including synthesized `--display`) but never passed to `QCoreApplication`; likely dead code or incomplete refactor.
  - **Thread-safety ambiguity**: many globals; lock usage is partial (e.g., lock/unlock slots commented out), relying heavily on event serialization.
  - **Abrupt exit path**: `DBusHandler::Exit()` calls `exit(1)` directly after stop requests, bypassing graceful Qt shutdown path.
  - **Protocol fragility**: heavy use of string-encoded property payloads (`key:label:icon:tip:state`) and positional `QVariantList` conventions.
- **Study notes**:
  - Trace end-to-end flow from SCIM callback (`slot_update_*`) -> `DBusEvent` -> `DBusHandler::event()` -> emitted kimpanel DBus signal.
  - Verify DBus contract compatibility with current kimpanel consumers.
  - Check whether startup ordering is intentionally relying on SCIM callbacks only after event loop starts; if not, reorder app construction first.

