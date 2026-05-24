# Research: sources/desktop/kscreen/osd/org.kde.kscreen.osdService.xml

Source group: `group-010819-092593328e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kscreen/osd/CMakeLists.txt`
- **Purpose:** Builds and installs the `kscreen_osd_service` executable, wires QML + D-Bus, and registers activation metadata (D-Bus service, systemd user unit, global shortcut desktop file).
- **Important symbols/config:**
  - `add_executable(kscreen_osd_service ...)`
  - `ecm_add_qml_module(... URI "org.kde.kscreen.osd" ... OsdSelector.qml)`
  - `qt_add_dbus_adaptor(... org.kde.kscreen.osdService.xml ... KScreen::OsdManager)`
  - `ecm_generate_dbus_service_file(... NAME org.kde.kscreen.osdService ... SYSTEMD_SERVICE plasma-kscreen-osd.service)`
- **Dependencies:** `kscreen_common`, `Qt::DBus`, `Qt::Quick`, `KF6::{I18n,WindowSystem,Screen}`, `Plasma::Plasma`, `LayerShellQt::Interface`, ECM macros.
- **Integration role:** Defines the runtime contract: D-Bus name/object, QML module URI consumed by `QQuickView::loadFromModule`, and global shortcut action registration.
- **Risks:** Packaging/install path mismatches can break D-Bus activation; QML module URI/name drift breaks runtime load; adaptor XML/signature drift breaks calls.
- **Study notes:** Track how `kscreen_common` provides `common/osdaction.h`; verify generated adaptor header (`osdserviceadaptor.h`) expectations.

### FILE: `sources/desktop/kscreen/osd/Messages.sh`
- **Purpose:** Extracts translatable strings from `.cpp` and `.qml` into `kscreen_osd.pot`.
- **Important symbols/config:** `$XGETTEXT`, `find . -name "*.cpp" -o -name "*.qml"`, output `$podir/kscreen_osd.pot`.
- **Dependencies:** KDE i18n extraction environment (`XGETTEXT`, `podir`).
- **Integration role:** Part of localization pipeline for the OSD component.
- **Risks:** `find` expression precedence can be brittle if extended; script assumes env vars/tools are present.
- **Study notes:** Keep in sync with added file types or moved QML paths.

### FILE: `sources/desktop/kscreen/osd/main.cpp`
- **Purpose:** Minimal GUI-process entrypoint for D-Bus-driven OSD service.
- **Important symbols/config:** `QGuiApplication`, `setQuitOnLastWindowClosed(false)`, `KLocalizedString::setApplicationDomain("kscreen_osd")`, stack-allocated `KScreen::OsdManager`.
- **Dependencies:** Qt GUI event loop and KDE localization.
- **Integration role:** Keeps service alive to receive D-Bus calls and display QML OSD.
- **Risks:** If `OsdManager` fails to register D-Bus service, process still runs unless failure is handled elsewhere.
- **Study notes:** No CLI/config parsing; lifecycle is fully event-driven.

### FILE: `sources/desktop/kscreen/osd/org.kde.kscreen.desktop`
- **Purpose:** Registers “Display Configuration” service action and global shortcut to trigger OSD selector.
- **Important symbols/config:**
  - `Actions=ShowOSD`
  - `Exec=dbus-send ... org.kde.kscreen.osdService.showActionSelector`
  - `X-KDE-Shortcuts=Display,Meta+P`
  - `X-KDE-GlobalShortcutType=Service`
- **Dependencies:** `dbus-send`, KGlobalAccel integration, running D-Bus service.
- **Integration role:** User input entrypoint (keyboard shortcut/menu action) into OSD D-Bus method.
- **Risks:** Hardcoded D-Bus path/interface/method must match XML/adaptor exactly; shortcut conflicts can reduce discoverability.
- **Study notes:** Includes extensive translations for both app/action labels; migration key `X-KDE-Migrate-Shortcut` preserves legacy shortcut mapping.

### FILE: `sources/desktop/kscreen/osd/org.kde.kscreen.osdService.xml`
- **Purpose:** D-Bus introspection contract for OSD service.
- **Important symbols/config:** Interface `org.kde.kscreen.osdService`; methods `hideOsd`, `showActionSelector`.
- **Dependencies:** Used by `qt_add_dbus_adaptor` to generate adaptor glue.
- **Integration role:** Defines callable API from shortcut action and other clients.
- **Risks:** Signature/name changes require coordinated updates across desktop entry, adaptor generation, and manager slots.
- **Study notes:** Both methods are no-arg, no-return, making call semantics simple fire-and-forget.

### FILE: `sources/desktop/kscreen/osd/osd.cpp`
- **Purpose:** Implements per-output OSD UI creation/display and action dispatch.
- **Important symbols/config:**
  - Initializes `QQmlEngine` plasma style (`Plasma::setupPlasmaStyle`).
  - Lazy-creates `QQuickView`, loads `org.kde.kscreen.osd/OsdSelector`, injects `actions` property from `OsdAction::availableActions()`.
  - Connects QML `clicked(int)` to C++ slot `onOsdActionSelected(int)`.
  - Wayland path: `LayerShellQt::Window` overlay with on-demand keyboard interactivity.
  - X11 path: sets NET states/types via `KX11Extras`, applies post-show geometry workaround.
- **Dependencies:** Qt Quick/QML, KScreen output state, KWindowSystem/KX11Extras, LayerShellQt, Plasma styling.
- **Integration role:** UI layer between `OsdManager` orchestration and `OsdAction` application.
- **Risks:** Uses string-based signal/slot connect (`SIGNAL/SLOT`) without compile-time checks; QML load failures only logged; platform-specific behavior divergence (Wayland vs X11).
- **Study notes:** OSD auto-hides when output becomes disconnected/disabled/mode-less via output state signal hooks.

### FILE: `sources/desktop/kscreen/osd/osd.h`
- **Purpose:** Declares `KScreen::Osd` QObject and its signal/slot API.
- **Important symbols/config:** `osdActionSelected(OsdAction::Action)`, `showActionSelector()`, `hideOsd()`, output-bound state.
- **Dependencies:** `KScreen::Output`, `QQmlEngine`, `QQuickView`, `common/osdaction.h`.
- **Integration role:** Contract consumed by `OsdManager` for per-output OSD instances.
- **Risks:** Declares `m_osdTimer` and `m_timeout` but current source snippet does not use them (possible dead fields or future hooks).
- **Study notes:** Holds `QQuickView` in `std::unique_ptr`, matching lazy-create pattern in implementation.

### FILE: `sources/desktop/kscreen/osd/osdmanager.cpp`
- **Purpose:** Implements service-level orchestration: D-Bus endpoint, output selection, OSD instance lifecycle, and applying selected display actions.
- **Important symbols/config:**
  - Creates generated `OsdServiceAdaptor`.
  - Registers D-Bus object `/org/kde/kscreen/osdService` and service `org.kde.kscreen.osdService`.
  - Cleanup timer: single-shot 60s inactivity then `quit()`.
  - `showActionSelector()` fetches config asynchronously (`GetConfigOperation`), picks target output (panel preferred, else primary, else first usable).
  - On action selection: `OsdAction::applyAction(cfg, action)` then hide on `SetConfigOperation::finished`.
- **Dependencies:** KScreen config operations, Qt D-Bus, Qt timers/event loop, `Osd`.
- **Integration role:** Central coordinator between external D-Bus triggers and internal UI/action execution.
- **Risks:** Lambda captures config from async op; assumes config remains suitable through action apply path; no explicit handling if `registerService` fails; `qApp->quit()` hard-stops process on hide/cleanup.
- **Study notes:** `hideOsd()` defers quit with `singleShot(0)` to let QML signal handlers finish, indicating careful event-order handling.

### FILE: `sources/desktop/kscreen/osd/osdmanager.h`
- **Purpose:** Declares `OsdManager` and QML enum exposure helper.
- **Important symbols/config:**
  - `OsdActionForeign` with `QML_NAMED_ELEMENT(OsdAction)`, `QML_UNCREATABLE`, `QML_EXTENDED_NAMESPACE(KScreen::OsdAction)`.
  - Public slots `hideOsd()` / `showActionSelector()`.
  - `QMap<QString, KScreen::Osd *> m_osds`, `QTimer *m_cleanupTimer`.
- **Dependencies:** Qt object/QML registration macros, `common/osdaction.h`.
- **Integration role:** Bridges C++ enum namespace into QML module and defines D-Bus-callable slot surface.
- **Risks:** Raw-pointer map ownership relies on explicit `qDeleteAll`; safe in current implementation but sensitive to lifecycle changes.
- **Study notes:** QML-facing enum strategy avoids instantiation while exposing action constants.

### FILE: `sources/desktop/kscreen/osd/plasma-kscreen-osd.service`
- **Purpose:** Systemd user unit for D-Bus-activated OSD service.
- **Important symbols/config:**
  - `Type=dbus`, `BusName=org.kde.kscreen.osdService`
  - `ExecStart=@KDE_INSTALL_FULL_LIBEXECDIR@/kscreen_osd_service`
  - `PartOf=graphical-session.target`, `Slice=background.slice`, `Restart=no`.
- **Dependencies:** systemd user session + matching D-Bus service metadata.
- **Integration role:** Ensures service can be activated and managed within graphical session lifecycle.
- **Risks:** Template substitution (`@...@`) must be configured correctly at install time; mismatch with generated D-Bus service file can break activation.
- **Study notes:** `TimeoutSec=5sec` implies quick-start expectation; failures will surface quickly rather than hanging.

