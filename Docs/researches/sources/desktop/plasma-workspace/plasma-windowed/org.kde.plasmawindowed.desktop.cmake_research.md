# Research: sources/desktop/plasma-workspace/plasma-windowed/org.kde.plasmawindowed.desktop.cmake

Source group: `group-012698-97c67944100d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/CMakeLists.txt`

- **Purpose**: Builds and installs the `plasmawindowed` executable and its desktop file.
- **Important symbols/config**:
  - `TRANSLATION_DOMAIN="plasmawindowed"` for i18n extraction/runtime domain alignment.
  - `plasmawindowed-app_SRCS` defines core sources (`main`, corona, view).
  - `configure_file(...org.kde.plasmawindowed.desktop...)` generates install-time desktop entry.
- **Dependencies**:
  - Qt: `Widgets`, `Quick`, `Qml`.
  - KDE Frameworks: `I18n`, `IconThemes`, `XmlGui`, `DBusAddons`, `Notifications`, `Package`, `StatusNotifierItem`.
  - Plasma libs: `PlasmaQuick`, `Plasma`.
- **Integration role**: Connects build system to runtime DBus uniqueness behavior (desktop file needed for `KDBusService::Unique` comment).
- **Risks**:
  - Tight coupling to many KF/Plasma components; ABI/API shifts could break build.
  - Desktop file generation/install is runtime-critical for activation behavior.
- **Study notes**: This is the central dependency map for the module; useful for identifying runtime features (SNI, DBus, package loading).

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/Messages.sh`

- **Purpose**: Translation template extraction script.
- **Important symbols/config**:
  - `$XGETTEXT *.cpp *.h -o $podir/plasmawindowed.pot`.
- **Dependencies**: KDE l10n tooling environment (`$XGETTEXT`, `$podir`).
- **Integration role**: Keeps translatable strings in this target available to localization workflow.
- **Risks**: Only scans local `*.cpp/*.h`; strings outside these patterns won’t be extracted.
- **Study notes**: Domain matches CMake/main i18n domain (`plasmawindowed`).

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/main.cpp`

- **Purpose**: App entrypoint; initializes Qt/Plasma runtime, parses CLI, enforces single-instance behavior, loads requested plasmoid.
- **Important symbols/config**:
  - `KDBusService service(KDBusService::Unique)` for unique instance + activation forwarding.
  - CLI options: `--statusnotifier`, `--shell-plugin`, (debug builds) `--qmljsdebugger`.
  - Positional args: `applet [args...]`.
  - Env tweak: `QT_WAYLAND_DISABLE_FIXED_POSITIONS` temporarily set before `QApplication`.
  - Signal handling: quit on `SIGTERM` for gcov-friendly shutdown.
- **Dependencies**: Qt app/CLI/surface stack, `KLocalizedString`, `KSignalHandler`, `KDBusService`, corona/view classes.
- **Integration role**: Bridges command-line invocation and DBus re-activation into `PlasmaWindowedCorona::loadApplet` / `activateRequested`.
- **Risks**:
  - Argument contract is strict; no applet arg causes immediate `showHelp(1)` exit.
  - Behavior depends on DBus + desktop metadata consistency.
- **Study notes**: Wayland/OpenGL setup happens very early and likely affects rendering/compositor interop.

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/org.kde.plasmawindowed.desktop.cmake`

- **Purpose**: Desktop entry template for installed app metadata and startup semantics.
- **Important symbols/config**:
  - `Exec=@CMAKE_INSTALL_PREFIX@/bin/plasmawindowed`.
  - `NoDisplay=true` (hidden launcher but still installed).
  - `X-DBUS-StartupType=Unique`.
  - `X-KDE-Wayland-Interfaces=...` requests specific Wayland protocol interfaces.
  - Large localized `Name`/`Comment` catalog.
- **Dependencies**: CMake substitution, KDE desktop entry + DBus startup conventions, Wayland protocol availability.
- **Integration role**: Required runtime metadata for unique DBus service activation; aligns with CMake comment and `KDBusService::Unique`.
- **Risks**:
  - Hardcoded `Exec` path via install prefix; packaging/layout mismatches could break activation.
  - Wayland interface list may become stale vs compositor/protocol changes.
- **Study notes**: Even hidden entries can be functional dependencies for service behavior.

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/plasmawindowedcorona.cpp`

- **Purpose**: Implements a `Plasma::Corona` wrapper that loads/hosts applets in an application containment and manages activation requests.
- **Important symbols/config**:
  - Constructor loads shell package (`Plasma/Shell`) and calls `load()`.
  - `loadApplet(applet, arguments)`:
    - Prevents duplicate applet plugin IDs in first containment.
    - Reuses saved applet config group from `Applets/*` when plugin matches.
    - Fallback creates new applet instance (`id=0`).
  - `activateRequested(...)` reparses forwarded args and supports `--config` to open config UI.
  - `load()` loads/saves `plasmawindowed-appletsrc`, ensures a desktop containment exists, sets form factor to `Application`, removes containment “remove” action.
- **Dependencies**: Plasma containment/applet/plugin loader, KPackage loader, KConfig (`KSharedConfig`/`KConfigGroup`), Qt CLI parsing.
- **Integration role**: Core applet lifecycle manager between entrypoint, persistence config, and window view.
- **Risks**:
  - Uses only `containments().constFirst()` in `loadApplet`; implicit assumption about containment ordering.
  - Single `m_view` pointer overwritten per load; multi-window/activation scenarios may be fragile.
  - No recovery path beyond warning when applet load fails.
- **Study notes**: Comments indicate intentional lazy creation/persistence behavior via config access order.

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/plasmawindowedcorona.h`

- **Purpose**: Declares corona interface for loading applets, handling activation, and status-notifier mode.
- **Important symbols/config**:
  - Inherits `Plasma::Corona`.
  - Public API: `setHasStatusNotifier`, `loadApplet`.
  - Slots: `load`, `activateRequested`.
  - State: `m_containment`, `m_view`, `m_hasStatusNotifier`.
- **Dependencies**: Plasma core types, Qt meta-object system.
- **Integration role**: Contract used by `main.cpp` and `PlasmaWindowedView` flow.
- **Risks**: Raw pointer ownership (`m_view`, `m_containment`) relies on QObject parent/lifecycle discipline.
- **Study notes**: Minimal surface area; most behavior concentrated in `.cpp`.

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/plasmawindowedview.cpp`

- **Purpose**: QQuick-based top-level window that embeds a plasmoid UI, handles sizing/context menu/config UI, and optional system tray persistence.
- **Important symbols/config**:
  - Constructor creates dynamic QML root object and sets `root` context property.
  - `setApplet(...)`:
    - Binds `PlasmaQuick::AppletQuickItem` into window.
    - Restores/saves geometry via applet config key `geometry`.
    - Sets min size from applet switch dimensions and layout constraints.
    - Hooks containment `configureRequested`.
    - Optional `KStatusNotifierItem` setup with applet actions + custom close action.
  - Event overrides:
    - `resizeEvent/exposeEvent` keep applet size in sync.
    - `mouseReleaseEvent` builds right-click context menu from applet actions.
    - `hideEvent` destroys applet/view when no status notifier mode.
    - `moveEvent` persists geometry.
  - SNI helpers: `updateSniIcon/Title/Status`.
- **Dependencies**: Qt Quick/QML runtime, PlasmaQuick applet/config UI, KStatusNotifierItem, KDE icon/i18n/action APIs.
- **Integration role**: UI/runtime bridge between applet object and standalone window/tray UX.
- **Risks**:
  - `keyPressEvent` calls `QQuickView::keyReleaseEvent(ev)` (likely typo; may affect key handling semantics).
  - `m_statusNotifier->deleteLater()` is called on quit path without null check; assumes notifier exists.
  - `maximumWidthChanged/maximumHeightChanged` exist but are not connected in current code path.
  - Dynamic `Qt.createQmlObject` string is brittle and hard to statically validate.
- **Study notes**: This file concentrates most runtime UX behavior and likely regression surface (input/events/tray lifecycle).

## FILE: `sources/desktop/plasma-workspace/plasma-windowed/plasmawindowedview.h`

- **Purpose**: Declares window/view class that hosts and controls a plasmoid instance.
- **Important symbols/config**:
  - Inherits `QQuickView`.
  - Public methods: `setApplet`, `setHasStatusNotifier`, config UI opener.
  - Event overrides for resize/expose/mouse/move/hide/key.
  - Private helpers for sizing and tray synchronization.
  - Uses `QPointer` for QObject-owned members (`m_layout`, `m_configView`, `m_rootObject`, `m_appletInterface`, `m_statusNotifier`).
- **Dependencies**: `PlasmaQuick::ConfigView`, Qt Quick, applet types via included corona header.
- **Integration role**: Defines UI control surface used by corona to present/manage applets.
- **Risks**:
  - Includes `plasmawindowedcorona.h` just for `Plasma::Applet` visibility, increasing header coupling.
  - Mixed raw pointer (`m_applet`) and guarded pointers requires careful lifetime assumptions.
- **Study notes**: Good map of behavior hotspots before deep-diving into implementation logic.

