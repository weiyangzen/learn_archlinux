# Research: sources/desktop/plasma-workspace/logout-greeter/shutdowndlg.cpp

Source group: `group-012669-eb7b7deba4cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/logout-greeter/CMakeLists.txt`
- **Purpose**: Builds and installs the `ksmserver-logout-greeter` helper executable, wires D-Bus adaptor generation, optional PackageKit support, and tests.
- **Important symbols/config**:
  - `LOGOUT_GREETER_SRCS`: core source list.
  - `ecm_qt_declare_logging_category(...)`: defines `LOGOUT_GREETER` category (`kde.logout_greeter`, default `Info`).
  - `qt_add_dbus_adaptor(... org.kde.LogoutPrompt.xml ...)`: generates adaptor source for D-Bus API exposure.
  - `PACKAGEKIT_OFFLINE_UPDATES`: compile-time feature flag adding `PK::packagekitqt6` and macro definition.
  - `kdbusaddons_generate_dbus_service_file(...)`: emits session service file for `org.kde.LogoutPrompt`.
- **Dependencies**: Qt Widgets/Quick/DBus, KDE Frameworks (`I18n`, `Package`, `WindowSystem`, `ConfigCore`), PlasmaQuick, `PW::KWorkspace`, X11, LayerShellQt, optional PackageKitQt6.
- **Integration role**: Produces a libexec D-Bus service component used by Plasma session/logout flow.
- **Risks**:
  - Feature skew when `PACKAGEKIT_OFFLINE_UPDATES` differs across distros/builds.
  - Hard dependency on X11 + LayerShellQt linkage paths can cause platform/build portability issues.
- **Study notes**: Trace generated `logoutpromptadaptor` and the installed D-Bus service name/path when debugging activation failures.

## `sources/desktop/plasma-workspace/logout-greeter/greeter.cpp`
- **Purpose**: Implements the D-Bus-facing greeter controller that creates per-screen shutdown dialogs and exits on accept/reject/focus loss.
- **Important symbols/config**:
  - `Greeter::Greeter(...)`: registers `/LogoutPrompt` object and `org.kde.LogoutPrompt` service.
  - `init()`: guards against existing `org.kde.Shutdown`, sets focus watchdog (3s) in non-windowed mode, adopts current/future screens.
  - `promptLogout/promptShutDown/promptReboot/promptAll`: set `m_shutdownType` then call `init()`, with reentrancy guard via `m_running`.
  - `eventFilter(...)`: clicking outside dialog geometry triggers `quit()`.
- **Dependencies**: Qt app/screen/window lifecycle, Qt D-Bus, `KSMShutdownDlg`, `KPackage::Package`, `KWorkSpace::ShutdownType`.
- **Integration role**: Runtime orchestrator between D-Bus API and UI windows; handles multi-monitor dialog lifecycle.
- **Risks**:
  - `m_running` is set true but never reset; instance is effectively single-use by design, which may surprise future maintainers.
  - Focus-based auto-quit can terminate prompt in edge compositor/focus scenarios.
  - Click-outside logic uses geometry checks across dialogs; unusual coordinate issues could cause unintended close.
- **Study notes**: Confirm expected process lifecycle from caller (likely one prompt per process launch), since re-prompting in-process is intentionally blocked.

## `sources/desktop/plasma-workspace/logout-greeter/greeter.h`
- **Purpose**: Declares `Greeter` interface, D-Bus-invokable prompt slots, and internal state for dialog management.
- **Important symbols/config**:
  - Public slots: `promptLogout`, `promptShutDown`, `promptReboot`, `promptAll`.
  - State fields: `m_running`, `m_shutdownType`, `m_dialogs`, `m_windowed`, immutable `m_package`.
  - Private helpers: `quit()`, `adoptScreen(QScreen*)`, `eventFilter(...)`.
- **Dependencies**: Qt `QObject`/event filtering, KDE `KWorkSpace::ShutdownType`, `KPackage::Package`, forward-declared `KSMShutdownDlg`, `QScreen`.
- **Integration role**: Contract boundary used by generated D-Bus adaptor and `main.cpp`.
- **Risks**:
  - Ownership model relies on Qt object lifetimes plus manual list maintenance; desync bugs are possible if signal ordering changes.
- **Study notes**: Header indicates design intent: one controller owning multiple dialogs, with prompt selection exposed strictly via slots.

## `sources/desktop/plasma-workspace/logout-greeter/main.cpp`
- **Purpose**: Entry point that configures rendering/session behavior, parses CLI options, preloads session capability state, loads Look-and-Feel package, and starts event loop.
- **Important symbols/config**:
  - `Qt::AA_DisableSessionManager`: avoids session manager interactions.
  - `graphicsDriverIsBroken()`: probes OpenGL context; falls back to `QSGRendererInterface::Software`.
  - CLI options: `--windowed`, `--lookandfeel <name>`.
  - Reads `kdeglobals` `KDE/LookAndFeelPackage` default.
  - Preload/wait: `SessionManagement` state wait loop if `Loading`.
- **Dependencies**: Qt GUI/Quick/OpenGL/CLI/DBus plumbing, KDE config + package loader, sessionmanagement backend, `Greeter`.
- **Integration role**: Bootstraps service runtime and ties user/session config to greeter UI theme behavior.
- **Risks**:
  - Blocking wait loop on `SessionManagement::Loading` may hang if backend never transitions.
  - Invalid LNF package only logs warning; downstream dialog init may still fail visually.
- **Study notes**: The explicit session preload comment signals historical QML context-property coupling; useful refactor target is direct QML import of session API.

## `sources/desktop/plasma-workspace/logout-greeter/shutdowndlg.cpp`
- **Purpose**: Implements full-screen/windowed QML shutdown dialog behavior, system capability discovery, and action handling (logout/reboot/halt/suspend/lock/update flows).
- **Important symbols/config**:
  - Constructor configures platform-specific window behavior:
    - Wayland: LayerShell overlay + exclusive keyboard when non-windowed.
    - X11: sets `WM_WINDOW_ROLE`, class hints, skip taskbar/pager/switcher.
  - QML context properties: `maysd`, `sdtype`, `ShutdownType` map, `spdMethods`, `canLogout`, reboot firmware/bootloader flags, `softwareUpdatePending`.
  - Asynchronous login1 property queries via system D-Bus (`org.freedesktop.login1`) for firmware/bootloader reboot support.
  - `init(package)`: loads `logoutmainscript`, fallback package retry, connects root QML signals to slots.
  - Slots perform `SessionManagement` requests and emit `accepted`/`rejected`.
  - Offline updates (`PACKAGEKIT_OFFLINE_UPDATES`):
    - Reads `/system-update` symlink target for pending update/upgrade detection.
    - Uses PackageKit offline API for cancel/trigger operations.
- **Dependencies**: Qt Quick/QML/DBus/Process/JSON, KDE i18n/window effects/window system/X11 extras, LayerShellQt, Plasma style setup, SessionManagement, optional PackageKit.
- **Integration role**: UI/action execution core; bridges QML theme script events to system session power-management operations.
- **Risks**:
  - Many runtime assumptions depend on D-Bus services (`login1`, PackageKit) and external tool `bootctl`; failures are mostly soft-logged.
  - Uses old SIGNAL/SLOT string-based connections, less compile-time safety.
  - Recursive fallback `init(package.fallbackPackage())` depends on valid fallback chain.
  - Hot-path update checks rely on filesystem symlink semantics (`/system-update`), distro/systemd behavior sensitive.
- **Study notes**: For behavior debugging, inspect QML `logoutmainscript` signal emissions and context property expectations first; this file is the primary C++-QML contract.

## `sources/desktop/plasma-workspace/logout-greeter/shutdowndlg.h`
- **Purpose**: Declares `KSMShutdownDlg` API and slots/signals for shutdown interaction workflow.
- **Important symbols/config**:
  - Inherits `PlasmaQuick::QuickViewSharedEngine`.
  - Public lifecycle: ctor + `init(const KPackage::Package&)`.
  - Action slots: logout/halt/reboot/suspend/lock/update cancel.
  - Private update helpers: `updateTriggered()`, `upgradeTriggered()`, `cancelSoftwareUpdate()`, optional `setTriggerAction(...)`.
  - Embedded `SessionManagement m_session`.
- **Dependencies**: PlasmaQuick, `kworkspace.h`, `sessionmanagement.h`, `KPackage`, optional `PackageKit/Offline`.
- **Integration role**: Interface consumed by `Greeter`; emits `accepted/rejected` consumed to terminate greeter process.
- **Risks**:
  - `m_result` bitfield exists but is not visibly used in provided implementation, suggesting stale API surface.
- **Study notes**: Header is a good map of user-triggered operations; compare against QML theme signals to verify full action coverage.

