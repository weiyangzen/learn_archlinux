# Research: sources/desktop/plasma-workspace/krunner/KRunnerAppDBusInterfaceConfig.cmake.in

Source group: `group-012630-3ce8db657b2d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/krunner/CMakeLists.txt`
- **Purpose:** Build/install wiring for the `krunner` executable, its QML module, D-Bus interface artifacts, desktop entry, systemd user unit, and zsh completion.
- **Important symbols/configuration:** `krunner_SRCS`, `qt_add_dbus_adaptor(...)` (generates adaptor from `org.kde.krunner.App.xml` + `View`), `ecm_generate_dbus_service_file(...)`, `ecm_add_qml_module(...)`, `target_compile_definitions(... PROJECT_VERSION ...)`.
- **Dependencies:** Qt (`Quick`, `Widgets`), KDE Frameworks (`KIOGui`, `I18n`, `DBusAddons`, `Crash`, `Runner`), Plasma (`PlasmaQuick`, `Activities`), workspace and layer-shell (`PW::KWorkspace`, `LayerShellQt::Interface`), ECM helper macros.
- **Integration role:** Connects runtime activation stack: D-Bus service name `org.kde.krunner`, systemd user service `plasma-krunner.service`, desktop action integration via generated `.desktop`.
- **Risks:** Install-path or service-name mismatch can break D-Bus activation; QML module URI/name mismatch would fail runtime QML loading; generated config package exposes interface XML path to downstreams, so path changes are compatibility-sensitive.
- **Study notes:** This file is the authoritative map of runtime packaging/activation contracts, not just compile inputs.

## `sources/desktop/plasma-workspace/krunner/KRunnerAppDBusInterfaceConfig.cmake.in`
- **Purpose:** Export a CMake package variable pointing consumers to installed KRunner D-Bus interface XML.
- **Important symbols/configuration:** `@PACKAGE_INIT@`; `KRUNNERAPP_INTERFACE` set to `@PACKAGE_KDE_INSTALL_DBUSINTERFACEDIR@/org.kde.krunner.App.xml`.
- **Dependencies:** Consumed through `configure_package_config_file` in `CMakeLists.txt`.
- **Integration role:** Allows external projects to discover the exact installed D-Bus interface file path.
- **Risks:** If interface filename/path changes without coordinated update, downstream DBus adaptor/proxy generation can break.
- **Study notes:** Small but important ABI-ish integration point for other CMake consumers.

## `sources/desktop/plasma-workspace/krunner/Messages.sh`
- **Purpose:** i18n extraction script for translatable strings.
- **Important symbols/configuration:** `$XGETTEXT *.cpp qml/*.qml -o $podir/krunner.pot`.
- **Dependencies:** KDE translation tooling conventions (`$XGETTEXT`, `$podir`).
- **Integration role:** Produces POT catalog input for translators from both C++ and QML sources.
- **Risks:** New translatable files outside these globs will be missed.
- **Study notes:** Keep source layout consistent or adjust glob patterns when adding UI files.

## `sources/desktop/plasma-workspace/krunner/main.cpp`
- **Purpose:** Process startup/activation entrypoint: CLI parsing, singleton D-Bus service behavior, QML engine/view bootstrap, and visibility/query dispatch.
- **Important symbols/configuration:** CLI options `-c/--clipboard`, `-d/--daemon`, `--replace`, `--runner`, `--list`; env toggles `QT_WAYLAND_DISABLE_FIXED_POSITIONS`, `QT_WAYLAND_RECONNECT`; `KDBusService::Unique` + optional `Replace`; `View` methods (`toggleDisplay`, `query`, etc.).
- **Dependencies:** Qt app/windowing, D-Bus, KDE infra (`KAboutData`, `KAuthorized`, `KDBusService`, `KRunner::RunnerManager`), Plasma style/QML shared engine.
- **Integration role:** Bridges user-facing entry modes (keyboard launch, clipboard action, direct query, daemon) into `View` runtime behavior; handles secondary activation requests via D-Bus signals.
- **Risks:** Wayland env sequencing is subtle; activation argument re-parse uses `parser.parse(arguments)` (not full `process`) and assumes valid argument format; authorization gate (`run_command`) hard-stops functionality.
- **Study notes:** `--list` path is a non-GUI operational mode useful for diagnostics and plugin inventory.

## `sources/desktop/plasma-workspace/krunner/org.kde.krunner.desktop.cmake`
- **Purpose:** Desktop entry template for launcher integration, D-Bus activation metadata, shortcuts, and clipboard action.
- **Important symbols/configuration:** `DBusActivatable=True`, `X-DBUS-ServiceName=org.kde.krunner`, `X-DBUS-StartupType=Unique`, main shortcuts `Alt+Space,Alt+F2,Search`, action `RunClipboard` (`Exec=krunner -c`, shortcut `Alt+Shift+F2`).
- **Dependencies:** Installed/generated from CMake (`@CMAKE_INSTALL_PREFIX@` substitution), desktop environment standards + KDE-specific keys.
- **Integration role:** Declares how session components and users invoke/activate KRunner, including alternate clipboard-based command execution.
- **Risks:** Service-name or exec mismatch would break activation; shortcut collisions can cause inconsistent UX across environments.
- **Study notes:** Large translation table indicates this file is localization-critical and user-visible in many contexts.

## `sources/desktop/plasma-workspace/krunner/plasma-krunner.service.in`
- **Purpose:** systemd user unit template for daemonized, D-Bus-typed KRunner service.
- **Important symbols/configuration:** `ExecStart=.../krunner --daemon`, `Type=dbus`, `BusName=org.kde.krunner`, `PartOf=graphical-session.target`, `Restart=no`.
- **Dependencies:** systemd user session, generated install path from CMake.
- **Integration role:** Ensures background availability with D-Bus activation semantics aligned to desktop entry/service file.
- **Risks:** `TimeoutSec=5sec` may be tight on overloaded systems; bus name must stay synchronized with code/desktop files.
- **Study notes:** Explicit `Restart=no` relies on D-Bus activation model rather than unit restart policy.

## `sources/desktop/plasma-workspace/krunner/view.cpp`
- **Purpose:** Main window/controller implementation for KRunner UI behavior, platform-specific placement, D-Bus object exposure, config/state reactivity, and query dispatch into QML.
- **Important symbols/configuration:** `KCONFIGGROUP_DECLARE_ENUM_QOBJECT(View, HistoryBehavior)`, `AppAdaptor` + `registerObject("/App")`, `m_config` (`General`) and `m_stateData` (`krunnerstaterc`), `setFreeFloating`, `setPinned`, `positionOnScreen`, clipboard/focus handling.
- **Dependencies:** PlasmaQuick window + shared QML engine, KConfig watcher, KActivities consumer, KWindowSystem/KX11Extras/KWindowEffects, LayerShellQt, D-Bus, clipboard APIs.
- **Integration role:** Central runtime orchestrator between platform windowing constraints (Wayland/X11), persistent settings, and QML properties (`singleRunner`, `query`).
- **Risks:** Wayland clipboard path depends on focus timing (`m_requestedClipboardSelection`); screen-removal behavior hides window and reassigns primary screen; config-changed handling is group-name-sensitive.
- **Study notes:** Positioning logic is split by backend: Wayland uses LayerShell + active output query via KWin D-Bus, X11 uses dedicated positioner helper.

## `sources/desktop/plasma-workspace/krunner/view.h`
- **Purpose:** Public/class contract for `View` (QML-exposed window object + D-Bus interface surface).
- **Important symbols/configuration:** `Q_CLASSINFO("D-Bus Interface", "org.kde.krunner.App")`, `QML_NAMED_ELEMENT(RunnerWindow)`, properties `pinned/helpEnabled/retainPriorSearch/historyBehavior`, slots for display/query actions.
- **Dependencies:** PlasmaQuick, KConfig/KPluginMetaData/KSharedConfig, PlasmaActivities, Qt meta-object/QML macros.
- **Integration role:** Defines the callable API used by generated D-Bus adaptor and QML layer; embeds plugin-enabled check (`kf6/krunner/helprunner`) for contextual UI behavior.
- **Risks:** Some state mutators emit change signals unconditionally (`setHistoryBehavior`, `setRetainPriorSearch`), which may cause redundant updates; `writeHistory()` is declared but not visible in this provided source set.
- **Study notes:** `helpEnabled()` is runtime-config-driven via plugin metadata and `Plugins` group, so availability is dynamic.

## `sources/desktop/plasma-workspace/krunner/x11windowscreenrelativepositioner.cpp`
- **Purpose:** X11-only utility to keep a window geometrically anchored relative to screen edges/margins across size/screen changes.
- **Important symbols/configuration:** `setAnchors`, `setMargins`, event-filtered `polish()/updatePolish()` cycle, `reposition()` geometry computation, `handleScreenChanged()` reconnect logic.
- **Dependencies:** `QWindow`, `QScreen`, `KWindowSystem` platform check, Qt event system.
- **Integration role:** Used by `View` on X11 backend to mirror layer-shell-like placement behavior absent on X11.
- **Risks:** Constructor only logs critical when not X11 but still proceeds; geometry updates are frame-driven (`requestUpdate`) and depend on event delivery order.
- **Study notes:** Anchoring handles full-span and single-edge/center cases independently for X and Y axes.

## `sources/desktop/plasma-workspace/krunner/x11windowscreenrelativepositioner.h`
- **Purpose:** Interface/contract for X11 screen-relative window positioning helper.
- **Important symbols/configuration:** Anchor and margin setters, overridden `eventFilter`, internal deferred-reposition pipeline (`polish`, `updatePolish`, `reposition`), tracked members `m_window`, `m_screen`, `m_needsRepositioning`.
- **Dependencies:** Qt core/window types; designed for QObject parenting to target window.
- **Integration role:** Encapsulates X11 positioning policy so `View` can call a small API (`setAnchors`, `setMargins`) instead of duplicating geometry logic.
- **Risks:** `m_needsRepositioning` is declared without in-class initializer in this header; correctness depends on constructor behavior in implementation.
- **Study notes:** Header comments clarify intended timing: position changes apply before next frame, matching deferred update design.

